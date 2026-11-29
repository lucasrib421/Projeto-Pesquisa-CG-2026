---
title: "Entalhe e captação em leitos fluviais prescritos na síntese de terrenos por iso-contornos: faixas semeadas e drenagem no grafo e no terreno"
author:
  - Lucas Santos
  - João Victor
  - Luis Fhilipe
institution: "Instituto Federal do Norte de Minas Gerais -- IFNMG, Campus Montes Claros"
header-includes:
  - \input{gerado-v2/numeros}
  - \usepackage{placeins}
abstract: |
  A síntese de terrenos por iso-contornos controla o relevo por curvas, histograma de elevações e mapas de probabilidade, mas não impõe a cota de cada ponto de um rio. Estendemos a implementação do método para prescrever um leito com cotas e atrasar sua propagação no crescimento do relevo, e investigamos se esse leito pode ao mesmo tempo ficar entalhado e recolher a água do terreno ao redor. Em doze experimentos com previsões registradas antes de cada rodada, em sete traçados e cinco sementes, medimos a drenagem no grafo de crescimento e no terreno interpolado, com depressões preenchidas como em sistemas de informação geográfica. O atraso troca captação por entalhe: atrasando o leito em duas classes de elevação, ele fica entalhado em \VEntalheDdois{}% dos nós, mas a parte do terreno que drena para ele cai de \VBaciaRef{}%, no rio do método original, para \VBaciaDdois{}%, ou \VBaciaDdoisRel{}% a menos. Propomos faixas de nós semeadas no crescimento, ligadas ao leito por corredores com alvos crescentes, regra que impede depressões fechadas. Uma faixa dois níveis acima do leito entalha \VEntalheMaisDois{}% e capta \VBaciaMaisDois{}%, superando o atraso nas duas medidas, no grafo, em todos os traçados testados. Combinar uma faixa alta junto ao leito com uma faixa baixa mais distante alcança, no grafo, a captação do rio original em um traçado, mas não nos demais. No terreno interpolado, grafo e terreno concordam nas variantes sem faixa baixa (correlação \VCorrSemFaixa{}); já a captação de uma faixa baixa ligada ao leito era um efeito do grafo e cai de \VBaciaPenteB{}% para \VBaciaCampoPenteB{}% do terreno. Nenhuma variante alcança as duas metas no terreno de forma robusta: nesta família de métodos, entalhe e captação permanecem em compromisso.
keywords: "Computação Gráfica; síntese de terrenos; iso-contornos; autoria de rios; drenagem."
abstract-en: |
  Iso-contour terrain synthesis controls relief through curves, an elevation histogram and probability maps, but it does not impose the elevation of each point of a river. We extend the method's implementation to prescribe a riverbed with elevations and to delay its propagation during relief growth, and we investigate whether such a bed can be incised and, at the same time, collect water from the surrounding terrain. In twelve experiments with predictions registered before each run, over seven traces and five seeds, we measure drainage both on the growth graph and on the interpolated terrain, with depressions filled as in geographic information systems. The delay trades catchment for incision: delaying the bed by two elevation classes incises it at \VEntalheDdoisEn{}% of its nodes, but the share of the terrain draining into it drops from \VBaciaRefEn{}% for the original method's river to \VBaciaDdoisEn{}%, i.e. \VBaciaDdoisRelEn{}% less. We propose bands of nodes seeded during growth and linked to the bed by corridors with increasing targets, a rule that prevents closed depressions. A band two levels above the bed reaches \VEntalheMaisDoisEn{}% incision and \VBaciaMaisDoisEn{}% catchment, beating the delay on both measures, on the graph, on every trace tested. Combining a high band next to the bed with a low band farther away matches the original river's catchment on the graph on one trace, but not on the others. On the interpolated terrain, graph and terrain agree for variants without a low band (correlation \VCorrSemFaixaEn{}), whereas the catchment of a low band linked to the bed was a graph artefact, dropping from \VBaciaPenteBEn{}% to \VBaciaCampoPenteBEn{}% of the terrain. No variant robustly reaches both goals on the terrain: in this family of methods, incision and catchment remain in a trade-off.
keywords-en: "Computer Graphics; terrain synthesis; iso-contours; river authoring; drainage."
---

# Introdução

Na modelagem de ambientes virtuais, controlar onde um vale aparece e como seu leito se distribui em altura é uma tarefa de autoria geométrica. Um canal visualmente reconhecível, uma linha com cotas prescritas e um rio que de fato recolhe a água das encostas são, porém, propriedades distintas. Um leito pode estar escavado abaixo das margens e ainda assim receber pouca água, se as encostas ao redor descem para outro lugar.

Huftier et al. [-@huftier2026] propõem a geração e edição de terrenos baseadas em iso-contornos. O método combina crescimento estocástico sobre um grafo, distribuição desejada de elevações e controles espaciais. Um mapa de probabilidade pode favorecer um vale, mas não especifica a altura de cada ponto do leito. Na seção 6.6, os autores apontam como direção futura rios desenhados com elevações explícitas, o que motiva este trabalho.

A extensão da equipe acrescenta ao AppIso, a implementação de referência do método, um percurso com cotas-alvo e uma política de propagação atrasada do leito. Uma primeira avaliação, com o rio do método original como referência, mostrou que o atraso produz um leito entalhado, mas que esse leito recolhe menos água das encostas: o atraso troca captação por entalhe. Este artigo parte dessa observação e pergunta: **é possível, dentro do crescimento do método, obter um leito entalhado que capte a água do relevo ao redor tão bem quanto o rio do método original, e essa resposta se mantém no terreno interpolado que o usuário vê?**

As contribuições são: (i) a caracterização da curva do atraso e do motivo de sua saturação; (ii) faixas de nós semeadas no crescimento, ligadas ao leito por corredores, com uma regra de alvos que preserva a garantia do método-base de não criar poças; (iii) a medição da drenagem no grafo e no campo interpolado, com depressões preenchidas, em sete traçados; (iv) um protocolo em que cada experimento teve desenho e previsões registrados antes de rodar, inclusive as previsões que falharam. O escopo é um curso prescrito em um domínio de síntese; não desenvolvemos rede de afluentes nem simulação de escoamento ou erosão.

# Trabalho de Referência e Trabalhos Relacionados

No método-base, um crescimento do tipo Open Eden Growth ordena os nós de uma discretização do domínio. A ordem de chegada, o rank, é convertida em elevações segundo um histograma, e o terreno é representado por curvas de nível extraídas dessa estrutura e interpoladas em um campo de alturas. Como cada nó recebe rank depois de algum vizinho, todo nó interior tem um vizinho mais baixo: o grafo não tem bacias fechadas. Essa garantia é central para a drenagem e, como mostramos, pode ser perdida por sementes mal colocadas.

