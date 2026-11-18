# ADR 0005 — Consolidar o canal manual e priorizar evidências

**Estado: decisão local vigente · 18/11/2026.** Autorizada a documentação e o commit local pelo usuário. Não representa aprovação do professor nem publicação no repositório da equipe.

## Contexto e postura

A contribuição a consolidar é o rio indicado por traçado e cotas, com propagação atrasada a partir do leito. Ela se aproxima do trabalho futuro da §6.6 do artigo. O usuário confirmou que só dispomos do enunciado; não há orientação verbal adicional conhecida. O enunciado aceita extensão e resultados negativos bem analisados, sem tornar obrigatória uma vitória geral sobre o artigo.

Os 135 casos publicados passaram pela auditoria estrutural. D=2 melhora o entalhe em relação a D=0, com maior variação local leito–margem; em relação a D=never, reduz essa variação. A evidência mostra um compromisso de forma. Ainda não define um limite aceitável de precipício ou garante drenagem no campo interpolado. [Dados e limites](../../artifacts/auditoria-2026-11-18/README.md).

**Princípio:** uma execução precisa ser íntegra; um curso precisa cumprir seu contrato de entrada e saída; uma melhoria precisa de comparação equivalente. Imagens e métricas sustentam apenas as propriedades que verificam.

## Decisão e ordem de execução

| Prioridade | Trabalho | Critério de pronto | Estado nesta decisão |
| --- | --- | --- | --- |
| **P0 — confiar na execução e nos artefatos** | Compilar o AppIso modificado e exercitar o fluxo real de geração, conversão e exportação. Conferir também PNG/SVG. | Caso válido exporta arquivos novos e legíveis; caso bloqueado devolve erro antes da conversão; uma tentativa fracassada não faz arquivos antigos parecerem novos. Falha de exportação deve impedir sucesso completo. | Há proteção C++, marcador e testes leves. **Compilação e integração completas pendentes.** Exportadores visuais ainda não propagam sucesso/falha. |
| **P1 — definir saída e representação** | Formalizar o receptor, a eventual extensão da foz e a transformação entre grafo, campo e imagem. | Curso termina explicitamente na saída declarada. Caixa, resolução, orientação e escala de alturas são registradas. Um campo numérico mantém cotas e posições para verificar a reconstrução. | Diagnósticos nodais disponíveis. Contrato operacional e exportação numérica ainda precisam de implementação. |
| **P2 — avaliar a forma** | Localizar desníveis com cortes transversais, distribuições e extremos, mantendo erro de cota e entalhe separados. | Pares nas mesmas sementes, imagens em escala comum e trechos problemáticos identificados. Nenhum caso é aprovado só pela assimetria média. | Medições das arestas disponíveis. Cortes perpendiculares e análise do campo final pendentes. |
| **P3 — confirmar fora da exploração** | Acrescentar outro traçado, inicialmente na mesma máscara, com D=2 fixado e mapa P correspondente. | Entradas definidas antes da geração; mesma geometria por semente e condições comparáveis; resultados desfavoráveis preservados. | Bancada atual fixa os insumos da Figura 11; parametrização e novo caso pendentes. |

P2 pode continuar sobre os dados existentes enquanto P0/P1 são implementados. A prioridade indica dependência das conclusões, não exige serializar toda inspeção. O próximo trabalho de código deve começar por P0, em uma rodada curta; não repetir a matriz inteira para verificar a integração.

## Contrato proposto para a foz

Preservar o traçado original nos pares de comparação. Registrar separadamente:

- **Término direto:** o nó final do curso está numa borda autorizada do domínio.
- **Término com extensão explícita:** acrescentar ao curso uma aresta existente até essa borda, respeitando distância máxima previamente declarada e sem subida na direção da saída.
- **Sem conexão admissível:** não há extensão que cumpra esse contrato. Reportar a falha; não aprovar apenas por proximidade visual.

O receptor deve ser escolhido **pela geometria, uma vez por realização da malha**, e reutilizado nos dois métodos. Não selecionar uma saída diferente a partir das alturas de cada método. A distância admissível deve acompanhar a resolução e ser fixada antes da nova rodada; não foi estabelecido um valor numérico nesta decisão. Os casos históricos adjacentes à borda continuam sendo diagnósticos até a extensão ser registrada e verificada.

Uma ligação em cota igual demonstra conectividade sem subida; não demonstra gradiente físico. Se a conclusão incluir drenagem da superfície, verificar também o campo reconstruído e declarar o tratamento dos patamares. `coast=1` identifica a borda do domínio modelado; não prova uma ligação externa a um oceano real.

## Contrato proposto para imagem e saída

`nodes.csv`/`edges.csv`, `isos.svg`, `terrain.png` e a visualização 3D representam etapas diferentes. A comparação deve registrar seus enquadramentos e transformações. O PNG é normalizado por imagem; seus tons não substituem as cotas numéricas.

Há uma ressalva concreta no código atual: `RunRiverExperiment` chama os três exportadores visuais sem retorno de sucesso, verifica os CSVs e ao final escreve `run_status.txt=complete`. Portanto, esse marcador ainda não certifica as imagens. P0 deve verificar gravação/legibilidade e evitar aceitar imagens antigas de uma tentativa anterior. A auditoria `generation_valid` permanece estritamente estrutural.

Para verificar o campo final, exportar cotas numéricas com dimensões, caixa XY, convenção de eixos, escala vertical e método de interpolação. Usar o mesmo domínio nos dois métodos. Um teste pequeno de rampa com variação nos dois eixos deve detectar inversões e erros de escala antes da análise do rio.

## Margens e limites da conclusão

Não estabelecer agora um limite universal de declividade: falta escala vertical física, e o enunciado não fornece esse requisito. Primeiro identificar onde o resultado é indesejado, usando perfis e referência equivalente. Uma margem simétrica pode ser muito íngreme; médias assinadas podem cancelar artefatos locais.

Só propor uma correção geométrica depois desse diagnóstico. Começar por compatibilidade das cotas prescritas ou faixa de transição de margens. Qualquer alteração deve medir também a perda de fidelidade ao leito, o efeito fora do corredor e a conexão à saída.

É defensável apresentar controle de cotas e entalhe como contribuição, com limites de forma explicitados. Enquanto o campo final não for verificado, não afirmar que qualquer rio desenhado produz terreno fisicamente drenável.

## Consequências para interface, escopo e histórico

Usar a interface existente para inspeção e demonstração, preservando o resultado experimental antes de editar. O botão `Generation` chama o gerador original V3; o rio CSV é acionado pela bancada derivada de V1. Não confundir esses fluxos. [Interface e produtos de saída](../interface-e-saidas.md).

Novo editor gráfico de rios, Physarum, roteamento automático, afluentes e delimitação de bacias não são prioridades desta etapa. Os ADRs 0001–0004 permanecem como propostas exploratórias históricas; não constituem compromissos de implementação. Esta decisão e [rumo-atual.md](../rumo-atual.md) definem o escopo vigente.

Trabalhar nesta cópia sem remotos, na branch `docs/viabilidade-curso-dagua`. Commits locais registram a evolução sobre `8de54ec`; não são enviados ao checkout anterior nem ao GitHub. Reavaliar esta decisão se surgirem requisitos adicionais do professor ou evidência experimental que mude o problema.
