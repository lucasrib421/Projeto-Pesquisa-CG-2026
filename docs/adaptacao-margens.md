# Adaptação do terreno ao rio: pesquisa e plano de implementação

Levantamento dirigido em 18/11/2026, com revisões independentes de código, literatura e validação. O objetivo é continuar a autoria por isolinhas e o canal manual do colega. Esta é uma proposta de implementação, não uma correção de margens já integrada ou uma garantia de drenagem.

## 1. Fronteira que o projeto já atravessou

O usuário fornece o percurso e as cotas normalizadas em CSV. O código constrói a malha, projeta a linha em nós e usa esses nós como sementes. O crescimento define a ordem dos demais nós, com atraso na propagação do canal. O histograma transforma ranks em alturas; essas alturas produzem isolinhas e o campo reconstruído.

```mermaid
flowchart LR
    A[CSV: percurso e cotas] --> B[Mapeamento na malha]
    B --> C[Crescimento com sementes e atraso]
    C --> D[Ranks para cotas pelo histograma]
    D --> E[Isolinhas]
    E --> F[Campo de alturas e imagem]
    D -. variante proposta: ajustar margens .-> G[Adaptador local opcional]
    G -. reusar extração .-> E
```

Assim, o percurso é anterior à geração; o leito e as margens atuais surgem juntos no crescimento. Não existe hoje uma etapa separada que gere um rio físico e depois suavize seu entorno. Uma adaptação posterior é possível, mas acrescenta outra transformação do relevo.

A fronteira atual é **controle de cota e influência temporal sem controle explícito da largura/transição das margens**. `D` é atraso em ranks, não uma largura geométrica ou limite de inclinação. A nova pesquisa deve distinguir:

- Margem alta porque a cota pedida está muito abaixo do entorno.
- Assimetria causada pela evolução diferente dos lados do canal.
- Degraus/patamares das 12 classes e alterações da reconstrução.

O parâmetro `distToFade` de `IsoLineTerrain::InterpolateH` trata a passagem da primeira isolinha para o exterior. Não é um controle de largura ou suavização das margens fluviais.

## 2. Evidência nova antes de alterar o algoritmo

Foi implementado `mise run study-banks --out artifacts/estudo-margens-2026-11-18`. O estudo lê 70 casos publicados: duas configurações de cotas, sete modos e cinco sementes. Confere geometria, arestas, linha, alvos e parâmetros nos pares; combina as medidas existentes de leito/entalhe com a variação local nas arestas.

| Perfil baixo | D=0 | D=0,5 | D=1 | D=2 | D=never |
| --- | ---: | ---: | ---: | ---: | ---: |
| Entalhe bilateral médio (%) | 0,4 | 18,8 | 64,6 | 85,9 | 85,9 |
| Média dos p95 de variação leito–margem | 0,005555 | 0,005982 | 0,007062 | 0,012077 | 0,033586 |

A variação está em cota normalizada por metro XY e usa arestas que podem ser oblíquas ao rio. Não é um corte transversal ou um ângulo físico. O erro médio do leito permanece 0,02304 nesses cinco modos. Os valores mostram um compromisso: D=1 é um candidato exploratório com menos entalhe e menor variação local que D=2. Não foi selecionado como novo ótimo nem confirmado fora da exploração. O perfil terreno apresenta entalhe menor e também deve permanecer na avaliação. [Relatório completo e hashes dos insumos](../artifacts/estudo-margens-2026-11-18/README.md).

**Primeira alternativa:** examinar os atrasos existentes no campo reconstruído antes de acrescentar outro operador. Isso é a continuidade mais próxima do colega e pode ser suficiente para um resultado acadêmico delimitado.

## 3. Literatura primária aplicável

Este levantamento seleciona mecanismos pertinentes ao problema; não é uma revisão sistemática ou demonstração de novidade.