O crescimento descende do modelo de Eden [-@eden1961] e de variantes fora de reticulado [@wang1995]. O problema integra a modelagem digital de terrenos, revisada por Galin et al. [-@galin2019]. Uma linha de trabalhos parte da hidrologia: Génevaux et al. [-@genevaux2013] constroem o relevo a partir de uma rede de rios, enquanto simulações de soerguimento e erosão fluvial geram terrenos cuja drenagem resulta do próprio processo [@cordonnier2016], com versões interativas [@schott2023] e em múltiplas escalas [@schott2024]. Outros trabalhos tratam o rio como objeto de autoria, em ambientes fluviais procedurais [@peytavie2019] ou na simulação de meandros [@paris2023]. Na autoria por restrições, destacam-se a difusão [@hnaidi2010], os gradientes [@guerin2022], a orometria [@argudo2019] e a modelagem vetorial [@perche2025].

Nesses métodos, a coerência hidrológica costuma ser ponto de partida ou produto da simulação. No método por iso-contornos, ela decorre da ordem de crescimento, e a pergunta passa a ser o que acontece com ela quando o leito é imposto. Para medir, usamos ferramentas de hidrologia digital: direção de descida e acumulação [@ocallaghan1984], tratamento de áreas planas [@garbrecht1997] e preenchimento de depressões por inundação priorizada [@barnes2014]. Não implementamos os métodos citados como baselines; a referência quantitativa é o AppIso com o guia de probabilidade.

# Proposta

## Leito prescrito e atraso da propagação

A entrada é uma polilinha `x,y,elevation`, ordenada da foz para a nascente, com cotas normalizadas de zero a um. A extensão projeta o traçado em nós do grafo e converte as cotas em ranks-alvo. Um nó do leito $i$ com rank-alvo $t_i$ fica reservado até que o crescimento atribua $t_i$ ranks; recebe então o rank $t_i$. Com atraso $D$, medido em classes do histograma, ele só entra na frente de crescimento depois de mais
```{=latex}
\begin{equation}
\Delta = \operatorname{round}\!\left(D\,\frac{n}{K}\right)
\label{eq:atraso}
\end{equation}
```
ranks, em que $n$ é o número de nós e $K = 12$ o de classes. Com $n = 2986$, D2 corresponde a $\Delta = 498$. Até lá, a vizinhança do leito cresce a partir da costa. Se a frente esvaziar com nós ainda reservados, o próximo é liberado à força; esses eventos são contados e não ocorreram em nenhuma execução.

O efeito do atraso é intuitivo. Quando o leito propaga cedo (D0), as margens crescem a partir dele, ficam na cota do leito e se inclinam para o rio: há captação, mas não há vale. Quando a propagação é adiada, as margens crescem a partir da costa, como no terreno sem rio: o leito fica abaixo delas, mas as encostas continuam descendo para a costa.

## Faixas semeadas e a regra sem poças

Para fazer o relevo crescer em direção ao leito depois do entalhe, semeamos **faixas** de nós a uma distância fixa do traçado. Cada nó $v$ da faixa recebe um alvo desejado $t^{*}(v)$: a classe do leito no ponto mais próximo do traçado, mais um deslocamento de $\delta$ classes. Como o leito, ele fica reservado até o crescimento atingir seu alvo, mas então entra na frente imediatamente, sem atraso.

Um nó semeado que recebe rank quando nenhum vizinho tem rank fica abaixo de todos eles: vira uma poça e quebra a garantia do método-base. Para evitá-lo, ligamos a faixa ao leito por **corredores** transversais, a cada $s$ metros ao longo do rio, formando um pente (Figura \ref{fig:pente}). Uma busca em largura parte dos nós do leito e percorre apenas nós de corredor e de faixa; cada nó $v$ alcançado a partir de $u$ recebe
```{=latex}
\begin{equation}
t(v) = \max\bigl(t^{*}(v),\; t(u) + 1\bigr).
\label{eq:alvo}
\end{equation}
```
Assim, todo nó semeado tem um vizinho com alvo estritamente menor, ativado antes; nós não alcançados não são semeados. O alvo do corredor é interpolado entre a classe do leito e a da faixa. Várias faixas podem coexistir: o corredor tem precedência sobre a faixa e, onde corredores se sobrepõem, vale o menor alvo. Duas extensões completam o desenho: uma **barragem**, que eleva a faixa externa junto à costa para que a água recolhida entre no rio pelos corredores, e a **largura** dos corredores, de um nó (cerca de 12 m) ou mais.

```{=latex}
\begin{figure}[tb]
\centering
\begin{tikzpicture}[x=0.0044\linewidth, y=0.0044\linewidth, font=\scriptsize]
\fill[orange!22] (0,60) rectangle (200,100);
\fill[orange!55] (0,20) rectangle (200,40);
\foreach \s in {0,50,100,150,200} {\fill[green!45!black, opacity=0.75] ({max(0,\s-6)},0) rectangle ({min(200,\s+6)},60);}
\draw[blue!70!black, line width=1.6pt] (0,0) -- (200,0);
\node[fill=white, inner sep=1pt] at (100,80) {faixa externa (60--100 m): classe do leito};
\node[fill=white, inner sep=1pt] at (75,30) {faixa interna (20--40 m): leito $+2$};
\node[fill=white, inner sep=1pt] at (125,50) {corredores a cada 50 m};
\node[below] at (100,-1) {leito prescrito (D2), da foz (esq.) à nascente (dir.)};
\draw[|<->|, gray] (-5,0) -- node[left] {100 m} (-5,100);
\end{tikzpicture}
\caption{Pente duplo, metade de um lado do rio, fora de escala no sentido do rio. A faixa interna levanta as margens (entalhe); a externa recolhe as encostas (captação); os corredores levam a água ao leito e cortam a parede interna.}
\label{fig:pente}
\end{figure}
```

As variantes testadas combinam esses elementos. Faixa A: 20--40 m, $+1$ classe; faixa B: 60--100 m, na classe do leito; sem corredores, ambas são "soltas". Pente A, pente B e pente $+2$ (faixa a 20--40 m, $+2$) têm corredores a cada 50 m. O pente duplo junta a faixa a 20--40 m, $+2$, com a faixa a 60--100 m; o duplo fechado acrescenta a barragem e corredores a cada 25 m; as versões largas usam corredores de 40 m a cada 100 m. O leito sempre usa D2.

