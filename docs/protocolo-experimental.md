# Protocolo experimental para a apresentação final

**Pergunta do projeto.** No mesmo trecho de rio, fornecer as cotas do leito reduz o erro de altura em relação ao mapa `P` da Figura 11? Manter essas cotas e atrasar a propagação ajuda a entalhar o canal entre as margens?

O enunciado do professor (§§ 4, 5, 6 e 9) pede uma referência comparável, condições equivalentes, registro de parâmetros e sementes, resultados visuais e quantitativos e análise das limitações. O artigo final tem de 8 a 12 páginas no modelo LaTeX oficial. O cronograma do enunciado prevê PDF e fontes no GitHub em 29/11/2026 e apresentação final em 03/12/2026, com repositório reproduzível e demonstração quando aplicável.

## Começo — preparar a comparação

O artigo usa um mapa `P` pintado para sugerir regiões baixas. A equipe manteve a geração por isolinhas e acrescentou um canal que recebe um traçado com cotas explícitas e pode atrasar a propagação a partir do leito. A rotina da Figura 11 veio dos autores. A equipe adicionou a reprodução em lote, a bancada do rio, as métricas e a varredura do atraso. [Reprodução da Figura 11](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/ab758be) · [Bancada inicial](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/3b64277) · [Varredura de atraso](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/3ef6705)

Para cada rodada, anote a revisão do código, máscara, histograma, resolução de exportação, CSV de referência, modos, atraso, sementes e ambiente. Dentro de cada par, mantenha a mesma máscara, histograma, densidade da malha, semente, linha e escala de medição. No método original, o CSV indica onde medir e `P` orienta o crescimento. Na proposta, o CSV também prescreve as cotas e `P` é uniforme. A comparação entre `D=0` e `D=2` mantém o modo e as cotas e muda só o atraso.

| Bancada | Pergunta e configuração | Evidência |
| --- | --- | --- |
| **Reprodução da Figura 11** | A referência gera o comportamento esperado no cenário dos autores? Rodar `fig11` com os insumos originais. | Isolinhas da referência, registro da execução e comparação com o artefato de referência. Em ambientes diferentes, registrar diferenças numéricas e visuais observadas. |
| **Comparação principal e efeito do atraso** | No perfil baixo, comparar `baseline`, `D=0` e `D=2` por semente, com controle uniforme para medir a alteração do corredor. | Erro em relação às cotas-alvo, fração de pontos entalhados nas duas margens, imagens na mesma escala e resultados individuais das sementes. `D=never` é útil para mostrar por que liberar o espalhamento muda as margens. |
| **Confirmação em um novo traçado** | Definir outra linha na mesma máscara e suas cotas antes de gerar. Fixar `D=2` e usar o mesmo conjunto de sementes nas variantes. Para comparar com o artigo, pintar `P` para a mesma linha e registrar largura e intensidade. | Verificar se o erro e o entalhe melhoram de novo, com as mesmas medidas. O modo `baseline` hoje usa um arquivo `P` fixo. Para incluir esta comparação, acrescentar uma entrada para o mapa ou usar uma cópia de trabalho com o mapa do novo caso. |

Os perfis atuais mudam as cotas sobre uma mesma linha. As cinco sementes repetem o experimento em outras realizações da malha. Nenhum dos dois substitui testar outro traçado. Na confirmação, fixe `D=2` antes de ver as saídas e guarde os pares em que o efeito diminui, desaparece ou muda de sinal.

## Meio — rodar e saber o que cada arquivo demonstra

Num checkout de trabalho com uma pasta de resultados própria, o roteiro curto abaixo reproduz a comparação principal em Docker. A bateria de atraso inclui o controle por definição. As sementes padrão são 239 a 243. O [guia de operação](operacao.md) descreve a execução nativa e a reprodução integral.

```bash
bash scripts/project.sh docker setup
bash scripts/project.sh docker fig11
PROFILES=baixo MODES=baseline bash scripts/project.sh docker river
PROFILES=baixo DELAYS='0 2' bash scripts/project.sh docker delay
bash scripts/project.sh compare \
  results/experiment-river/perfil-baixo/baseline \
  results/experiment-delay/perfil-baixo/channel-d2
```

Para conferir o fluxo com uma única semente, acrescente `239` ao fim dos comandos `river` e `delay`. Use o mesmo ambiente para produzir os pares. Os CSVs e a página de comparação da rodada curta já fornecem o material da demonstração.

O AppIso lê os insumos, gera a malha, atribui cotas pelo crescimento, extrai isolinhas e interpola a superfície. Em toda execução bem-sucedida de `--experiment`, incluindo `baseline` e `control`, ele exporta o mesmo conjunto de artefatos. `fig11` usa a rotina própria da figura e gera principalmente SVGs e mapas `P`. A etapa Python trabalha sobre arquivos existentes.

| Arquivo | Uso |
| --- | --- |
| `nodes.csv`, `edges.csv` | Cotas, ranks, posição, borda, pontos do rio e conexões da malha. O `metrics.py` calcula as medidas a partir desses dados. |
| `run_info.txt`, `run.log` | Semente, parâmetros, contagens, tempos por etapa e mensagens da execução. |
| `terrain.png`, `isos.svg`, `proba.png` | Superfície interpolada para inspeção, isolinhas e mapa de probabilidade. São evidências visuais do caso gerado. |
| `summary.csv`, `summary.md` | Medidas por execução e resumo por modo. Os relatórios HTML usam os arquivos já gerados. |

