# Rios com elevação explícita na síntese de terrenos por iso-contornos

Projeto de Pesquisa da disciplina de Computação Gráfica (IFNMG, 2026/2). Prof. Wagner Ferreira de Barros.

**Equipe:** Lucas Santos · João Victor · Luis Fhilipe

**Página de resultados:** https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/ (gerada por `scripts/site_page.py`)

**Slides do Checkpoint 2:** https://claude.ai/artifact/1UBaWMzWhfY5voAZN24pEk

**Slides da apresentação final:** https://www.canva.com/design/DAHcqiYIzLY/oPse-hM_xw8i2ZZVdX23eQ/edit?ui=e30

## Resumo

**Pergunta:** é possível, dentro do crescimento do método, obter um leito entalhado que capte a água do relevo ao redor tão bem quanto o rio do método original? A resposta se mantém no terreno interpolado?

**Resposta, nas condições avaliadas:** não. Nesta família de métodos, **entalhe e captação continuam em troca**, no grafo e no terreno.

- Atrasar o leito em dois níveis (D2) entalha 85,9% dos nós, mas a bacia do rio cai de 52,8% (referência) para 32,7% do terreno (traçado original, perfil baixo).
- Faixas ligadas ao leito por corredores não criam poças e deslocam a troca: o pente +2 supera D2 em entalhe e bacia, no grafo, em todos os traçados testados.
- Nenhuma variante satisfaz de forma robusta o critério no terreno interpolado: a única aprovação é o pente duplo fechado em 1 de 7 traçados.

A contribuição é o mapa desse compromisso, a regra que preserva a garantia do método-base e um conjunto de execuções reproduzíveis nó a nó.

## Artigo base