# Implementação

A extensão foi escrita em C++ sobre o AppIso, com Qt 6; o código dos autores está preservado na etiqueta `original` do repositório. O modo em lote recebe `--experiment`, `--river`, `--seed` e `--spread-delay`; as faixas entram pela opção repetível `--seed-band`, com até sete valores (distâncias interna e externa, deslocamento, espaçamento dos corredores, alcance e deslocamento da barragem e meia-largura dos corredores). Sem a opção, o programa produz nós idênticos aos das execuções anteriores, o que foi conferido antes de cada experimento. A Listagem \ref{lst:faixas} resume a preparação das faixas, feita antes do crescimento, e a Listagem \ref{lst:pente} gera um pente duplo.

```{=latex}
\begin{lstlisting}[caption={Preparação das faixas e corredores antes do crescimento (simplificado).},label={lst:faixas},numbers=none,literate={ó}{{\'o}}1 {ã}{{\~a}}1 {ç}{{\c{c}}}1 {à}{{\`a}}1 {á}{{\'a}}1 {é}{{\'e}}1 {í}{{\'i}}1 {õ}{{\~o}}1 {ê}{{\^e}}1 {ú}{{\'u}}1 {â}{{\^a}}1 {ô}{{\^o}}1]
para cada nó v fora da costa e do leito:
    d = distância de v ao traçado; a = posição ao longo do rio
    se d está em [interno, externo] de alguma faixa:
        marcar v como faixa; t*(v) = classe do leito + delta
    se a está a até meia-largura de um múltiplo de s
        e d < externo:  marcar v como corredor (vence faixa);
        t*(v) interpolado entre leito e faixa (menor alvo)
    se d < alcance da barragem: usar o deslocamento dela
fila = nós do leito, com t = rank-alvo do leito
enquanto a fila não estiver vazia:
    u = retirar da fila
    para cada vizinho v de u marcado e ainda sem alvo:
        t(v) = max(t*(v), t(u) + 1)          (Eq. 2)
        colocar v na fila
nós marcados sem alvo: não semeados (contados)
\end{lstlisting}
```

```{=latex}
\begin{lstlisting}[language=bash,caption={Pente duplo no traçado original, perfil baixo, semente 239.},label={lst:pente}]
bash scripts/run.sh --experiment channel \
  --spread-delay 2 --seed 239 \
  --river ../../../experiments/river-fig11-perfil-baixo.csv \
  --seed-band 20,40,2,50 --seed-band 60,100,0,50 \
  --out ../../../results/teste/
\end{lstlisting}
```

Cada execução grava nós (posição, rank, cota, alvo, pertença a faixa ou corredor), arestas, isolinhas, imagem e o campo numérico de 512 por 512 amostras usado na imagem, além de um registro com todos os parâmetros. A drenagem, as tabelas, as figuras e os números deste texto são calculados por scripts em Python, só com a biblioteca padrão, e inseridos automaticamente. Com a semente de dispersão do Qt fixada, a mesma semente produz o mesmo grafo e os mesmos ranks.

As \VExecucoes{} execuções de drenagem foram geradas em um AMD Ryzen 7 5700X com WSL2/Ubuntu 26.04, Qt 6.10.2, GCC 15.2 e CMake 4.2.3, a cerca de 8 s cada. Os 60 casos da avaliação anterior de erro nos nós e no campo (Figura \ref{fig:erro}) foram gerados em um computador Mac arm64, em contêiner Ubuntu 26.04 com as mesmas versões de Qt e CMake; nos casos conferidos, as duas máquinas produzem nós, ranks e cotas idênticos. As 395 execuções dos experimentos de drenagem foram regeneradas a partir de seus registros e comparadas nó a nó com as originais: 395 idênticas. Código, entradas, sementes, resultados, previsões de cada experimento e instruções de reprodução estão em <https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026>, na branch `experimentos-drenagem`; ferramentas de IA auxiliaram leitura, implementação, revisão e redação, e seu uso está descrito no README.

# Metodologia Experimental

## Questão experimental

Verificamos se alguma variante com faixas semeadas obtém, ao mesmo tempo, entalhe de pelo menos metade do de D2 e captação pelo menos igual à do rio do método original, sem criar poças e sem piorar o erro de cota do leito; se isso se repete em outros traçados; e se as conclusões tiradas no grafo valem no terreno interpolado. Cada experimento respondeu a uma parte dessa questão, e seu resultado decidiu o desenho do seguinte.

## Baseline e variantes

A **referência** é o método original com o rio sugerido pelo mapa de probabilidade, como na Figura 11 do artigo-base; cada traçado tem seu mapa, construído pela mesma receita antes de qualquer resultado. O **controle** usa probabilidade uniforme e nenhum rio. As variantes da proposta são o leito prescrito com atraso de D0 a D4 e sem liberação, e as faixas da Seção 3.2, todas com o leito em D2. Toda comparação usa as sementes 239 a 243, que produzem o mesmo grafo em todas as condições; histograma, máscara e discretização não mudam. A Tabela \ref{tab:experimentos} lista os doze experimentos, com as variantes introduzidas em cada um.

## Dados, modelos ou cenas

Usamos a máscara e o histograma da Figura 11 do artigo-base, com cerca de 3.000 nós em uma caixa de 1.000 m, e o perfil "baixo", com o leito de 0 a 0,15 da foz à nascente. Um segundo perfil, "terreno", que acompanha as cotas do próprio controle, foi usado nos experimentos iniciais e não entra nos critérios. São sete traçados (Figura \ref{fig:tracados}): o braço esquerdo do rio da Figura 11 (original, 613 m), um segundo traçado que desloca o original lateralmente em até 40 m por uma função senoidal, congelado antes de gerado, e cinco rios sintéticos, de 365 a 699 m.

Os rios sintéticos foram gerados por uma regra fixa. As fozes ficam em pontos espaçados ao longo da costa do mar, e todos sobem até o nó mais distante da costa e da borda. O traçado é o caminho de menor custo no grafo de uma execução de controle, com ruído suave sorteado por semente fixa, para serpentear, e custo maior junto à costa. O perfil de cotas é o mesmo do original, e cada rio precisa ser admissível, isto é, projetável sem lacunas, nos grafos das cinco sementes. A regra foi corrigida duas vezes antes de congelar e uma terceira depois que uma rodada parou em um rio não projetável em uma das sementes; as seis execuções dessa rodada foram apagadas sem análise. Os rios e seus mapas de probabilidade foram congelados com hashes, e o gerador os reproduz idênticos.