Os scripts Bash automatizam uma bancada de experimentos do programa inteiro. Eles interrompem a bateria se o AppIso devolver erro. `metrics.py` mede os resultados, e `compare_outlet.py` verifica se a malha e a linha permitem uma comparação pareada antes de relatar a diferença. Um teste unitário exercitaria uma função pequena com entrada e resultado esperado. Ao exportar o campo de alturas, um teste pequeno com declives diferentes nos dois eixos pode revelar inversões de coordenadas ou erros de escala. Para um futuro verificador de saída, dois casos úteis seriam uma rampa com chegada conhecida e um trajeto bloqueado por uma barreira. O repositório atual oferece a bancada experimental.

As 135 execuções da rodada completa incluem repetições úteis e configurações equivalentes. Verificou-se que a malha e as cotas de `baseline` são iguais por semente entre os três perfis, pois os alvos entram só na medição. O controle do perfil baixo também se repete nas duas baterias. Para a demonstração, use a rodada curta e mostre os resultados completos como material de apoio.

### Verificações de consistência do crescimento

No Eden original, cada nó interior cresce a partir de um vizinho que já recebeu rank. Se a geração completar, seguir vizinhos com ranks menores leva a alguma borda. Na variante da equipe, essa regra permanece para os nós comuns. As sementes de rio podem receber rank diretamente, sem vizinho anterior. Para recuperar o mesmo argumento no grafo, é preciso verificar que os nós do leito também têm uma sequência de ranks menores até a borda. Um rank menor pode resultar na mesma cota depois do histograma.

Na rodada do Mac, a busca reversa a partir das bordas alcançou todos os nós das dez execuções de `D=2` dos perfis baixo e terreno. Os ranks formam a sequência completa em cada caso. Os traçados são contíguos e as cotas são não crescentes rumo à foz. Nos dois perfis, o último nó está na borda apenas nas sementes 239 e 241. Nos outros casos há um passo adicional até a borda na mesma cota, fora da linha do leito.

Há um contraexemplo ao argumento por construção para entradas arbitrárias. Na malha da rodada local da semente 239, o nó 0 é interior e nenhum dos seus cinco vizinhos está marcado como borda. Uma linha da posição do nó 0 à do nó 255, com cotas normalizadas 0 e 0,01 da foz à nascente, é mapeada nesses dois nós. Ambas as cotas apontam para a primeira classe. Pelo código, o nó 0 recebe rank logo após os nós de borda, antes de qualquer vizinho seu. Portanto fica sem vizinho de rank menor, ainda que a linha tenha uma aresta válida e cotas de entrada monotônicas. A verificação usa os CSVs da malha para conferir o encaixe e deduz a ordem pelo código. O AppIso não foi executado com esse CSV de contraexemplo.

Quando a frente esvazia, o gerador pode liberar um nó antecipadamente, forçar a próxima semente ou encerrar o crescimento. Na base publicada `8de54ec`, a rotina seguia para conversão em cotas após o aviso, sem verificar conclusão. Nesta cópia há proteção local para devolver erro antes da conversão, ainda pendente de integração completa do AppIso. Para validar uma geração, conferir preenchimento dos ranks, continuidade do leito e alcance à borda. O marcador de conclusão ainda não certifica PNG/SVG. Para validar o relevo final, aplicar as medições ao campo numérico interpolado. Ver [ADR 0005](adr/0005-consolidar-canal-e-prioridades.md).

### Frente de pesquisa das margens

O [plano de adaptação](adaptacao-margens.md) e o [ADR 0006](adr/0006-adaptacao-local-das-margens.md) delimitam a extensão opcional. Primeiro medir o campo final e comparar os atrasos já existentes; só introduzir um operador se houver um artefato localizado que o justifique. `mise run study-banks --out artifacts/estudo-margens-2026-11-18` reproduz a comparação de 70 casos publicados, sem gerar terrenos ou regravar referências. A análise dos casos existentes é exploratória; a confirmação exige novo traçado com parâmetros fixados.

## Fim — interpretar, mostrar e entregar

1. Apresente o problema da Figura 11 e o que a equipe implementou. Mostre a linha de referência sobre duas imagens da mesma semente e na mesma escala.
2. Use os pares das cinco sementes para sustentar as conclusões. No perfil baixo da rodada reproduzida, o erro médio normalizado foi de 0,0406 para 0,0230 e o entalhe foi de 0% para 85,9% ao comparar a referência com `D=2`. Já a comparação `D=0` e `D=2` manteve o erro em 0,0230 e elevou o entalhe de 0,4% para 85,9%. Leve a tabela por semente e explique o que a média resume.
3. Declare onde a evidência termina. Os números acima são medidos na malha. Para afirmar que o leito chega a um receptor no terreno interpolado, exporte o campo numérico de alturas na mesma grade, fixe o trecho receptor e a regra para áreas planas e aplique o mesmo teste aos dois métodos. Se esse ensaio ficar pendente, apresente o controle de cotas e o entalhe demonstrados e indique o estado da verificação da foz.
4. Entregue o artigo com metodologia, tabela, figuras, conclusões e limites. No GitHub, disponibilize os fontes do artigo, as entradas, comandos, sementes e resultados que sustentam a apresentação. Registre no README o uso de IA conforme o enunciado. Leve um caso curto para a demonstração e deixe a bateria completa acessível.