B. Huftier, H. Schott, E. Galin, O. Argudo, A. Peytavie, E. Guérin. *Terrain Synthesis and Authoring based on Iso-Contours*. Computer Graphics Forum 45(2), 2026. DOI: [10.1111/cgf.70389](https://doi.org/10.1111/cgf.70389). Código original: [Arches-Team/Contours](https://github.com/Arches-Team/Contours).

O método gera terrenos como conjuntos aninhados de curvas de nível. Um crescimento *Open Eden Growth* sobre uma rede de triângulos avança da borda para o interior, e a ordem de chegada de cada ponto define sua altura. Por construção, todo ponto do grafo tem um vizinho mais baixo, então o grafo não tem bacias endorreicas. O terreno interpolado a partir das curvas de nível não herda essa garantia por completo (ver [Estudo no terreno reconstruído](#estudo-no-terreno-reconstruído)).

## Proposta

Na seção 6.6, os autores apontam que gerar rios com largura e inclinação variáveis continua sendo um desafio: hoje o rio só pode ser sugerido pelo mapa de probabilidade P ou por várias regiões desenhadas à mão. A proposta da equipe é permitir que o usuário desenhe o rio com a **elevação do leito explícita**. Os pontos do grafo sobre o rio passam a ser sementes extras do crescimento, ativadas quando ele atinge a elevação prescrita.

- **Baseline:** o método original, com o rio definido pelo mapa P (Figura 11 do artigo).
- **Métricas medidas:** erro de elevação no leito, nós sem vizinho mais baixo (garantia, no grafo, de não haver bacias endorreicas), forma do vale (leito entalhado nos dois lados, rebaixamento do corredor, degrau entre as margens), drenagem (caminho da água, rede de canais, bacia do rio, área drenada e ordem de Strahler) e tempo de geração. Cada uma está definida no [dicionário de métricas](#dicionário-de-métricas).
- **Validação:** um critério de "bom resultado" fixado antes de rodar, com base na drenagem e comparado com a baseline (seção [Validação por drenagem](#validação-por-drenagem)).
- **Terreno reconstruído:** as mesmas propriedades medidas também no terreno final interpolado, com um segundo traçado de confirmação (seção [Estudo no terreno reconstruído](#estudo-no-terreno-reconstruído)).
- **Artigo:** manuscrito em [paper/artigo.md](paper/artigo.md) (PDF candidato em `output/pdf/artigo.pdf`). Versão 2, com os experimentos de drenagem 1 a 12: [paper/artigo-v2.md](paper/artigo-v2.md) (PDF em `output/pdf/artigo-v2.pdf`).

### Leito prescrito e atraso do espalhamento

A entrada é uma polilinha `x,y,elevation`, da foz para a nascente. Cada nó do leito fica reservado até o crescimento chegar à sua senha-alvo. Com atraso `D`, medido em níveis do histograma, ele só passa a espalhar o crescimento depois de mais

```
Δ = arredondar(D · n / K)
```

senhas, em que `n` é o número de nós e `K = 12` o número de níveis. Com `n = 2986`, D2 corresponde a `Δ = 498`.

### Faixas, corredores e a regra sem poças

Uma **faixa** é um conjunto de nós semeados a uma distância fixa do traçado, com alvo `t*(v)` igual ao nível do leito mais um deslocamento. Sem ligação com o leito, um nó semeado pode ficar abaixo de todos os vizinhos e virar uma poça. Por isso, **corredores** transversais ligam a faixa ao leito, formando um **pente**. Uma busca em largura parte do leito e atribui a cada nó `v`, alcançado a partir de `u`:

```
t(v) = max( t*(v), t(u) + 1 )
```

Assim, todo nó semeado tem um vizinho com alvo menor, ativado antes. Nós não alcançados não são semeados. A **barragem** eleva a faixa externa junto à costa.

### Variantes

Em todas as faixas e pentes, o leito usa D2. As distâncias são medidas a partir do traçado.

| Variante | O que é | Opções |
|---|---|---|
| Referência | Método original, rio sugerido pelo mapa P | `--experiment baseline` |
| Controle | Sem rio, mapa P uniforme | `--experiment control` |
| D0 | Leito prescrito que espalha sem atraso | `--spread-delay 0` |
| D2 | Leito que espalha 2 níveis depois (a curva do atraso vai de D0 a D4) | `--spread-delay 2` |
| Sem liberação | Leito que nunca espalha | `--experiment channel`, sem `--spread-delay` |
| Faixa A | 20–40 m, +1 nível, sem corredores | `--seed-band 20,40,1` |
| Faixa B | 60–100 m, no nível do leito, sem corredores | `--seed-band 60,100,0` |
| Pente A | Faixa A com corredores a cada 50 m | `--seed-band 20,40,1,50` |
| Pente B | Faixa B com corredores a cada 50 m | `--seed-band 60,100,0,50` |
| Pente +2 | 20–40 m, +2 níveis, corredores a cada 50 m | `--seed-band 20,40,2,50` |
| Pente duplo | Pente +2 junto com o pente B | `--seed-band 20,40,2,50 --seed-band 60,100,0,50` |
| Duplo fechado | Pente duplo com barragem e corredores a cada 25 m | `--seed-band 20,40,2,25 --seed-band 60,100,0,25,60,2` |
| Pente B largo | Pente B com corredores de 40 m a cada 100 m | `--seed-band 60,100,0,100,0,0,20` |
| Duplo largo | Pente duplo com barragem e corredores de 40 m a cada 100 m | `--seed-band 20,40,2 --seed-band 60,100,0,100,60,2,20` |

### Nomes no código e no artigo

| No código | No artigo e neste README |
|---|---|
| `baseline` | Referência |
| `control` | Controle |
| `reserve` | D0 |
| `channel` com `--spread-delay 2` (`channel-d2`) | D2 |
| `channel` sem atraso | Sem liberação |
| senha (*rank*) | Ordem de chegada do nó no crescimento |
| `pente-20-40-n2` | Pente +2 |
| `pente-60-100-n0` | Pente B |

O modo `passive` não é descrito no artigo.

## Estrutura do repositório

```
contours/        código do artigo (C++/Qt), importado intacto e depois modificado
scripts/
  setup.sh       verifica dependências e compila em build/
  run.sh         executa o programa com o ambiente correto
  baseline-fig11.sh  reproduz a baseline (Figura 11 do artigo)
  experiment-river.sh  experimento do rio (baseline × proposta, várias sementes)
  metrics.py     métricas do experimento (summary.csv, summary.md)
  compare_page.py  página HTML de comparação lado a lado
  make_profile.py  gera o perfil de leito que acompanha o terreno
  experiment-delay.sh  varredura do atraso de espalhamento do modo channel
  drainage.py    drenagem de cada execução (para onde a água escorre) e mapa drainage.svg
  summary.py     tabela consolidada (forma + drenagem), critério de validação e figura da troca
  site_page.py   gera index.html, a página de resultados (GitHub Pages)
  article_assets.py  gera números, tabelas e figuras da drenagem para o artigo (paper/gerado/)
  analysis.sh    refaz toda a análise a partir de results/ (chamado no fim dos experimentos)
  validate_runs.py  confere a integridade de cada execução (usado também pelo metrics.py)
  field_data.py  lê e confere o terreno reconstruído exportado (field.bin/field.json)
  course_check.py  verifica o curso até a foz no grafo e no terreno reconstruído
  field_study.py   bancada no terreno reconstruído: cortes transversais, erro no campo
  build_article.py compila paper/artigo.md (Pandoc + Tectonic)
  article_assets_v2.py, build_article_v2.py  peças (paper/gerado-v2/) e compilação do artigo v2 (paper/artigo-v2.md)
  results_page_v2.py     página com os principais resultados do artigo v2 (output/resultados-v2.html, arquivo único)
  launch.sh, project.sh  entrada única para compilar, gerar e analisar (usada pelos scripts acima)
  experiment-band.sh     experimentos 2, 3, 5, 7, 9 e 12 de drenagem: faixas e pentes (--seed-band)
  experiment-confirm.sh  experimentos 4, 8, 9 e 12 no segundo traçado, com a própria referência
  make_rivers.py         gera e congela os 5 rios do experimento 6 (experiments/rivers/)
  experiment-rivers.sh   experimentos 6, 8, 9 e 12 nos 5 rios; rivers_summary.py faz a visão geral
  experiments_figure.py  figuras de síntese dos experimentos (troca-experimentos.svg, tracados.svg)
  repro-experimentos.sh  confere (verificar) ou refaz (completo) os experimentos de drenagem
  verify_runs.py         refaz todas as execuções dos experimentos de drenagem numa pasta temporária e compara nó a nó
  export_fields.py       acrescenta o terreno interpolado (field.bin) a execuções antigas, conferindo os nós antes
  field_drainage.py      experimento 10: drenagem no terreno interpolado (preenchimento de depressões, D8)
  criterion_field.py     experimento 11: critério no terreno aplicado a todas as variantes (criterio-campo.md)
  incision_depth.py, incision_ceiling.py  mecanismo da saturação do entalhe (experimento 1)
  (demais: confirmação, piloto das margens, QA e relatório; ver mise.toml)
paper/           artigo: manuscrito (artigo.md), fonte LaTeX (artigo.tex), figuras, bibliografia;
                 gerado/ = peças da drenagem; modelo-oficial/ = modelo da disciplina, como recebido
output/pdf/      PDFs compilados (artigo.pdf = v1; artigo-v2.pdf = v2)
output/resultados-v2.html  principais resultados do v2 em uma página (abre direto no navegador)
artifacts/       relatórios do estudo no terreno reconstruído (E0–E6), auditoria e estudo das margens
experiments/     entradas dos experimentos (traçado do rio em CSV, três perfis; confirm/: 2.º traçado)
tests/           regressões leves (python3 -m unittest discover -s tests)
results/         resultados dos experimentos
build/           saída da compilação (não versionada); build-experimentos/ = executável dos experimentos de drenagem
```

## Dependências

Testado em Ubuntu 26.04 (WSL2) com GCC 15.2, CMake 4.2, Qt 6.10.2 e GLEW 2.2.

```bash
sudo apt install build-essential cmake ninja-build pkg-config libglew-dev qt6-base-dev qt6-base-dev-tools qt6-svg-dev
```

O programa usa OpenGL 4.5 ou superior (compute shaders). Para conferir a versão disponível, use `glxinfo -B` (pacote `mesa-utils`).

### Hardware dos experimentos

| Item | Configuração |
|---|---|
| Processador | AMD Ryzen 7 5700X, 8 núcleos (3,40 GHz) |
| Placa de vídeo | AMD Radeon RX 9060 XT (OpenGL 4.6 via `GALLIUM_DRIVER=d3d12`) |
| Sistema | Windows 11 com WSL2 (Ubuntu 26.04) |

O crescimento (Open Eden Growth) e todas as métricas rodam na CPU; a placa de vídeo só é usada para exibir o terreno. Os tempos reportados (`ms_growth` em `run_info.txt`) dependem do processador.

## Compilar e executar

```bash
bash scripts/setup.sh
```

```bash
bash scripts/run.sh
```

O `run.sh` define estas variáveis de ambiente (não é preciso configurar nada à mão):

| Variável | Por quê |
|---|---|
| `QT_QPA_PLATFORM=xcb` | O GLEW do Ubuntu usa GLX. Sob Wayland (WSLg), o Qt cria um contexto EGL e o programa fecha com `GLEW Error` |
| `GALLIUM_DRIVER=d3d12` (só no WSL) | Sem ela, o Mesa renderiza na CPU (llvmpipe) em vez da GPU |
| `QT_HASH_SEED=0` | O Qt sorteia a ordem dos `QSet` a cada execução, e o Eden Growth percorre um `QSet` ao sortear nós. Sem ela, a mesma entrada gera resultados diferentes |

Para o uso da interface, veja [contours/TUTORIAL.md](contours/TUTORIAL.md).

## Reproduzir a baseline (Figura 11)

```bash
bash scripts/baseline-fig11.sh
```

Gera em `results/baseline/fig11/` a Figura 11 do artigo: um rio definido pelo mapa de probabilidade P, comparado com um mapa uniforme. Leva cerca de 8 s. Parâmetros (definidos em `GenerateFigure11`): domínio `Box2(500)` (de −500 a 500 m, 1 km de lado; a unidade interna é o metro), ~3000 partículas, 12 isolinhas, máscara `Images/input/mask.png`, mapa P `Images/input/proba.png` (expoente 4), histograma de `Data/dems/rockies_zoom_breach.png`. Gerador aleatório com semente 239 (padrão do código) e `QT_HASH_SEED=0`: execuções repetidas geram arquivos idênticos.

| Arquivo | Conteúdo |
|---|---|
| `river_mask.svg` | Máscara (região do terreno) |
| `river_noise.png`, `uniform_noise.png` | Mapas de probabilidade P: com rio e uniforme |
| `river_isos.svg`, `uniform_isos.svg` | Isolinhas geradas |
| `river_eden.svg`, `uniform_eden.svg` | Grafo com a ordem de crescimento (~17 MB cada; não versionados, regenerados pelo script) |

## Experimento do rio (resultados preliminares)

```bash
bash scripts/experiment-river.sh
```

Roda 3 perfis de leito × 5 modos × 5 sementes (239 a 243), cerca de 10 minutos, com a mesma máscara, histograma e ~3000 partículas da Figura 11. Para rodar só parte: `PROFILES="terreno" MODES="channel" bash scripts/experiment-river.sh`.

| Modo | Rio definido por | Mapa P |
|---|---|---|
| `baseline` | Pintura no mapa P (método original, Figura 11) | `proba.png` |
| `control` | Nenhum rio (isola o efeito do rio) | Uniforme |
| `reserve` | CSV com elevação explícita; nós do rio bloqueados até a senha-alvo e depois sementes do crescimento (decisão D1-A) | Uniforme |
| `passive` | CSV; nó ativado na senha-alvo ou antes, se o crescimento chegar (D1-B) | Uniforme |
| `channel` | CSV; como `reserve`, mas o crescimento **não se espalha** a partir do rio | Uniforme |

Perfis do leito, todos sobre o mesmo traçado (braço esquerdo do rio da Figura 11):
- `experiments/river-fig11-perfil-alto.csv`: linear, 0 na foz e 0,40 na nascente;
- `experiments/river-fig11-perfil-baixo.csv`: linear, 0 a 0,15;
- `experiments/river-fig11-perfil-terreno.csv`: altura natural ao longo do traçado (média de 5 execuções do controle) menos 0,1, gerado por `scripts/make_profile.py`.

Na `baseline` e no `control`, o CSV só serve para medir.

Para ver os resultados, abra `results/experiment-river/index.html` no navegador (isolinhas e terreno lado a lado, seletores de perfil e semente, traçado do rio por cima). No WSL:

```bash
explorer.exe "$(wslpath -w results/experiment-river/index.html)"
```

Resultados completos em `results/experiment-river/perfil-<alto|baixo|terreno>/summary.md`. Resumo (média entre as 5 sementes; alturas normalizadas em [0, 1], uma caixa do histograma ≈ 0,09; baseline e controle não dependem do perfil):

| Perfil | Modo | Nós sem vizinho mais baixo | Erro médio no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor 0–60 m | Degrau (assimetria extra) |
|---|---|---|---|---|---|---|
| — | baseline | 0 | — | 0,0 | +0,161 | −0,085 |
| — | control | 0 | — | 0,9 | — | — |
| alto | reserve | 0 | 0,021 | 0,0 | +0,068 | −0,062 |
| alto | passive | 0 | 0,024 | 0,0 | +0,069 | −0,069 |
| alto | channel | 0 | 0,021 | 43,1 | −0,039 | +0,068 |
| baixo | reserve | 0 | 0,023 | 0,4 | +0,160 | −0,068 |
| baixo | passive | 0 | 0,023 | 3,0 | +0,165 | −0,080 |
| baixo | channel | 0 | 0,023 | 85,9 | −0,024 | +0,067 |
| terreno | reserve | 0 | 0,024 | 0,0 | +0,064 | −0,067 |
| terreno | passive | 0 | 0,029 | 0,0 | +0,067 | −0,056 |
| terreno | channel | 0 | 0,024 | 37,7 | −0,040 | +0,068 |

O que os resultados mostram até aqui:
- Nenhum modo cria nós sem vizinho mais baixo: no grafo, a garantia do artigo (sem bacias endorreicas) se mantém com o rio explícito. No terreno interpolado ela não vale por completo (ver [Estudo no terreno reconstruído](#estudo-no-terreno-reconstruído)).
- A proposta controla a altura do leito: o erro fica no piso de quantização (o menor possível com 12 alturas). O erro da baseline em relação aos perfis é de 0,04 a 0,10.
- Há dois efeitos distintos, e cada variante produz um:
  - **Corredor rebaixado** (`reserve`, `passive`, e também a `baseline`): o rio vira semente, o crescimento se espalha a partir dele e as margens recebem as senhas seguintes. O terreno desce numa faixa de ~60 a 100 m (até +0,16 com o perfil baixo, igual à baseline), mas o leito fica na mesma altura das margens: um lóbulo largo, sem a forma de vale (leito entalhado ~0%, inclusive na baseline).
  - **Leito entalhado** (`channel`): o rio recebe a altura pedida, mas não semeia as margens, que ficam com a altura natural. O leito fica abaixo das duas margens em 38 a 86% dos nós, conforme o perfil, e o canal aparece no terreno. O corredor em volta não desce, e surge um **degrau**: a margem leste fica ~0,07 mais alta do que no controle, porque os nós do rio, que nunca entram na frente, funcionam como parede permanente e o lado leste só é alcançado contornando o rio (confirmado pela varredura do atraso, abaixo).
- Um vale de rio real combina os dois efeitos (canal entalhado dentro de um vale mais largo). Nenhuma das variantes acima faz as duas coisas; o canal com espalhamento atrasado (seção seguinte) faz.

As definições de cada métrica estão no [dicionário de métricas](#dicionário-de-métricas).

Limitações conhecidas destes resultados preliminares:
- O canal tem a largura de um nó (~17 m entre nós vizinhos); o rio pintado da baseline tem ~50 m.
- O perfil `terreno` usa as alturas do próprio controle; os perfis lineares foram escolhidos pela equipe.
- O traçado segue só o braço esquerdo do rio da Figura 11.
- As métricas desta seção usam as alturas do grafo (12 níveis). As medições no terreno interpolado estão no [estudo no terreno reconstruído](#estudo-no-terreno-reconstruído) e na [drenagem no terreno](#drenagem-no-terreno-interpolado).

## Canal com espalhamento atrasado (varredura)

```bash
bash scripts/experiment-delay.sh
```

O modo `channel` aceita `--spread-delay D` (em níveis de altura; 1 nível = nós / caixas do histograma senhas): o nó do rio recebe a altura pedida e só passa a espalhar o crescimento D níveis depois. Durante o atraso as margens ficam mais altas que o leito (entalhe); depois o rio espalha e o entorno desce (corredor). `D = 0` é idêntico à `reserve` e D ausente (nunca espalha) é idêntico ao `channel`, byte a byte. A varredura roda D = 0; 0,5; 1; 2; nunca, mais o controle, nos perfis baixo e terreno (5 sementes; ~8 minutos). Resultados em `results/experiment-delay/` (página em `results/experiment-delay/index.html`).

Perfil baixo (média de 5 sementes; em todas as linhas: 0 nós sem vizinho mais baixo e erro no leito 0,023, o piso):

| D (níveis) | Leito entalhado nos dois lados (%) | Rebaixamento do corredor 0–60 m | Degrau (assimetria extra) |
|---|---|---|---|
| 0 (= reserve) | 0,4 | +0,160 | −0,068 |
| 0,5 | 18,8 | +0,136 | −0,050 |
| 1 | 64,6 | +0,113 | −0,067 |
| **2** | **85,9** | **+0,071** | **−0,056** |
| nunca (= channel) | 85,9 | −0,024 | +0,067 |

No perfil terreno, a tendência é a mesma, mas mais fraca (D = 2: 36,7% de entalhe, corredor +0,003), porque o leito pedido fica só 0,1 abaixo do terreno natural.

O que a varredura mostra:
- O entalhe cresce com o atraso e satura em D = 2; o corredor diminui com o atraso.
- O degrau só aparece quando o rio **nunca** espalha: com qualquer atraso finito, depois de liberado o rio deixa o crescimento atravessar, e o outro lado não fica atrasado. Isso confirma a hipótese da parede (permanente) para o degrau do `channel`.
- Com D = 2 e o perfil baixo, o rio fica entalhado nos dois lados **e** dentro de um corredor rebaixado, sem degrau: a primeira variante com a forma de um vale de rio. No terreno, aparece como um canal dentro de uma faixa mais escura dos dois lados.

## Validação por drenagem

A forma do vale não diz se o terreno funciona como um rio. Para isso, a drenagem segue a água: cada nó fora da costa manda a água para o vizinho de **menor senha**. Como a altura cresce com a senha, esse vizinho é também o mais baixo; entre vizinhos da mesma altura (o terreno só tem 12), vence o que o crescimento alcançou antes, isto é, o lado de onde o terreno vem subindo (papel parecido com o do tratamento de áreas planas nas ferramentas de geoprocessamento). Pela garantia do artigo, no grafo o caminho sempre desce e termina na costa, sem poças nem ciclos.

```bash
bash scripts/analysis.sh    # ~15 s; os scripts dos experimentos já rodam isto no final
```

O `analysis.sh` refaz, a partir dos resultados existentes (sem rodar o programa), as métricas de forma (`metrics.py`), a drenagem (`drainage.py`: um `drainage.svg` por execução e `drainage.md` por perfil), as páginas interativas, a tabela consolidada com o critério e a figura da troca (`summary.py`, em `results/summary/`), os arquivos do artigo e a página de resultados. Rodá-lo de novo sobre os mesmos resultados não altera nenhum arquivo.

**Critério de "bom resultado", fixado antes de rodar a drenagem nas variantes do rio:** a variante passa se, em média nas mesmas sementes, as três métricas estáveis de drenagem (caminho da água sobre o rio, leito na rede de canais e bacia do rio) forem **pelo menos iguais às da baseline** (o método do artigo), com as travas respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline. As previsões registradas antes de rodar (caminho sobre o rio de 95 a 100%, rede de canais ≥ 50%, bacia incerta) se confirmaram.

Perfil baixo, média das sementes 239 a 243 (tabela completa em `results/summary/perfil-baixo.md`):

| Variante | Leito entalhado (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Bacia − baseline | Veredito |
|---|---|---|---|---|---|---|
| Controle (sem rio) | 0,9 | 38,0 | 19,7 | 32,7 | −20,1 p.p. | — |
| Baseline (artigo) | 0,0 | 85,0 | 50,4 | 52,8 | — | referência |
| Reserve (D = 0) | 0,4 | 99,8 | 83,6 | 49,2 | −3,6 p.p. | não passa |
| Canal D = 1 | 64,6 | 99,8 | 84,0 | 41,4 | −11,4 p.p. | não passa |
| Canal D = 2 | 85,9 | 99,8 | 82,8 | 32,7 | −20,1 p.p. | não passa |
| Canal (nunca espalha) | 85,9 | 99,8 | 82,8 | 12,5 | −40,3 p.p. | não passa |

**Nenhuma variante passa**, nos três perfis, e sempre pela bacia do rio. O canal D = 2 conduz a água pelo leito melhor que a baseline (+14,8 p.p. no caminho sobre o rio; +32,4 p.p. na rede de canais), mas a parte do terreno que drena para o rio fica igual à do terreno sem rio (32,7%, contra 52,8% da baseline, ou 38% a menos), e é menor que a da baseline nas 5 sementes.

O que isso mostra: há uma **troca entre forma e captação** (figura em `results/summary/tradeoff-baixo.svg`).
1. Quando o rio espalha o crescimento (D = 0), o terreno em volta nasce a partir dele: as encostas se inclinam para o rio e a água desce até ele (bacia grande), mas as margens ficam na altura do leito (sem entalhe).
2. Quando o rio atrasa ou nunca espalha, o terreno em volta nasce da costa, como no terreno natural: o leito fica entalhado, mas as encostas continuam inclinadas para a costa, e a água passa ao lado do rio.
3. Nenhuma variante faz as duas coisas, nem a baseline (que capta bem e não entalha).

Cuidados com estas métricas:
- No nosso método, os nós do rio recebem senhas baixas que sobem da foz para a nascente, então a água do leito desce pela própria fila do rio: o caminho sobre o rio (~100%) é quase garantido por construção. A bacia e a rede de canais dependem do terreno gerado em volta e são as que testam alguma coisa.
- "Água chega à foz", área drenada e Strahler na foz são frágeis: toda a água do leito sai por um único caminho final, então cada execução vira um "sim ou não" que depende da tolerância de 30 m (na baseline, semente 239, a água desce pelo rio inteiro e desemboca ~70 m ao lado da foz desenhada). Aparecem nas tabelas, mas não entram no critério.
- A drenagem desta seção é medida no grafo (12 alturas). A medição no terreno interpolado foi feita depois, no experimento 10 ([drenagem no terreno](#drenagem-no-terreno-interpolado)): grafo e terreno concordam nas variantes sem faixa baixa, mas não nas que têm faixa baixa.

## Estudo no terreno reconstruído

Trazido da branch `docs/viabilidade-curso-dagua` (autoria preservada nos commits). As métricas acima usam as alturas dos nós do grafo. O programa, porém, entrega um terreno interpolado a partir das curvas de nível. Este estudo exporta esse terreno final e mede nele as mesmas propriedades.

- **Exportação do terreno:** cada execução grava também `field.bin` (512 × 512 alturas, as mesmas do `terrain.png`), `field.json` (caixa, escala, orientação, hash) e `domain.bin` (máscara de terra). Uma rampa conhecida confere eixos e escala.
- **Guardas:** se o crescimento não terminar, a execução falha antes de exportar; a ordem de chegada é validada; arquivos de uma tentativa antiga não passam por novos.
- **Cortes transversais:** seções perpendiculares ao rio a cada 2 m, até 60 m de cada lado; entalhe no campo e p95 da variação transversal (cota normalizada por metro).
- **Segundo traçado** (`experiments/confirm/`): o mesmo rio deslocado lateralmente em até 40 m, com mapa P próprio, congelado (hashes no manifesto) antes de gerar.
- **Piloto de suavização das margens:** recusado pelos critérios fixados antes (criou 1.622 células sem descida até a costa). Fica desligado.

Perfil baixo, média das sementes 239 a 243 (`artifacts/execucao-2026-11-21/e3` e `e5`):

| Traçado | Condição | Erro nos nós | Erro no terreno | Entalhe nos nós (%) | Entalhe no terreno (%) | p95 transversal |
|---|---|---|---|---|---|---|
| Original | Baseline | 0,04055 | 0,03938 | 0,0 | 0,00 | 0,002765 |
| Original | Canal D = 1 | 0,02304 | 0,03144 | 64,6 | 14,37 | 0,005232 |
| Original | Canal D = 2 | 0,02304 | 0,03423 | 85,9 | 76,60 | 0,009144 |
| Segundo | Baseline | 0,04605 | 0,03213 | 0,0 | 0,00 | 0,001232 |
| Segundo | Canal D = 1 | 0,02405 | 0,03229 | 65,1 | 18,63 | 0,005305 |
| Segundo | Canal D = 2 | 0,02405 | 0,03525 | 85,0 | 80,44 | 0,009122 |

O que mostra:
- O ganho no erro do leito nos nós não chega ao terreno final. No segundo traçado, o erro no terreno de D = 2 fica maior que o da baseline.
- O entalhe de D = 2 se mantém no terreno e se repete no segundo traçado, acompanhado de margens mais íngremes (p95 de 3 a 7 vezes o da baseline).
- Nenhuma execução, nem a baseline, tem o percurso do rio descendo sem subir em nenhum trecho do terreno interpolado. Isso trata do percurso indicado; não prova que o terreno inteiro seja fechado.

Conferido nesta integração (WSL, Ryzen 7 5700X): o programa com a instrumentação reproduz as execuções publicadas (baseline e D = 2, perfil baixo, semente 239) com nós, posições, ordem de chegada e alturas idênticos nos 2.986 nós, e passa a gravar o terreno. Os 40 testes leves passam e `analysis.sh` aceita todas as execuções pelo validador novo, sem mudar nenhum número.

```bash
python3 -m unittest discover -s tests                      # regressões leves, sem Qt
APPISO_BUILD_SUBDIR=build-integracao bash scripts/setup.sh  # compila sem tocar em build/
python3 scripts/field_study.py --help                       # bancada no terreno reconstruído
```

A operação com `mise` (`mise.toml`) é opcional: cada tarefa chama um script de `scripts/`, que também pode ser rodado direto. Os campos gerados (`field.bin`) não são versionados. Ficaram só na branch de origem: planos, decisões (ADRs), registros de processo, o patch de entrega e o relatório interno de 21/11.

## Experimentos para melhorar a drenagem

Feitos depois do artigo v1, na branch `experimentos-drenagem`, e base do [artigo v2](paper/artigo-v2.md); o artigo v1 (`paper/artigo.md`) não os usa. O registro completo está em [docs/experimentos-drenagem.md](docs/experimentos-drenagem.md): previsões antes de rodar, resultados, conferência nas imagens e como reproduzir.

| # | O que testou | Resultado principal (perfil baixo) |
|---|---|---|
| 1 | Atrasos intermediários (D = 0,25 a 4) | O entalhe satura por causa da medida (limiar de 1 nível), não do vale; D = 2 é o ponto eficiente |
| 2 | Faixa de margem semeada | Sementes isoladas criam poças; a bacia cai |
| 3 | Faixa ligada ao leito por corredores ("pente") | Zero poças; a bacia sobe (pente B: 62,3%, acima da referência, mas sem entalhe) |
| 4 | Pente B no segundo traçado | Captação no nível da referência (63,2% contra 60,6%) |
| 5 | Pente com faixa 2 níveis acima | Entalhe 99,6% e bacia 39,8%: melhor que D = 2 (85,9% e 32,7%) nas duas medidas |
| 6 | 5 rios gerados por regra (`make_rivers.py`) | Pente +2 domina D = 2 em 5 de 5 rios (sobretudo pelo entalhe); pente B capta no nível da referência; nenhuma condição passa no critério revisado |
| 7 | Pente duplo (faixa alta perto do leito + faixa baixa longe) | Primeira variante a passar no critério revisado no perfil baixo: entalhe 80,0% e bacia 53,9% (referência 52,8%); folga pequena, não passa no perfil terreno |
| 8 | Pente duplo nos 5 rios e no segundo traçado | Não se generaliza: passa em 0 de 6; a bacia fica de 1,0 a 4,8 p.p. abaixo da referência, com entalhe de 60 a 70% |
| 9 | Pente duplo fechado na foz, corredores a cada 25 m | Não melhorou: passa em 2 de 7; recupera a água perdida pela foz (+2,4 p.p. de bacia na média), mas o entalhe cai para 34–53% |
| 10 | Drenagem no terreno interpolado (depressões preenchidas, como em SIG) | Vale para referência, D = 2 e pente +2 (correlação 0,99 com o grafo). Não vale para as faixas baixas: corredores de 1 nó somem na interpolação, e a captação do pente B cai cerca de 42 p.p. |
| 11 | Critério no terreno aplicado a todas as variantes do perfil baixo | Só o pente duplo fechado passa, e só no segundo traçado (1 de 7) |
| 12 | Pentes com corredores largos (40 m a cada 100 m) | Não resolvem: duplo largo passa em 0 de 7 (entalhe cai para 15–28%) |

```bash
python3 -m unittest discover -s tests                            # ~20 s, sem Qt: 52 testes (12 dos experimentos)
APPISO_BUILD_SUBDIR=build-experimentos bash scripts/setup.sh   # código com --seed-band
bash scripts/repro-experimentos.sh verificar                     # ~1 min: refaz a semente 239 de cada variante e compara
python3 scripts/verify_runs.py -j 4                              # 10-20 min: refaz todas as execuções (395) e compara
```

Todos os scripts dos experimentos usam o executável em `build-experimentos/` (outra pasta: defina `APPISO_BUILD_SUBDIR`). O `build/` continua com o executável das execuções publicadas antes, e o `build-integracao/`, citado no [estudo no terreno reconstruído](#estudo-no-terreno-reconstruído), é a mesma compilação feita na branch do PR; nesta branch, qualquer uma das duas compiladas a partir do código atual tem o `--seed-band`.

Com o `mise`, os mesmos comandos são tarefas (`mise run test`, `mise run setup-experimentos`, `mise run repro-check`, `mise run verify-runs`, `mise run field-drainage`, `mise run artigo-v2`…; lista em `mise.toml`). Cada tarefa só chama o script correspondente.

Testes dos experimentos (em `tests/`, rodam junto com os 40 anteriores):

| Arquivo | O que confere |
|---|---|
| `test_field_drainage.py` | Drenagem no terreno em campos sintéticos: depressão preenchida, toda a terra chega ao mar descendo, a borda da caixa não é saída, ponto de costa com mar mais alto escoa para o mar, e a bacia de um vale e de um plano |
| `test_seed_bands.py` | Regra sem poças nas execuções gravadas: com corredores, todo nó semeado tem vizinho mais baixo e não há poças; as faixas soltas do experimento 2 são o controle negativo (o teste precisa achar as poças delas) |
| `test_make_rivers.py` | A projeção do gerador aceita o traçado original e o segundo nas 5 sementes e recusa um traçado que entra no mar; regenerar os 5 rios dá os hashes do manifesto (~15 s) |

### Critérios de sucesso

| Critério | Quando vale | Exigências |
|---|---|---|
| Original | Experimentos 1 a 4 | Caminho sobre o rio, rede de canais e bacia no grafo ≥ referência; zero poças; erro no leito ≤ referência; entalhe ≥ referência |
| Revisado | A partir do experimento 5 | Igual ao original, mas o entalhe passa a exigir pelo menos metade do de D2 no mesmo traçado e perfil |
| No terreno | Experimento 11 em diante | Bacia e caminho no terreno ≥ referência no terreno; entalhe (critério revisado), poças e erro medidos nos nós |

O critério revisado existe porque o rio da referência não entalha, e a trava original valia 0%. O critério no terreno foi definido depois de ver parte dos dados do terreno, o que limita a força das conclusões do experimento 11.

### Resultados consolidados

Traçado original, perfil baixo, média das sementes 239 a 243:

| Variante | Entalhe (%) | Bacia no grafo (%) | Bacia no terreno (%) | Poças por execução |
|---|---|---|---|---|
| Referência | 0,0 | 52,8 | 53,9 | 0 |
| D2 | 85,9 | 32,7 | 32,5 | 0 |
| Faixa A | 26,3 | 21,8 | 45,0 | 18 |
| Faixa B | 40,3 | 4,6 | 4,1 | 44 |
| Pente A | 30,9 | 47,0 | 44,9 | 0 |
| Pente B | 3,6 | 62,3 | 15,1 | 0 |
| Pente +2 | 99,6 | 39,8 | 37,8 | 0 |
| Pente duplo | 80,0 | 53,9 | 42,0 | 0 |
| Duplo fechado | 36,7 | 60,2 | 57,2 | 0 |
| Pente B largo | 0,4 | 68,0 | 24,6 | 0 |
| Duplo largo | 26,3 | 66,4 | 47,2 | 0 |

Em quantos traçados cada condição passa:

| Condição | Traçados rodados | Critério revisado (grafo) | Critério no terreno |
|---|---|---|---|
| D2 | 7 | 0 | 0 |
| Pente B | 7 | 0 | 0 |
| Pente +2 | 6 | 0 | 0 |
| Pente duplo | 7 | 1 | 0 |
| Duplo fechado | 7 | 2 | 1 |
| Pente B largo | 7 | 0 | 0 |
| Duplo largo | 7 | 0 | 0 |

Escolhas de autoria e seus custos (perfil baixo, medidas do artigo; bacia em relação à referência, em p.p.):

| Configuração | O que entrega | Custo |
|---|---|---|
| Referência | Bacia de 51 a 68% | Sem entalhe; cota livre |
| D0 | Cotas prescritas | Sem vale; bacia −6 (só no traçado original) |
| D2 | Entalhe de 28 a 86% | Bacia de −19 a −28 |
| Pente +2 | Entalhe de 89 a 100% | Bacia próxima da de D2 |
| Duplo fechado | Bacia de −5 a +3 em seis traçados (−17 no rio 3) | Entalhe de 34 a 53% |

### Os sete traçados

| Traçado | Origem | Entrada |
|---|---|---|
| Original | Braço esquerdo do rio da Figura 11 (613 m) | `experiments/river-fig11-perfil-baixo.csv` |
| Segundo | Original deslocado lateralmente em até 40 m | `experiments/confirm/perfil-baixo.csv` |
| Rios 1 a 5 | Sintéticos, de 365 a 699 m, gerados por `make_rivers.py` e congelados com hashes | `experiments/rivers/rio-<k>.csv` |

Todos usam o perfil baixo (0 na foz a 0,15 na nascente). Os cinco rios sintéticos terminam no mesmo ponto interior.

### Drenagem no terreno interpolado

```bash
python3 scripts/field_drainage.py     # todas as condições dos 7 traçados, perfil baixo
python3 scripts/criterion_field.py    # critério no terreno (results/summary/criterio-campo.md)
```

1. A saída da água é o mar; a borda da caixa não é saída.
2. As depressões são preenchidas por *priority-flood* com ε (Barnes et al., 2014).
3. A direção é a D8, de maior declive.
4. O rio no terreno são as amostras a até 6 m da linha dos nós do leito.

A correlação da bacia entre grafo e terreno é 0,99 sem faixa baixa (27 pares traçado–condição) e 0,59 com todas as condições (48 pares). No traçado original, a bacia do pente B cai de 62,3% no grafo para 15,1% no terreno.

### Reprodutibilidade

- Os experimentos somam 395 execuções novas. Todas foram regeneradas a partir dos registros e comparadas nó a nó: 395 idênticas.
- A drenagem usa 530 execuções, geradas no AMD Ryzen 7 5700X com WSL2/Ubuntu 26.04, Qt 6.10.2, GCC 15.2 e CMake 4.2.3, a cerca de 8 s cada.
- Os 60 casos da avaliação anterior (erro nos nós e no terreno) foram gerados em um Mac arm64, em contêiner Ubuntu 26.04 com as mesmas versões de Qt e CMake. Nos casos conferidos, as duas máquinas produzem nós, senhas e cotas idênticos.

## Conclusão, limitações e trabalhos futuros

O leito só fica entalhado se o relevo ao redor nascer depois dele e acima dele. A água só chega ao leito se esse relevo estiver ligado a ele por caminhos descendentes. Cada corredor que leva água também corta a parede que forma o entalhe. Estruturas estreitas que captam no grafo podem desaparecer na interpolação.

**Limitações**

- Uma máscara, um histograma, um perfil de cotas nos critérios e cinco sementes.
- Os rios sintéticos terminam no mesmo ponto e usam o mesmo perfil.
- Larguras de faixa, espaçamento dos corredores e limiares sem estudo de sensibilidade.
- A bacia de uma variante varia de 2 a 8 p.p. entre sementes; não há teste de superioridade estatística.
- As faixas criam áreas planas, e o preenchimento com ε dirige a água em linha reta sobre elas.
- O entalhe das variantes é medido nos nós.

**Trabalhos futuros**

- Medir o entalhe das variantes no terreno.
- Testar estruturas semeadas largas o bastante para sobreviver à interpolação sem cortar as paredes.
- Avaliar a sensibilidade aos parâmetros das faixas e a outras máscaras.

## Arquivos do artigo

O manuscrito é [paper/artigo.md](paper/artigo.md). Para compilar:

```bash
bash scripts/analysis.sh            # refaz as peças da drenagem em paper/gerado/
python3 scripts/build_article.py    # artigo.md -> paper/artigo.tex -> output/pdf/artigo.pdf
```

O artigo usa o **modelo oficial da disciplina** (`paper/modelo-oficial/`, como recebido). O `paper/modelo-cg2026.tex` é esse mesmo modelo adaptado para o Pandoc. O preâmbulo é idêntico, com duas exceções: as caixas de orientação ficam desligadas, como pede o README do modelo, e um bloco no fim carrega TikZ e os números gerados. A estrutura de seções segue a do modelo: Introdução, Trabalho de Referência e Trabalhos Relacionados, Proposta, Implementação, Metodologia Experimental, Resultados, Discussão e Conclusão.

O `build_article.py` precisa do Pandoc e de um compilador de LaTeX: Tectonic, se instalado, ou `latexmk` com o TeX Live, com `biber` para a bibliografia (`biblatex`). O modelo usa a fonte `newtx`, que no Ubuntu vem no pacote `texlive-fonts-extra`. Como alternativa, dá para copiar a distribuição do CTAN para `~/texmf` e rodar `updmap-user --enable Map=newtx.map`. As figuras que vêm de imagens no Markdown ocupam as duas colunas; as escritas em LaTeX no manuscrito (com opção de posição, como `[tb]`) ficam como estão. A bibliografia está em `paper/referencias.bib`, com metadados conferidos no Crossref.

A seção de drenagem do artigo usa peças geradas a partir dos resultados (pelo `analysis.sh`, ou só esta parte com `python3 scripts/article_assets.py`), para que o texto não tenha números digitados à mão. Os nomes seguem o artigo: a baseline é a "referência", D0 é o `reserve` e "sem liberação" é o `channel`. O `passive` não é descrito no artigo e fica fora destas peças.

**Artigo v2.** Uma segunda versão, [paper/artigo-v2.md](paper/artigo-v2.md), reescreve o artigo em torno dos experimentos de drenagem 1 a 12 ([docs/experimentos-drenagem.md](docs/experimentos-drenagem.md)): curva do atraso, faixas semeadas e pentes, sete traçados e drenagem no terreno interpolado. Usa o mesmo modelo e a mesma bibliografia; o artigo v1 não muda. As peças ficam em `paper/gerado-v2/` (macros com prefixo `\V`), e o modelo passou a aceitar `header-includes`, sem efeito no v1 (o `.tex` do v1 sai idêntico). Para compilar, depois de `analysis.sh` e `field_drainage.py`:

```bash
python3 scripts/article_assets_v2.py   # paper/gerado-v2/
python3 scripts/build_article_v2.py    # artigo-v2.md -> paper/artigo-v2.tex -> output/pdf/artigo-v2.pdf
```

| Arquivo em `paper/gerado/` | Conteúdo |
|---|---|
| `numeros.tex` | Macros com os números citados no texto (ex.: `\BaciaDdois` = 32,7), carregadas pelo `academico.tex` |
| `tab-resultados.tex` | Forma e drenagem no grafo, valores médios por condição (Tabela 2) |
| `tab-criterio.tex` | Critério de validação: diferença para a referência e se passa (Tabela 3) |
| `tab-perfis.tex` | Entalhe, bacia e critério nos perfis baixo e terreno (Tabela 4) |
| `fig-troca.tex` | Figura da troca entre leito entalhado e bacia do rio (TikZ) |
| `fig-drenagem-<variante>.tex` | Terreno com a rede de drenagem e o rio desenhado (TikZ sobre `terreno-<variante>.png`), semente 239 |

As figuras usam `\figw` (largura) e `\geradodir` (pasta dos PNG), que podem ser redefinidos antes de cada `\input`.

## Dicionário de métricas

Como ler as comparações: porcentagens são comparadas em **pontos percentuais** (p.p.), a diferença direta entre as duas porcentagens (de 52,8% para 32,7% = −20,1 p.p.). A **variação relativa** (−38%) aparece só no texto. Toda comparação é **pareada**: cada execução é comparada com o controle ou a baseline da mesma semente aleatória. Alturas são normalizadas em [0, 1]; um nível de altura (caixa do histograma) vale ≈ 0,09.

| Métrica | O que mede, na prática | Unidade | Como ler | Papel |
|---|---|---|---|---|
| Nós sem vizinho mais baixo | Pontos do grafo de onde a água não teria para onde escorrer (poças, ou bacias endorreicas) | contagem | Deve ser 0 (garantia do artigo, no grafo; não cobre o terreno interpolado) | Trava |
| Erro no terreno | Erro no leito medido no terreno interpolado, nas mesmas posições | altura | Menor é melhor; pode diferir do erro nos nós | Descritiva |
| Entalhe no terreno | Leito entalhado medido em cortes perpendiculares ao rio no terreno interpolado | % das seções válidas | Maior = mais forma de vale no terreno final | Descritiva |
| p95 transversal | Variação de altura entre amostras vizinhas nos cortes (percentil 95) | altura por metro | Maior = margens mais íngremes | Descritiva |
| Erro no leito | Diferença entre a altura que o usuário pediu e a gerada, nos pontos do rio | altura | Menor é melhor; nunca fica abaixo do piso | Trava (≤ baseline) |
| Piso de quantização | Menor erro possível, porque o terreno só tem 12 alturas | altura | Referência para o erro | Referência |
| Leito entalhado nos dois lados | Parte do rio que fica pelo menos um nível abaixo da margem esquerda **e** da direita (médias a 20–60 m, cada lado separado) | % dos pontos do rio | Maior = mais forma de vale; terreno natural ≈ 1% | Trava (≥ baseline) e descritiva |
| Rebaixamento do corredor | Quanto a faixa de 0–60 m em volta do rio ficou mais baixa que no terreno sem rio | altura | Positivo = vale largo em volta do rio | Descritiva |
| Degrau entre as margens | Quanto o rio mudou a diferença de altura entre as duas margens, em relação ao terreno sem rio | altura | ≈ 0 = sem degrau; positivo = rio virou parede | Descritiva |
| Isolinhas que cruzam o rio | Quantas vezes a altura muda ao longo do leito (cada mudança forma o "V" das curvas de nível) | contagem | Mais cruzamentos = rio que desce pelo relevo | Descritiva |
| Caminho da água sobre o rio | Partindo de cada ponto do leito, a parte do caminho até o mar a até 20 m do traçado | % do caminho | Maior = a água segue o rio desenhado | Critério (quase garantido no nosso método) |
| Leito na rede de canais | Parte do rio que recebe água de pelo menos 30 pontos (≈ 1% do terreno) | % dos pontos do rio | Maior = o leito é de fato um canal coletor | Critério |
| Bacia do rio | Parte do terreno cuja água passa pelo rio antes de chegar ao mar | % do terreno | Maior = o rio capta a água das encostas | Critério |
| Terreno que drena para poças | Parte do terreno cuja água termina num nó sem vizinho mais baixo (poça), sem chegar à costa | % do terreno | Deve ser 0; só aparece quando sementes isoladas quebram a garantia do grafo (experimento 2 de drenagem) | Descritiva (as poças falham a trava) |
| Água chega à foz | Parte do leito cuja água termina na costa a até 30 m da foz desenhada | % dos pontos do rio | Frágil (um único caminho final por execução) | Descritiva |
| Área drenada na foz | Água que chega à costa na zona da foz | % do terreno | Frágil, pelo mesmo motivo | Descritiva |
| Ordem de Strahler na foz | Hierarquia da rede de canais: 1 = canal sem afluentes; sobe quando dois canais da mesma ordem se juntam | ordem | Maior = rede mais ramificada chegando à foz | Descritiva |
| Tempo de crescimento | Tempo do Open Eden Growth | ms | Custo da proposta | Descritiva |
| Bacia do rio no terreno | Terra cuja água passa pelo rio antes do mar, no terreno interpolado | % da terra | Maior = mais captação no terreno que o usuário vê | Critério no terreno |
| Caminho sobre o traçado no terreno | Parte do percurso da água, do rio ao mar, a até 20 m do rio | % do caminho | Maior = a água segue o rio | Critério no terreno |
| Terra elevada pelo preenchimento | Depressões fechadas e áreas planas elevadas pelo ε | % da terra | Quanto o preenchimento interferiu | Descritiva |
| ~~Abaixo das margens imediatas~~ | Comparava a ordem de chegada, e não a altura | % | **Não usar:** ordens diferentes caem na mesma altura (75% por senha contra 0% por altura) | Descartada |

## Decisões de implementação (provisórias)

| Decisão | Escolha atual |
|---|---|
| D1. Crescimento chega ao rio antes da hora | Variantes implementadas para comparação: `reserve`, `passive` e `channel` (com atraso de espalhamento `--spread-delay`) |
| D2. Rio que "sobe" | Máximo acumulado da foz para a nascente (contado em `run_info.txt`) |
| D3. Entrada | CSV `x,y,elevation`: metros no domínio `Box2(500)` e altura **normalizada [0, 1]**, da foz para a nascente |
| D4. Linha → nós do grafo | Nó mais próximo a cada passo de r/4 ao longo da linha; buracos contados em `run_info.txt` |
| D5. Condições | Baseline com o rio no mapa P; controle e proposta com P uniforme; demais entradas iguais |

Para rodar um modo isolado (os caminhos são relativos a `contours/AppIso/AppIso`, a pasta de trabalho do `run.sh`; `--stay` mantém a janela aberta para ver o terreno em 3D):

```bash
bash scripts/run.sh --experiment channel --spread-delay 2 --river ../../../experiments/river-fig11-perfil-baixo.csv --seed 239 --out ../../../results/teste/ --stay
```

Para o pente duplo (a opção `--seed-band` pode ser repetida):

```bash
bash scripts/run.sh --experiment channel --spread-delay 2 --seed 239 --river ../../../experiments/river-fig11-perfil-baixo.csv --seed-band 20,40,2,50 --seed-band 60,100,0,50 --out ../../../results/teste/
```

Sintaxe completa (3, 4, 6 ou 7 valores):

```
--seed-band interno,externo,deslocamento[,espaçamento[,alcance-barragem,deslocamento-barragem[,meia-largura-corredor]]]
```

| Valor | Significado |
|---|---|
| `interno`, `externo` | Distâncias da faixa ao traçado, em metros |
| `deslocamento` | Níveis acima do leito |
| `espaçamento` | Distância entre corredores, em metros (0 ou ausente: sem corredores) |
| `alcance-barragem` | Distância até a costa em que vale a barragem, em metros |
| `deslocamento-barragem` | Níveis acima do leito dentro da barragem |
| `meia-largura-corredor` | Metade da largura do corredor, em metros (0 ou ausente: um nó) |

## Modificações em relação ao original

O commit com a tag `original` contém o código dos autores (commit `090e35a`) sem alterações. Todas as mudanças da equipe podem ser vistas com:

```bash
git diff original -- contours/
```

| Commit | Mudança |
|---|---|
| Correções de compatibilidade com Linux | 3 correções para GCC/Qt 6.10, sem mudança de comportamento (detalhes na mensagem do commit) |
| Caminhos `../images/` → `../Images/` | 26 caminhos em minúsculas que falhavam no Linux (a imagem carregava vazia, sem erro) |
| Modo em lote `--figure 11 --out <pasta>` | Gera uma única figura do artigo e fecha (`main.cpp`); sem a opção, comportamento original |
| Rios com elevação explícita (proposta) | Arquivos novos `river-generation.h/.cpp` (subclasse de `IsoVectoGenerationV1`, sem alterar o original) e `river-experiment.cpp`; opções `--experiment` (`baseline`, `control`, `reserve`, `passive`, `channel`), `--river`, `--seed`, `--spread-delay`, `--stay` |
| Faixa de margem semeada e pente (branch `experimentos-drenagem`) | Opção `--seed-band` (sintaxe completa [acima](#decisões-de-implementação-provisórias)) no modo `channel` (`river-experiment.cpp`, `river-generation.cpp`, `main.cpp`): nós a uma distância fixa do traçado viram sementes que entram na frente na hora. Com espaçamento, corredores ligam a faixa ao leito, com alvos crescentes, sem poças. Sem a opção, idêntico ao anterior (conferido nó a nó) |
| Instrumentação (branch `docs/viabilidade-curso-dagua`) | `field-export.cpp` (terreno numérico), `rank-validation.h`, `growth-regression.cpp` (crescimento bloqueado), guardas em `river-experiment.cpp`/`main.cpp` e protótipo `bank-adaptation.h` (desligado por padrão); as execuções sem as opções novas ficam idênticas às publicadas |

## Problemas conhecidos

- **Modos *Eroded* e *Export PBR*:** os caminhos dos shaders de erosão no código original não correspondem às pastas reais (por exemplo, `LibHeightfield/LibHeightfield/Shaders`). Por isso, esses modos devem falhar (ainda não corrigido nem testado).
- **Não defina `ARCHESLIBDIR`:** com essa variável definida, o código usa os caminhos acima literalmente, sem nenhum fallback.
- **Encoding:** alguns arquivos do original (por exemplo, `graph.h`) têm comentários em Latin-1. Edite-os com o encoding *ISO 8859-1* para não alterar linhas que não foram mexidas.

## Uso de ferramentas de IA

| Ferramenta | Atividade | Como a equipe verificou |
|---|---|---|
| Claude Code (Anthropic) | Análise da estrutura do código original (C++/Qt) e localização dos componentes do algoritmo | Leitura dos arquivos indicados e comparação com o artigo |
| Claude Code | Diagnóstico dos erros de compilação no Linux e das 3 correções de compatibilidade | Compilação e execução; diff revisado (`git diff original`) |
| Claude Code | Diagnóstico de problemas de ambiente no WSL (links de dados, GLEW/Wayland, GPU) e scripts `setup.sh`/`run.sh` | Execução do programa pelos scripts |
| Claude Code | Apoio na leitura do artigo e no levantamento das limitações | Conferência com as seções 6.5 e 6.6 do artigo |
| Claude Code | Rascunho dos slides do Checkpoint 1 | Revisão e apresentação pela equipe |
| Claude Code | Modo em lote, correção dos caminhos, diagnóstico da não reprodutibilidade (`QT_HASH_SEED`) e script da baseline | Execuções repetidas com comparação byte a byte dos arquivos gerados |
| Claude Code | Implementação da proposta (rio como semente), scripts do experimento e das métricas, página de comparação | Teste de fidelidade (modo `baseline` gera isolinhas idênticas às da Figura 11 original); execução com 5 sementes |
| Claude Code | Variantes `control`, `channel` e espalhamento atrasado; métricas de forma do vale; análise dos resultados; material de estudo e relatório da implementação para o NotebookLM | Testes de sanidade byte a byte (`--spread-delay 0` idêntico à `reserve`; sem atraso idêntico ao `channel`); comparação das métricas com as imagens pela equipe, que identificou métricas enganosas depois corrigidas |
| Claude Code | Script de drenagem (`drainage.py`), tabela consolidada e figura da troca (`summary.py`), dicionário de métricas e análise dos resultados | Critério de validação e métricas escolhidos pela equipe antes de rodar; mapas de drenagem conferidos contra as imagens do terreno (controle × baseline × canal) |
| Claude Code | Arquivo de bibliografia e script dos arquivos do artigo (`article_assets.py`: números, tabelas e figuras em LaTeX) | Referências tiradas da lista do artigo base e conferidas no Crossref (DOI, volume, páginas); números do artigo conferidos contra o README e a tabela consolidada |
| Codex (OpenAI) | Na branch `docs/viabilidade-curso-dagua`: instrumentação (guardas, exportação do terreno, diagnósticos), bancadas, análise dos dados e redação do artigo candidato | Verificadores e testes da própria branch; nesta integração, reprodução idêntica das execuções publicadas e 40 testes executados |
| Claude Code | Integração das duas frentes nesta branch (seleção das partes, junção do README e do `.gitignore`) | Compilação, comparação nó a nó com as execuções publicadas, testes e `analysis.sh` sem mudança de números |
| Claude Code | Rascunho da seção de drenagem no artigo (método, resultados, discussão), passagem do artigo para o modelo oficial da disciplina (reorganização nas seções do modelo, resumo em inglês, equações, listagens, trabalhos relacionados) e adaptação do `build_article.py` ao `latexmk` | Números do texto vêm de macros geradas dos resultados; PDF compilado e conferido página a página; texto a revisar pela equipe |
| Claude Code | Experimentos de drenagem (branch `experimentos-drenagem`): propostas de desenho, opção `--seed-band` em C++, scripts de execução, análise e reprodução, testes em `tests/` (`test_field_drainage.py`, `test_seed_bands.py`, `test_make_rivers.py`), tarefas no `mise.toml` e o registro em `docs/experimentos-drenagem.md` | Escolha de cada experimento e do critério revisado pela equipe; previsões commitadas antes de rodar; regressão nó a nó sem a opção; mapas de drenagem conferidos contra as imagens; reprodução verificada (`repro-experimentos.sh verificar`) |
| Claude Code | Rascunho do artigo v2 (`paper/artigo-v2.md`), scripts das peças e da compilação (`article_assets_v2.py`, `build_article_v2.py`) e página dos principais resultados (`results_page_v2.py`) | Números, tabelas e figuras gerados dos resultados e conferidos contra `docs/experimentos-drenagem.md` e `criterio-campo.md`; referência nova conferida no Crossref; PDF conferido página a página; texto a revisar pela equipe |
| NotebookLM (Google) | Organização e estudo do artigo | Conferência com o texto do artigo |

As decisões de projeto (escolha do problema, proposta, métricas) foram tomadas pela equipe.

## Licença

O código em `contours/` é dos autores do artigo, sob a licença MIT ([contours/LICENSE](contours/LICENSE)). O Qt é usado sob a LGPL.