```{=latex}
\begin{figure}[tb]
\centering
\def\figw{0.8\linewidth}%
\input{gerado-v2/fig-tracados}
\caption{Os sete traçados sobre o terreno do controle (semente 239). O: original; S: segundo traçado; 1--5: rios sintéticos. Os rótulos marcam a foz; os rios sintéticos terminam no mesmo ponto interior.}
\label{fig:tracados}
\end{figure}
```

São 395 execuções novas: cinco sementes por condição e traçado. As sementes variam a realização do cenário e não equivalem a bacias independentes.

## Métricas e protocolo

**Drenagem no grafo.** Cada nó fora da costa envia sua água ao vizinho de menor rank, $r(i) = \operatorname{arg\,min}_{j \in N(i)} \operatorname{rank}(j)$, e a acumulação é $A(i) = 1 + \sum_{j : r(j) = i} A(j)$ [@ocallaghan1984]. Sendo $L$ os nós de terra e $R$ os do leito, a bacia do rio é
```{=latex}
\begin{equation}
B = \frac{\left|\{\, i \in L : r^{k}(i) \in R \text{ para algum } k \ge 0 \,\}\right|}{|L|}.
\label{eq:bacia}
\end{equation}
```
Também medimos o caminho sobre o traçado (fração do percurso da água, do leito à costa, a até 20 m do leito), o leito na rede de canais (fração do leito com $A \ge 30$), as poças (nós interiores sem vizinho mais baixo), o erro de cota do leito e o **entalhe**: a fração dos nós do leito cuja cota fica pelo menos uma classe abaixo da média das duas margens, entre 20 e 60 m.

**Drenagem no terreno interpolado.** O grafo tem só doze alturas; o terreno visto é o campo interpolado, com cerca de 2 m por amostra. No campo, o mar é a saída. Preenchemos as depressões por inundação priorizada com $\varepsilon$ [@barnes2014]: a partir do mar, cada amostra de terra é elevada, se preciso, até ficar $\varepsilon$ acima da vizinha pela qual é alcançada, de modo que toda amostra tem descida estrita até o mar. A direção é a D8 de maior declive [@ocallaghan1984]; o rio no campo são as amostras a até 6 m da linha do leito. A bacia e o caminho sobre o traçado são definidos como no grafo; registramos também a fração de terra que o preenchimento elevou, em depressões fechadas ou em áreas planas, que o $\varepsilon$ eleva para criar a descida.

**Critérios e protocolo.** Cada experimento teve desenho, previsões numéricas e definição de "resultado bom" registrados em commit antes de rodar. Os critérios evoluíram, e as mudanças foram registradas antes de serem usadas:

1. **Original:** caminho, rede e bacia no grafo pelo menos iguais aos da referência, com zero poças, erro do leito não maior e entalhe não menor que os da referência.
2. **Revisado** (a partir do experimento 5): como o rio da referência não entalha, a última trava valia 0%; passou a exigir entalhe de pelo menos metade do de D2 no mesmo traçado.
3. **No terreno** (experimento 11): bacia e caminho no campo pelo menos iguais aos da referência no campo, mais as travas do critério revisado nos nós. Foi definido depois de ver a bacia no campo das condições principais; para elas é uma reorganização, e só os experimentos posteriores o testam de fato.

As tabelas trazem médias das cinco sementes, e as diferenças entre condições aparecem em pontos percentuais (p.p.), a diferença direta entre duas porcentagens. No texto, para a bacia, a medida principal, damos também a variação relativa: a bacia de D2 passar de \VBaciaRef{}% para \VBaciaDdois{}% é uma diferença de \VBaciaDdoisMenosRefPP{} p.p., ou \VBaciaDdoisRel{}% a menos. Não realizamos testes de superioridade estatística.

**Sequência.** Os experimentos foram encadeados (Tabela \ref{tab:experimentos}). Toda variante nova foi rodada primeiro no traçado original e, se promissora, nos demais. Os experimentos 10 e 11 não geraram terrenos novos: mediram no campo as execuções já existentes, regenerando antes, quando faltava, o campo das execuções antigas, com nós conferidos idênticos. A Tabela \ref{tab:previsoes} traz uma seleção das previsões registradas e de seus resultados, discutida na Seção 7.

```{=latex}
\begin{table*}[tb]
\caption{Sequência dos doze experimentos de drenagem. Execuções: terrenos novos gerados no experimento (5 sementes por condição e traçado). Desenho e previsões de cada linha foram registrados antes de rodar.}
\label{tab:experimentos}
\centering\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}rp{0.27\textwidth}p{0.25\textwidth}rp{0.33\textwidth}@{}}
\toprule
\# & Pergunta & O que mudou & Exec. & Resultado principal \\
\midrule
1 & Por que o entalhe satura em D2? & atrasos D0,25 a D4 & 50 & satura a medida, não o vale; D2 é o menor atraso com o entalhe máximo \\
2 & Semear uma faixa de margem aumenta a bacia? & faixas soltas A e B & 20 & não: 13 a 48 poças por execução; a bacia cai \\
3 & E com corredores ligando faixa e leito? & pentes A e B, corredores a cada 50 m & 20 & zero poças; pente B capta acima da referência sem entalhar \\
4 & A captação do pente B se repete? & segundo traçado & 20 & sim, no nível da referência \\
5 & Faixa dois níveis acima recupera o entalhe? & pente $+2$ & 10 & entalhe e bacia acima de D2; bacia abaixo da referência \\
6 & Vale em outros rios? & cinco rios sintéticos & 125 & pente $+2$ supera D2 nos cinco; nenhuma condição passa \\
7 & Duas faixas captam e entalham? & pente duplo & 10 & passa no critério revisado no original, com folga de 1,1 p.p. \\
8 & A aprovação se repete? & pente duplo em seis traçados & 30 & não: 0 de 6; só a bacia falha \\
9 & Fechar a foz e adensar corredores? & barragem, corredores a cada 25 m & 40 & recupera água, perde entalhe; 2 de 7 \\
10 & As conclusões valem no terreno? & drenagem no campo & --- & sim sem faixa baixa; não com faixa baixa \\
11 & Algo passa no critério no terreno? & reavaliação de todas as variantes & --- & só o duplo fechado, no segundo traçado \\
12 & Corredores largos sobrevivem? & corredores de 40 m a cada 100 m & 70 & não: o entalhe cai para 15--28\%; 0 de 7 \\
\bottomrule
\end{tabular}
\end{table*}
```

