# ADR 0003 — Reintegração e validação do relevo

**Estado proposto · 13 de novembro de 2026**

**Exploração histórica.** O [ADR 0005](0005-consolidar-canal-e-prioridades.md) define as verificações vigentes do canal manual. As propostas de reintegração de uma rota automática abaixo não são compromissos de implementação.

## Contexto

O pipeline original usa `R` para obter as cotas nodais, extrai isolinhas, reescala as alturas e interpola um `HeightField`. A superfície interpolada é calculada a partir das distâncias às isolinhas. Ela pode alterar o perfil que o caminho percorre entre os vértices. O adaptador manual já publicado no repositório acadêmico recebe `x,y,elevation` da foz à nascente, projeta amostras para os nós mais próximos e apenas contabiliza saltos de adjacência. [Mapeamento do CSV](../../contours/AppIso/AppIso/Source/river-experiment.cpp#L25) · [Conversão de ranks para isolinhas](../../contours/AppIso/AppIso/Source/main-window-app.cpp#L5435) · [Interpolação](../../contours/AppIso/AppIso/Source/iso-line-terrain.cpp#L31)

## Decisão

**Relevo existente.** Produzir a polilinha e o perfil no terreno de controle. Usar a sobreposição para verificar posição, cruzamentos com curvas de nível e chegada ao receptor. Registrar se o perfil no campo numérico satisfaz o contrato de escoamento antes de tratar a linha como leito.

**Canal sintetizado.** Usar a rota para gerar sementes de `IsoVectoGenerationRiver` com os IDs da mesma realização de `GraphPoisson`. O encaixe é depois de obter a malha e as cotas de controle, antes de montar as sementes do canal. Para cada execução pareada, manter topologia, máscara, histograma e semente identificados. Começar com as cotas da rota no controle como alvos para medir fidelidade. Se o perfil precisar ser rebaixado para entalhar o leito, registrar a regra e executar uma rodada separada. Reusar a conversão das cotas alvo em classes do histograma e montar o vetor de sementes da foz para a nascente para que a ordenação estável mantenha jusante primeiro nos empates. Na interface de compatibilidade, exportar `x,y,elevation` na mesma ordem com XY em metros e cota normalizada, e revalidar após qualquer remapeamento. Os IDs são o contrato interno para preservar a adjacência. [Criação de malha e sementes](../../contours/AppIso/AppIso/Source/river-experiment.cpp#L176) · [Ordenação das sementes](../../contours/AppIso/AppIso/Source/river-generation.cpp#L21)

Se o caminho atravessar a interface entre o protótipo e o AppIso, verificar a identidade da malha por uma assinatura canônica dos IDs, posições, arestas e bordas, com representação numérica acordada. Dentro do AppIso, usar a mesma realização em memória.

Testar `channel --spread-delay 2` como referência para o perfil baixo e manter o traçado manual como comparação. A ordem de ativação deve conservar a ligação a jusante. Verificar saltos, ranks e cotas após a geração, inclusive quando uma semente forçada adiantar a ativação. Registrar `seeds_forced_early` e falhar a validação se o fallback quebrar o contrato. Se a ordenação por perfil e os modos existentes não preservarem o escoamento, testar uma restrição de predecessor na ativação ou um ajuste localizado de perfil em um experimento explícito. [Ativação e fallback](../../contours/AppIso/AppIso/Source/river-generation.cpp#L79)

### Aceitação

1. **Grafo:** a sequência começa e termina nos IDs esperados, tem ao menos uma aresta, sem repetição ou salto, e cada segmento é válido para a máscara. Verificar cotas não crescentes em direção à foz e registrar desnível total e extensão plana. Para declarar ausência de depressões fechadas no domínio todo, verificar separadamente a alcançabilidade global até os exutórios.
2. **Superfície:** amostrar o `HeightField` numérico sobre os segmentos, incluindo amostras intermediárias com passo ligado à resolução da malha ou do raster. Registrar transformação XY, escala vertical, resolução e tolerância. Verificar desnível total positivo acima da incerteza e medir a maior subida em relação à menor cota anterior no perfil. Seguir também o escoamento célula a célula a partir da origem, com máscara, vizinhança, largura de corredor e política de patamares declaradas. Registrar se a rota fica no corredor e se alcança o receptor designado. O progresso em trecho plano é um resultado de conectividade. Repetir com resolução maior se o resultado depender da amostragem.
3. **Forma do vale:** medir o erro de cota do leito e o perfil longitudinal. Medir o entalhe nas duas margens, a assimetria e as alterações dentro e fora do corredor contra o controle. Usar SVG e PNG para inspeção da localização, das isolinhas e do formato do canal. Para cotas e diferenças absolutas, usar os valores do campo numérico.

O diagnóstico da superfície pode reaproveitar as rotinas de declive e fluxo da biblioteca de `HeightField`. A rotina atual de direção exige queda mínima positiva. Qualquer diagnóstico raster que inclua patamares deve aplicar uma política de saída declarada. [Fluxo do HeightField](../../contours/AppIso/AppIso/LibHeightfield/Source/heightfield-flow.cpp#L11) · [Acumulação](../../contours/AppIso/AppIso/LibHeightfield/Source/heightfield.cpp#L58)

## Consequências

A rota geométrica pode ser validada antes do build gráfico. Para declarar um canal incorporado, a aceitação depende da execução do AppIso e do campo reconstruído. Alterar sementes pode mudar o crescimento fora do leito, então a comparação com o controle deve medir a extensão desse efeito. Se manter as cotas do relevo for requisito, a entrega compatível é a rota no campo existente, condicionada à validação daquele campo.