| Trabalho | Resultado relevante | Uso e limite para nós |
| --- | --- | --- |
| [Huftier et al., 2026 — Terrain Synthesis and Authoring based on Iso-Contours](https://onlinelibrary.wiley.com/doi/10.1111/cgf.70389), DOI 10.1111/cgf.70389, §6.6 | Aponta rios desenhados com cotas explícitas como trabalho futuro; usa isolinhas como representação principal. | Fundamenta a extensão do colega. Seu mecanismo não fornece automaticamente uma solução para qualquer largura e forma de margem. |
| [Hnaidi et al., 2010 — Feature based terrain generation using diffusion equation](https://perso.liris.cnrs.fr/eric.galin/Articles/2010-terrain.pdf), DOI 10.1111/j.1467-8659.2010.01806.x | Curvas recebem restrições de altura e inclinação, com controle dos lados; terreno obtido por difusão. | Sustenta separar cota do leito e forma transversal. Reaproveitar esses controles é mais próximo do escopo que transplantar todo o solver. |
| [Peytavie et al., 2019 — Procedural Riverscapes](https://onlinelibrary.wiley.com/doi/10.1111/cgf.13814), DOI 10.1111/cgf.13814 | Inscreve leitos por modificadores de altura com suporte compacto e controla largura/profundidade/forma. | Referência direta para adaptação confinada a um corredor. Redes e animação da água ficam fora da nossa etapa. |
| [Guérin et al., 2022 — Gradient Terrain Authoring](https://onlinelibrary.wiley.com/doi/10.1111/cgf.14460), DOI 10.1111/cgf.14460; [código dos autores](https://github.com/eric-guerin/gradient-terrains) | Recupera alturas por reconstrução Poisson, conciliando condições de altitude e guias de gradiente. | Alternativa se um operador local simples não bastar. Guiar gradientes não garante teto rígido de declividade; trocar o reconstrutor exigiria outra avaliação. |
| [Perche et al., 2025 — Vector-Based Terrain Modelling](https://arches-team.github.io/vector-based_terrain_modelling/) | Modelagem vetorial por primitivas e edição guiada por estruturas geomorfológicas. | Contextualiza autoria vetorial recente. A representação difere das isolinhas; adotá-la agora afastaria o projeto da base. |

**Síntese aplicada, proposta nossa:** primeiro controlar um corredor e a transição do leito ao terreno existente; avaliar difusão/Poisson apenas se o ensaio simples revelar uma necessidade concreta. A literatura não certifica as propriedades dessa integração específica.

## 4. Limite geométrico: suavização não resolve qualquer entrada

Uma dedução elementar ajuda a detectar incompatibilidade. Se o leito tem cota `b`, o limite externo tem cota `h` e a distância transversal entre eles é `W`, algum trecho precisa ter variação por distância de pelo menos `abs(h-b)/W`.

Assim, exigir um teto `S` implica a condição necessária `W >= abs(h-b)/S`, em unidades compatíveis. Não é uma condição suficiente para o terreno inteiro: curvas, restrições de outras margens e reconstrução também interferem.

Não podemos prometer simultaneamente leito arbitrariamente baixo, faixa muito estreita e margem pouco inclinada. A entrada pode exigir corredor maior, relaxamento explícito de alguma cota ou rejeição. Não escolher automaticamente uma dessas alternativas. Sem escala Z física, não converter o resultado em graus ou alegar naturalidade física.

## 5. Onde intervir no código

Os números abaixo referem-se à base local anterior a esta documentação, sem alteração desses trechos C++ nesta etapa.

| Etapa | Ponto | Implicação |
| --- | --- | --- |
| Linha para nós | `river-experiment.cpp:213`, `MapRiverToGraph` | Aqui o percurso já está definido na malha. Validar continuidade e foz antes de adaptar. |
| Influência do rio durante crescimento | `river-generation.cpp:81–110` e `143–167`; configuração `river-experiment.cpp:245–247` | Alterar atraso mantém rank→histograma→isolinhas. Não impõe diretamente largura ou declive. Atrasos diferentes por nó exigiriam rever a ordenação da fila de liberações. |
| Cotagem e extração | `main-window-app.cpp:5435–5445` | **Ponto candidato:** depois de `SetValueFromHistogram` e antes de `IsoLines(...)`. Ajustar alturas antes de chamar essa rotina seria sobrescrito. |
| Reconstrução e exportação | `main-window-app.cpp:4681`, `IsoLineTerrain::InterpolateField` | Exportar numericamente o mesmo objeto `HeightField` usado no PNG. Corrigir só esse objeto exigiria distinguir o campo final dos nós/isolinhas anteriores. |

Arquivos: [bancada](../contours/AppIso/AppIso/Source/river-experiment.cpp), [crescimento](../contours/AppIso/AppIso/Source/river-generation.cpp), [cotagem/reconstrução/exportações](../contours/AppIso/AppIso/Source/main-window-app.cpp), [interpolação](../contours/AppIso/AppIso/Source/iso-line-terrain.cpp), [histograma](../contours/AppIso/AppIso/Source/graph.cpp).

**Preferência arquitetural, condicionada aos ensaios:** adaptador nodal separado e opcional antes da extração. Isso permite que CSVs, isolinhas e reconstrução usem a mesma versão de entrada. Não editar globalmente `IsoLineTerrain` nem V1/V2/V3 para introduzir uma correção de margens exclusiva do rio.

## 6. Implementação incremental proposta

### M0 — integração verificável, antes do novo operador

Completar P0 do ADR 0005: compilar AppIso; executar um caso válido, um crescimento bloqueado e falhas de exportação/destino reutilizado. As 17 regressões leves não substituem esses ensaios. A base publicada `8de54ec` tinha a falha de exportar após interrupção; há proteção local implementada, ainda pendente de integração completa.

### M1 — enxergar o campo real

Na exportação da bancada, construir um único `HeightField` interpolado e usá-lo tanto na gravação numérica como no PNG. Registrar `i,j,x,y,height`, resolução, caixa, eixos, escala vertical, método de reconstrução e min/max usados para codificar a imagem. O campo da GUI pode usar outra resolução ou tipo; não o substituir silenciosamente pelo campo exportado.

Testar uma rampa que varie nos dois eixos e conferir correspondência entre posições, valores e pixels. Fixar escala de apresentação nos pares. Extrair cortes perpendiculares em estações e lados identificados, marcando amostras fora da máscara e ambiguidades de meandros.

### M2 — comparação mais próxima do colega

Comparar D=1 e D=2 originais no perfil baixo, começando pela semente 239 e depois pelas cinco sementes, mantendo os casos existentes de referência/controle. Incluir o perfil terreno. Se a forma desejada já for obtida dentro do compromisso observado, reportar esse resultado sem acrescentar um operador desnecessário. Os mesmos dados exploratórios não confirmam uma escolha feita a partir deles.

### M3 — protótipo opcional de corredor, se o diagnóstico justificar

API conceitual: receber cotas nodais originais, curso ordenado, cotas quantizadas do leito, alcance de transição por lado e máscara/receptor; retornar cotas novas, estatísticas e estado `sem alteração`, `adaptado`, `incompatível` ou `ambíguo`. Não modificar a entrada nem ativar por padrão. Nomes de flags e assinatura definitiva ficam para a implementação.

Registrar tempo próprio da adaptação, número de nós alterados e resolução do campo reconstruído. O novo operador acrescenta custo; não apresentar melhora de controle visual como redução de tempo de geração.

Primeiro candidato experimental: transição de suporte compacto entre leito e terreno. Para distância `d` ao curso e alcance `W`, uma mistura suave pode ter `w(0)=1`, `w(W)=0`, produzindo `h_nova=(1-w)*h_original+w*b(s)`. Um peso baseado em smoothstep é uma opção a testar, não uma solução extraída pronta dos artigos ou um limite garantido de inclinação. `s` identifica a posição longitudinal no curso.

Fixar explicitamente os nós do leito e deixar o exterior do corredor intacto. Registrar que a mistura pode cortar ou elevar terreno conforme a relação entre `b(s)` e a cota existente. Não fundir trechos próximos de um meandro pela simples projeção mais próxima; detectar sobreposição/ambiguidade e retornar diagnóstico antes de produzir um atalho.

Em `SetIsosFromHistogram`, separar a conversão da extração em funções reutilizáveis; a bancada chamaria a adaptação entre elas, com o modo desligado seguindo o caminho atual. `Generation` da GUI e os geradores originais mantêm seu comportamento. Não reaplicar automaticamente o histograma depois da correção: isso pode desfazê-la.

Antes de integrar, testar poucas larguras predefinidas em múltiplos do espaçamento local. Não escolher largura, atraso e peso simultaneamente sobre uma matriz grande e depois chamar o melhor caso de confirmação.

### M4 — validação e confirmação

Conferir alturas adaptadas, conexão e forma antes de extrair; repetir as verificações pertinentes no campo reconstruído. A extração usa níveis do histograma, e `SetIsos` ainda reescala as isolinhas; preservar o leito nodal não certifica sua cota final no mesmo XY.

Depois da exploração, fixar configuração e usar outro traçado com mapa P correspondente, nas mesmas condições e sementes. Exportar estados separados: `rank`, `height_original`, `height_adapted`, campo reconstruído e metadados. Métricas de cada estágio identificam explicitamente o objeto medido.

## 7. O que preservamos e o que pode mudar

| Propriedade | Atraso existente | Adaptador nodal proposto |
| --- | --- | --- |
| Malha, IDs e percurso | Mantidos nos pares | Exigir que permaneçam iguais. |
| Ranks completos | Verificador atual | Manter os ranks como histórico da geração, sem usá-los sozinhos como prova das novas alturas. |
| Cotas quantizadas do leito | Resultado do colega | Fixá-las como restrição do ensaio; erro contra CSV continua reportado. |
| Histograma exato por classe | Imposto pela ordenação | Pode mudar; medir e declarar a diferença. Não prometer preservação exata. |
| Exterior do corredor | Não existe essa restrição espacial explícita | Exigir diferença zero dentro da tolerância numérica. |
| Conexão até a borda | Diagnosticada nos dados atuais | Verificar novamente por cotas efetivas, com o mesmo receptor dos pares. |
| Isolinhas e imagem | Pipeline existente | Reusar o pipeline, conferindo quanto a reconstrução modifica o resultado. |

Essa é a justificativa da eventual diferença em relação ao colega: acrescentar controle espacial que o atraso não expressa. A eventual perda de fidelidade ao histograma é um custo metodológico mensurável; precisa aparecer no artigo, não ser escondida sob o nome “suavização”.

## 8. Critérios e testes que decidem o próximo passo

- **Compatibilidade:** adaptador desligado reproduz posições, ranks, cotas e geometria das isolinhas no mesmo ambiente. Novos arquivos de diagnóstico podem ser adicionais.
- **Leito e saída:** mesmos nós/cotas quantizadas do leito; extensão da foz explícita conforme ADR 0005; sem nova subida rumo ao receptor.
- **Forma:** redução da distribuição/extremos de variação transversal sem apenas levantar o leito, apagar o entalhe ou espalhar indefinidamente a alteração.
- **Impacto:** máximo/RMS de alteração dentro e fora do corredor; CDF/histograma antes e depois; não chamar soma de diferenças nodais de volume físico.
- **Conectividade:** comparar alcance não ascendente à borda antes/depois nas alturas efetivas; planos são conectividade, não prova hidráulica. Registrar nós que se tornem inalcançáveis.
- **Adversos:** duas margens simétricas altas; leito fundo com faixa insuficiente; uma margem abaixo do leito; meandro com corredores sobrepostos; foz junto à máscara; patamar longo; ranks válidos com cotas adaptadas que sobem.

Se o protótipo não reduzir o artefato com custos aceitáveis, reportar esse limite e manter a variante do colega. Só então avaliar uma otimização com restrições de altura/gradiente ou outra reconstrução. Physarum e busca automática de percurso não resolvem diretamente o problema de formar margens em torno de uma linha já indicada.

## 9. Estado da entrega

**Atualização de 21/11:** M0–M4 foram executados até o piloto e confirmação; consulte [registro](../artifacts/execucao-2026-11-21/README.md). Há campo numérico, testes reais e 60 casos novos. O adaptador opcional foi implementado e ensaiado: W30 falhou na aceitação de conectividade do campo; W60 foi recusado por ambiguidade. Permanece desligado e não aprovado. O texto abaixo preserva o estado histórico da proposta de18/11.


Concluído nesta etapa: mapa do código, levantamento primário, plano com dependências e estudo reproduzível dos 70 casos publicados. Nenhuma nova geração ou adaptação de terreno foi executada. M0–M4 são trabalho futuro delimitado; o novo adaptador não foi implementado. Não houve mudança no artigo original, na base do colega, no comportamento do gerador ou nos resultados de referência. Esta cópia continua local, sem remotos, na branch `docs/viabilidade-curso-dagua`.