```{=latex}
\begin{table*}[tb]
\caption{Seleção de previsões registradas antes de rodar e seus resultados. Valores no perfil baixo; rios: os cinco rios sintéticos.}
\label{tab:previsoes}
\centering\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}rp{0.42\textwidth}p{0.36\textwidth}c@{}}
\toprule
Exp. & Previsão registrada & Resultado & Acertou? \\
\midrule
1 & D3 e D4 a até 1 p.p. do entalhe de D2 (85,9\%) & 85,9\% e 85,5\% & sim \\
1 & Teto pelas margens do controle a até 3 p.p. de 85,9\% & 82,5\% & não \\
2 & Faixa A: entalhe de 70 a 90\%, bacia de 32,7 a 52,8\% & 26,3\% e 21,8\%, com poças não previstas & não \\
3 & Zero poças com os corredores & zero em todas as execuções & sim \\
3 & Pente B pode passar no critério original, sem entalhar & passa, com entalhe de 3,6\% & sim \\
4 & Pente B com bacia acima da referência no segundo traçado & $+2{,}6$ p.p. & sim \\
5 & Pente $+2$: entalhe de 60 a 85\% & 99,6\% & não \\
6 & Pente $+2$ supera D2 em entalhe e bacia em pelo menos 4 de 5 rios & 5 de 5 & sim \\
6 & D2 entalha pelo menos 60\% em todos os rios & 2 de 5 & não \\
6 & Pente B com bacia acima da referência em pelo menos 3 de 5 rios & 2 de 5 & não \\
7 & Pente duplo na fronteira do critério revisado & passa, com folga de 1,1 p.p. & sim \\
8 & Pente duplo passa em no máximo 2 de 6 traçados & 0 de 6 & sim \\
9 & Duplo fechado: entalhe de 45 a 80\% & 34 a 53\% & não \\
10 & De 5 a 30\% da terra em depressões & de 0,4 a \VDepBandaMax{}\% elevada, com áreas planas & não \\
10 & Correlação da bacia entre grafo e campo de pelo menos 0,70 & \VCorrTodos{} (\VCorrSemFaixa{} sem faixa baixa) & não \\
10 & D2 abaixo da referência no campo em pelo menos 6 de 7 traçados & 7 de 7 & sim \\
11 & Nenhuma variante passa no terreno em mais de 2 de 7 traçados & no máximo 1 & sim \\
12 & Duplo largo passa no terreno em 1 a 4 de 7 traçados & 0 de 7 & não \\
\bottomrule
\end{tabular}
\end{table*}
```

# Resultados

## Ponto de partida: controle das cotas

Uma avaliação anterior do mesmo sistema, com 60 casos em dois traçados, mediu a fidelidade das cotas nos nós e no campo (Figura \ref{fig:erro}). No segundo traçado, D2 reduziu o erro nodal médio do leito de 0,04605 para 0,02405 em relação à referência, mas o erro no campo foi 0,03525 contra 0,03213: o ganho no grafo não se transfere à superfície. D1 e D2 têm o mesmo erro nodal e diferem no campo, porque o atraso muda a vizinhança, e não o alvo do leito. Um piloto de suavização das margens reduziu variações transversais, mas desconectou células da costa e foi recusado. Esse resultado antecipa a lição central deste artigo: propriedades garantidas no grafo precisam ser conferidas no terreno reconstruído. A partir daqui, o foco é a drenagem.

```{=latex}
\begin{figure*}[tb]
\centering
\includegraphics[width=0.8\textwidth]{figures/erro-nos-campo.pdf}
\caption{Erro do leito em duas representações, perfil baixo, no traçado original e no segundo traçado (avaliação anterior; no gráfico, ``Novo traçado'' é o segundo traçado). Barras de erro: desvio padrão entre cinco sementes. O ganho nodal não implica menor erro do campo.}
\label{fig:erro}
\end{figure*}
```

## A curva do atraso e sua saturação

A Tabela \ref{tab:atraso} mostra o atraso de D0 a "sem liberação". O entalhe sobe de \VEntalheDzero{}% para \VEntalheDdois{}% em D2 e estaciona; a bacia cai sempre, de \VBaciaDzero{}% a \VBaciaNunca{}%. Previmos a saturação, mas não seu motivo: o vale continua a se aprofundar depois de D2 (a distância entre a margem mais baixa e o leito passa de 1,6 para 2,2 classes), e quem satura é a medida, que conta um nó como entalhado a partir de uma classe. Os 14% restantes são sempre os mesmos 34 nós, perto da foz, onde margens e leito estão nas duas classes mais baixas (Tabela \ref{tab:saturacao}). D2 é, assim, o menor atraso com o entalhe máximo; D3 e D4 só perdem bacia. No campo, a curva fica a até 2 p.p. da do grafo.

A previsão de que o teto do entalhe seria dado pelas margens do terreno sem rio falhou: combinando o leito da condição "sem liberação" com as margens do controle, o teto calculado foi 82,5%, e não 85,9%. O rio atrasado deixa as margens mais altas que as naturais, porque o lado em que o crescimento contorna o leito recebe ranks mais tarde. A coluna "Marg." da Tabela \ref{tab:saturacao} mostra esse processo: mesmo em D4, só 61,8% das margens já têm a altura que teriam sem liberação.

```{=latex}
\begin{table}[tb]
\caption{Mecanismo da saturação, traçado original, perfil baixo, sementes 239--243. Ent.: entalhe. Prof.: média, sobre o leito, da margem mais baixa menos o leito, em classes; o entalhe conta os nós com profundidade de pelo menos uma classe. Marg.: margens já com a altura da condição sem liberação. Sem ent. f/m/n: nós do leito sem entalhe no terço da foz, do meio e da nascente, somados nas sementes.}
\label{tab:saturacao}
\centering\footnotesize
\setlength{\tabcolsep}{3pt}
\input{gerado-v2/tab-saturacao}
\end{table}
```

```{=latex}
\begin{table}[tb]
\caption{Curva do atraso, traçado original, perfil baixo, média das sementes 239--243. Atraso em ranks: média de $\Delta$ (Equação~\ref{eq:atraso}) nas sementes. Entalhe nos nós; bacia do rio no grafo (Eq.~\ref{eq:bacia}) e no campo com depressões preenchidas.}
\label{tab:atraso}
\centering\footnotesize
\setlength{\tabcolsep}{3.5pt}
\input{gerado-v2/tab-atraso}
\end{table}
```

## Faixas soltas criam poças; corredores as eliminam

As faixas soltas (experimento 2) produziram um resultado não previsto: de 13 a 48 poças por execução, todas na faixa. Um nó da faixa ativado quando nenhum vizinho tem rank fica abaixo de todos eles. A água para nas poças antes de chegar ao rio, e a bacia caiu para \VBaciaFaixaA{}% (faixa A) e \VBaciaFaixaB{}% (faixa B), abaixo dos \VBaciaDdois{}% de D2. A garantia do método-base vale para um crescimento que sempre parte de nós já definidos; o leito a respeita porque é uma cadeia que começa na costa com alvos crescentes.

Com os corredores e a regra da Equação \ref{eq:alvo} (experimento 3), as poças foram a zero em todas as execuções, como previsto. O pente A ficou com entalhe de 30,9% e bacia de 47,0%, cerca de 4 p.p. acima da curva do atraso no mesmo entalhe. O pente B captou \VBaciaPenteB{}%, acima da referência, com entalhe de apenas \VEntalhePenteB{}%, e passou no critério original: a trava de entalhe valia 0%. Esse resultado, antecipado na previsão, motivou o critério revisado. Nos sete traçados, a bacia do pente B no grafo ficou de \VPenteBDifMin{} a \VPenteBDifMax{} p.p. em relação à referência: no nível dela, e não claramente acima.

## Margens impostas e o pente duplo

```{=latex}
\begin{figure*}[tb]
\centering
\begin{minipage}[b]{0.48\textwidth}\centering
\def\figw{0.9\linewidth}%
\input{gerado-v2/fig-troca}
\caption{Entalhe e captação no traçado original, perfil baixo, média de cinco sementes. Linha azul: curva do atraso, de D0 a "sem liberação", no grafo. Quadrados cheios: variantes com faixas no grafo; vazados: as mesmas no campo, com a seta indicando a mudança. Nenhuma condição ocupa o canto superior direito no campo.}
\label{fig:troca}
\end{minipage}\hfill
\begin{minipage}[b]{0.48\textwidth}\centering
\def\figw{0.9\linewidth}%
\input{gerado-v2/fig-diferencas}
\caption{Bacia do rio menos a da referência no mesmo traçado, em p.p., média de cinco sementes. Círculo cheio: no grafo; vazado: no campo; o traço liga os dois. A linha do zero é a referência. Só o pente duplo e o duplo fechado chegam a ela, e principalmente no grafo.}
\label{fig:diferencas}
\end{minipage}
\end{figure*}
```

Elevar a faixa interna para duas classes acima do leito (pente $+2$, experimento 5) levou o entalhe a \VEntalheMaisDois{}%, acima da faixa prevista de 60 a 85%, com bacia de \VBaciaMaisDois{}%: mais entalhe e mais captação que D2, com bacia \VMaisDoisSobreDdoisRel{}% maior. A faixa impõe margens altas inclusive junto à foz, onde o terreno natural não permitia. Nos cinco rios sintéticos (experimento 6), o entalhe de D2 variou de \VEntalheDdoisRiosMin{}% a \VEntalheDdoisRiosMax{}%, enquanto o do pente $+2$ ficou entre \VEntalheMaisDoisRiosMin{}% e \VEntalheMaisDoisRiosMax{}%; no grafo, o pente $+2$ superou D2 nas duas medidas em todos os rios, mas o ganho de bacia foi de apenas 1 a 4 p.p.

O pente duplo (experimento 7) junta a faixa interna, para o entalhe, e a externa, para a captação. No traçado original, teve entalhe de \VEntalheDuplo{}% e bacia de \VBaciaDuplo{}%, e foi a primeira variante a passar no critério revisado, com folga de 1,1 p.p. na bacia. Nos outros seis traçados (experimento 8), não passou em nenhum: a bacia ficou de 1,0 a 4,8 p.p. abaixo da referência, enquanto todas as outras exigências passaram. A aprovação foi um caso favorável, dentro da variação entre sementes: no original, o pente duplo ficou abaixo da referência em uma das cinco sementes, e os desvios padrão da bacia foram de 2,0 p.p. (pente) e 4,8 p.p. (referência).

Para entender a perda, seguimos a água no grafo do pente duplo. No traçado original, 11,6% do terreno passa pela faixa externa e chega à costa a menos de 150 m da foz, sem entrar no rio; longe da foz, essa perda é praticamente nula. No segundo traçado e no rio 2, o padrão se repete (8,8% e 7,0%); nos rios 1, 3 e 5, quase nada se perde pela faixa, e o que falta à bacia é água que nunca passa por ela. Esse diagnóstico, exploratório, motivou o duplo fechado (experimento 9). A barragem recuperou a água exatamente onde ela se perdia: a bacia subiu 6,3 p.p. no original, 4,2 no segundo traçado e 5,4 no rio 2, e variou menos de 1 p.p., para mais ou para menos, nos demais. Os corredores a cada 25 m, porém, cortaram a parede interna duas vezes mais, e o entalhe caiu para \VFechadoEntMin{}--\VFechadoEntMax{}%, bem abaixo dos 45 a 80% previstos. A variante passou no critério revisado em 2 dos 7 traçados, contra 3 exigidos para considerar que melhorou. A Tabela \ref{tab:variantes} resume as variantes no traçado original, e a Figura \ref{fig:grafo} mostra a drenagem no grafo.

No perfil terreno, em que o leito pedido fica só cerca de uma classe abaixo do relevo natural, as direções se repetem com efeitos menores (Tabela \ref{tab:terreno}). O entalhe de D2 cai para 36,7%, e a trava revisada, para \VTravaTerreno{}%. Nesse perfil, o duplo fechado passa no critério revisado no grafo, com entalhe de 42,5% e bacia de 57,0%; o pente duplo, com mais entalhe, fica abaixo da referência na bacia. Esse perfil não foi medido no campo, e a aprovação não entra na Tabela \ref{tab:tracados}.

```{=latex}
\begin{table}[tb]
\caption{Perfil terreno, traçado original, no grafo, média das sementes 239--243. Revisado: resultado do critério revisado no grafo.}
\label{tab:terreno}
\centering\footnotesize
\setlength{\tabcolsep}{4pt}
\input{gerado-v2/tab-terreno}
\end{table}
```

```{=latex}
\begin{table}[tb]
\caption{Variantes no traçado original, perfil baixo, média das sementes 239--243. Bacia do rio no grafo e no campo; poças: nós interiores sem vizinho mais baixo, por execução. Exp.: experimento em que a variante foi introduzida. Todas usam D2 no leito.}
\label{tab:variantes}
\centering\footnotesize
\setlength{\tabcolsep}{3pt}
\input{gerado-v2/tab-variantes}
\end{table}
```

```{=latex}
\begin{table}[tb]
\caption{Em quantos traçados cada condição passa no critério revisado no grafo e no critério no terreno (perfil baixo, sementes 239--243). Traçados: em quantos a condição foi rodada (o pente $+2$ não foi rodado no segundo traçado).}
\label{tab:tracados}
\centering\footnotesize
\setlength{\tabcolsep}{5pt}
\input{gerado-v2/tab-tracados}
\end{table}
```

```{=latex}
\begin{table*}[tb]
\caption{Entalhe nos nós (Ent., \%) e bacia do rio no grafo e no campo (\% do terreno) por traçado, perfil baixo, média das sementes 239--243. O pente $+2$ não foi rodado no segundo traçado.}
\label{tab:portracado}
\centering\footnotesize
\setlength{\tabcolsep}{3.2pt}
\input{gerado-v2/tab-por-tracado}
\end{table*}
```

```{=latex}
\begin{figure*}[t]
\centering
\def\figw{0.232\textwidth}%
\begin{tabular}{@{}c@{\hspace{0.01\textwidth}}c@{\hspace{0.01\textwidth}}c@{\hspace{0.01\textwidth}}c@{}}
\input{gerado-v2/fig-grafo-ref} & \input{gerado-v2/fig-grafo-ddois} & \input{gerado-v2/fig-grafo-maisdois} & \input{gerado-v2/fig-grafo-duplo} \\
\small Referência & \small D2 & \small Pente $+2$ & \small Pente duplo
\end{tabular}
\caption{Drenagem no grafo, traçado original, perfil baixo, semente 239. Linhas azuis: direção de descida entre nós, mais espessas conforme o logaritmo da acumulação (nós com acumulação de pelo menos 5). Tracejado vermelho: traçado. Fundo: campo reconstruído, com normalização própria. Em D2, afluentes do leste correm paralelos ao rio até a costa; no pente $+2$, descem para o leito; no pente duplo, entram no vale largo da faixa externa.}
\label{fig:grafo}
\end{figure*}
```

## No terreno interpolado

Medir no campo (experimento 10) separou dois grupos. Para controle, referência, D2 e pente $+2$, a bacia no campo acompanha a do grafo, com diferença média de \VDifCampoRef{} a \VDifCampoMaisDois{} p.p. e correlação de \VCorrSemFaixa{} em \VCorrSemFaixaN{} pares (traçado, condição); a fração de terra elevada pelo preenchimento fica entre \VDepMin{}% e \VDepMax{}%. Previmos de 5 a 30% de terra em depressões e correlação de pelo menos 0,70 em todos os pares; com as faixas baixas incluídas, a correlação cai para \VCorrTodos{} em \VCorrTodosN{} pares. No pente B, a bacia no campo difere da do grafo em \VDifCampoPenteB{} p.p., em média nos traçados; no original, cai de \VBaciaPenteB{}% para \VBaciaCampoPenteB{}%, \VPenteBCampoRel{}% a menos. No pente duplo, a diferença média é de \VDifCampoDuplo{} p.p.

A Figura \ref{fig:campo} repete, no campo, as condições da Figura \ref{fig:grafo}: referência, D2 e pente $+2$ mantêm o desenho da rede, enquanto no pente duplo a faixa externa do lado leste vira um canal paralelo que chega à costa junto à foz sem passar pelo rio. A Figura \ref{fig:penteb} mostra o caso extremo, o pente B. No grafo, corredores com um nó de largura ligam a faixa ao leito; na interpolação por isolinhas, estruturas tão estreitas quase desaparecem, e a faixa baixa de 40 m vira o vale de verdade, que leva a água ao mar ao lado do rio. O mesmo vale, em menor grau, para o próprio leito: um canal com um nó de largura só recolhe água no campo se o relevo ao redor descer para ele. A Figura \ref{fig:troca} resume o deslocamento: as variantes sem faixa baixa ficam no lugar, e as com faixa baixa descem.

As faixas também criam áreas planas, com uma única cota em dezenas de metros. Nelas, o preenchimento com $\varepsilon$ dirige a água pela ordem de inundação, o que aparece como linhas retas longas nos mapas; esse artefato conhecido do tratamento de áreas planas afeta justamente as variantes cuja captação mais mudou.

```{=latex}
\begin{figure}[tb]
\centering
\def\figw{0.47\linewidth}%
\begin{tabular}{@{}c@{\hspace{0.02\linewidth}}c@{}}
\input{gerado-v2/fig-grafo-penteb} & \input{gerado-v2/fig-campo-penteb} \\
\small Grafo & \small Campo
\end{tabular}
\caption{Pente B, semente 239, no grafo e no campo. No grafo, os corredores levam a água ao leito; no campo, a faixa baixa vira dois canais paralelos que chegam ao mar junto à foz.}
\label{fig:penteb}
\end{figure}
```

```{=latex}
\begin{figure*}[t]
\centering
\def\figw{0.232\textwidth}%
\begin{tabular}{@{}c@{\hspace{0.01\textwidth}}c@{\hspace{0.01\textwidth}}c@{\hspace{0.01\textwidth}}c@{}}
\input{gerado-v2/fig-campo-ref} & \input{gerado-v2/fig-campo-ddois} & \input{gerado-v2/fig-campo-maisdois} & \input{gerado-v2/fig-campo-duplo} \\
\small Referência & \small D2 & \small Pente $+2$ & \small Pente duplo
\end{tabular}
\caption{Escoamento no terreno interpolado para as execuções da Figura~\ref{fig:grafo}. Linhas azuis: direção D8 com depressões preenchidas, em amostras com acumulação de pelo menos 0,2\% da terra, mais espessas conforme o logaritmo da acumulação. Tracejado vermelho: linha dos nós do leito.}
\label{fig:campo}
\end{figure*}
```

## Critério no terreno e corredores largos

Com o critério no terreno (experimento 11), a única aprovação foi o duplo fechado no segundo traçado: bacia no campo de \VFechadoCampoSeg{}% contra \VRefCampoSeg{}% da referência e entalhe de \VFechadoEntSeg{}%, acima da trava de \VTravaSeg{}%. No original, ele capta mais que a referência no campo, mas seu entalhe fica abaixo da trava de \VTravaOrig{}%. As variantes que entalham captam de 12 a 30 p.p. menos que a referência; as que captam bem quase não entalham.

O experimento 12 testou se corredores largos, de 40 m a cada 100 m, sobreviveriam à interpolação. Não sobreviveram como previsto: o pente B largo ainda perde cerca de 34 p.p. no campo, e no duplo largo os corredores removem cerca de 40% da parede interna, derrubando o entalhe para \VLargoEntMin{}--\VLargoEntMax{}%; ele não passa em nenhum traçado. A Tabela \ref{tab:tracados} reúne as aprovações nos sete traçados, a Tabela \ref{tab:portracado} mostra os valores por traçado e a Figura \ref{fig:diferencas} mostra, para cada traçado, a distância até a referência no grafo e no campo.
Três padrões aparecem na Tabela \ref{tab:portracado}. Primeiro, o entalhe de D2 depende do traçado, de \VEntalheDdoisRiosMin{}% a 85,9%: é menor nos rios longos (1 e 5), onde o mesmo perfil, espalhado por mais distância, deixa o leito pedido pouco abaixo das margens naturais. O pente $+2$ fica entre \VEntalheMaisDoisRiosMin{}% e 99,6% em todos, porque impõe as margens. Segundo, a captação no campo de D2 e do pente $+2$ fica de \VGapCampoMin{} a \VGapCampoMax{} p.p. abaixo da referência em todos os traçados. Terceiro, o pente duplo perde no campo de \VPerdaDuploMin{} a \VPerdaDuploMax{} p.p. em relação ao grafo; o duplo fechado perde de \VPerdaFechadoMin{} a \VPerdaFechadoMax{} p.p. em seis traçados e \VPerdaFechadoPior{} p.p. no \VPerdaFechadoPiorNome{}.

# Discussão

Os doze experimentos apontam um mesmo mecanismo. O leito só fica entalhado se o relevo ao redor nascer depois dele e acima dele; a água só chega ao leito se o relevo ao redor estiver ligado a ele por caminhos descendentes. O atraso compra o primeiro pagando com o segundo. As faixas tentam separar os dois papéis, mas cada estrutura que leva água ao rio, o corredor, é também um corte na parede que faz o entalhe: a troca reaparece dentro do próprio pente, no duplo fechado e nos corredores largos.

A regra sem poças é a contribuição de método mais robusta. Ela mostra que a garantia do método-base não é uma propriedade do crescimento em si, mas de toda semente estar ligada a algo mais baixo quando é ativada. Qualquer extensão que semeie nós no crescimento precisa preservar essa ligação. O pente $+2$ mostra que margens impostas tornam o entalhe independente do terreno natural e do traçado, o que não acontece com D2.

Para quem usa o sistema, os resultados se traduzem em escolhas com custo conhecido (Tabela \ref{tab:autoria}). Nenhuma linha entrega as duas propriedades; a escolha depende de qual delas a cena exige. Um rio que precisa ser visto como canal, por exemplo em um cânion, favorece o pente $+2$; um rio que precisa coletar a água de uma bacia, para que afluentes desenhados depois façam sentido, favorece a referência ou D0.

```{=latex}
\begin{table}[tb]
\caption{Escolhas de autoria e seus custos (perfil baixo, medidas no terreno). Bacia em relação à referência, em p.p. *Só no traçado original. \textdagger{}Em seis traçados; $-17$ no rio 3.}
\label{tab:autoria}
\centering\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}lll@{}}
\toprule
Configuração & O que entrega & Custo \\
\midrule
Referência & bacia de 51 a 68\% & sem entalhe; cota livre \\
D0 & cotas prescritas & sem vale; bacia $-6$* \\
D2 & entalhe de 28 a 86\% & bacia de $-19$ a $-28$ \\
Pente $+2$ & entalhe de 89 a 100\% & bacia próxima da de D2 \\
Duplo fechado & bacia de $-5$ a $+3$\textdagger{} & entalhe de 34 a 53\% \\
\bottomrule
\end{tabular}
\end{table}
```

A lição de medida é igualmente importante. No grafo, o pente duplo e o pente B pareciam resolver ou aliviar o problema; no campo, parte dessa captação desapareceu. Para variantes sem faixa baixa, o grafo é um substituto fiel do terreno; para estruturas mais estreitas que a resolução que sobrevive à interpolação, não é. Uma variante só deve ser aceita depois de medida no terreno que se vê.

O protocolo de previsões registradas ajudou a separar resultados de interpretações (Tabela \ref{tab:previsoes}). As previsões sobre direções e ordenações (quem supera quem, quem passa) acertaram na maioria; as que falharam foram, quase sempre, sobre mecanismos ainda não observados: as poças das faixas soltas, o teto do entalhe, o tamanho da área elevada pelo preenchimento, a correlação entre grafo e campo e o custo dos corredores para a parede interna. Cada falha virou a pergunta do experimento seguinte.

Os critérios mudaram duas vezes, sempre antes de serem aplicados a variantes novas, e o critério no terreno foi definido depois de ver parte dos dados do campo; isso está declarado e restringe a força das conclusões do experimento 11.

A avaliação tem limites. Usamos uma máscara, um histograma, um perfil oficial e cinco sementes; os rios sintéticos terminam no mesmo ponto interior e usam o mesmo perfil. Larguras de faixa, espaçamento dos corredores e limiares foram fixados sem estudo de sensibilidade. A bacia de uma variante varia de 2 a 8 p.p. entre sementes. No campo, as faixas criam áreas planas, e o preenchimento com $\varepsilon$ dirige a água em linha reta sobre elas; outro tratamento [@garbrecht1997] poderia mudar esses números. O entalhe continua medido nos nós; a medida no campo de "leito na rede de canais" não funcionou como adaptada e saiu do critério.

# Conclusão

Investigamos se um leito prescrito no AppIso pode ficar entalhado e, ao mesmo tempo, recolher a água do relevo ao redor tão bem quanto o rio do método original. O atraso da propagação troca captação por entalhe, e D2 é o ponto em que o entalhe medido satura. Faixas semeadas ligadas ao leito por corredores com alvos crescentes preservam a ausência de poças e deslocam a troca: no grafo, o pente $+2$ supera D2 nas duas medidas em todos os traçados testados, e o pente duplo chega à referência no grafo em um traçado. No terreno interpolado, porém, a captação das faixas baixas era um efeito do grafo, e nenhuma variante satisfaz de forma robusta o critério no terreno.

A resposta à pergunta, nas condições avaliadas, é negativa: nesta família de métodos, em que as faixas são semeadas durante o crescimento, entalhe e captação permanecem em compromisso, no grafo e no terreno. A contribuição é o mapa desse compromisso, a regra que preserva a garantia do método-base e um conjunto de execuções reproduzíveis nó a nó. Como trabalhos futuros, destacamos medir o entalhe no campo, testar estruturas semeadas largas o bastante para sobreviver à interpolação sem cortar as paredes e avaliar a sensibilidade aos parâmetros das faixas e a outras máscaras.
