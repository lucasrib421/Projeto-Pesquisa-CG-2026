---
title: "Controle explícito de leitos fluviais na síntese de terrenos por iso-contornos: avaliação no grafo e na superfície reconstruída"
author:
  - Lucas Santos
  - João Victor
  - Luis Fhilipe
institution: "Instituto Federal do Norte de Minas Gerais -- IFNMG, Campus Montes Claros"
abstract: |
  A síntese de terrenos por iso-contornos oferece controle artístico por curvas, histograma de elevações e mapas de probabilidade, mas não impõe diretamente o perfil longitudinal de um rio. Investigamos uma extensão do AppIso que projeta um percurso com cotas prescritas no grafo e atrasa a propagação do crescimento a partir do leito. Avaliamos separadamente as alturas nodais e o campo reconstruído, usando erro de cota, entalhe bilateral, variação transversal, conexão à saída e drenagem no grafo. Foram executados 60 casos comparativos em cinco sementes, dois perfis exploratórios e um segundo traçado congelado antes da confirmação. Nesse segundo traçado, o erro nodal médio caiu de 0,04605 na referência para 0,02405 no canal D2; entretanto, o erro no campo foi 0,03213 e 0,03525, respectivamente. Aumentar o atraso de D1 para D2 ampliou o entalhe, acompanhado de maior variação transversal, e nenhum percurso reconstruído satisfez a verificação estrita de não ascensão. Seguindo o escoamento no grafo, D2 conduz a água ao longo do traçado, mas a parte do terreno que drena para o rio cai de \BaciaBaseline{}% na referência para \BaciaDdois{}%; nenhuma condição satisfez o critério de drenagem fixado antes da execução, e o atraso troca captação por entalhe. Um piloto de suavização reduziu variações locais, mas desconectou células da costa e foi recusado. Os resultados mostram benefícios de controle nodal e limites da transferência dessas propriedades à superfície final, sem demonstrar superioridade geral ou validade hidráulica.
keywords: "Computação Gráfica; síntese de terrenos; iso-contornos; autoria de rios; drenagem."
abstract-en: |
  Iso-contour terrain synthesis offers artistic control through curves, an elevation histogram and probability maps, but it does not directly impose the longitudinal profile of a river. We study an extension of AppIso that projects a polyline with prescribed elevations onto the growth graph and delays the propagation of growth from the riverbed. We evaluate node heights and the reconstructed height field separately, using bed elevation error, two-sided incision, cross-sectional variation, connection to the outlet and graph-based drainage. Sixty new comparative cases were run over five seeds, two exploratory profiles and a second trace frozen before confirmation. On the second trace, the mean nodal error fell from 0.04605 for the reference to 0.02405 for channel D2, whereas the field error was 0.03213 and 0.03525, respectively. Increasing the delay from D1 to D2 increased incision together with cross-sectional variation, and no reconstructed path passed a strict non-ascent check. Following the flow on the graph, D2 conveys water along the trace, but the share of the terrain draining into the river drops from \BaciaBaselineEn{}% for the reference to \BaciaDdoisEn{}%; no condition met the drainage criterion fixed before the runs, and the delay trades catchment for incision. A bank-smoothing pilot reduced local variation but disconnected cells from the coast and was rejected. The results show gains in nodal control and the limits of transferring them to the final surface, without demonstrating general superiority or hydraulic validity.
keywords-en: "Computer Graphics; terrain synthesis; iso-contours; river authoring; drainage."
---

# Introdução

Na modelagem de ambientes virtuais, controlar onde um vale aparece e como seu leito se distribui em altura é uma tarefa de autoria geométrica. O objetivo não precisa ser reconstruir fielmente uma região geográfica existente: pode ser sintetizar um terreno compatível com a intenção de um artista. Entretanto, um canal visualmente reconhecível, uma linha com cotas prescritas e um percurso pelo qual a água poderia descer são propriedades distintas. A avaliação deve esclarecer qual delas o sistema efetivamente entrega.

Huftier et al. [-@huftier2026] propõem a geração e edição de terrenos baseadas em iso-contornos. Seu método combina crescimento estocástico sobre um grafo, distribuição desejada de elevações e controles espaciais. Um mapa de probabilidade pode favorecer a formação de um vale, mas não especifica diretamente a altura de cada ponto de seu leito. Na seção 6.6, os autores identificam como direção futura a incorporação de rios desenhados com elevações explícitas. Essa observação motiva a extensão investigada neste trabalho.

A implementação da equipe acrescenta ao AppIso, a implementação de referência do método, um percurso em CSV com cotas-alvo e uma política de propagação atrasada. A questão investigada é: **como a prescrição do leito e o atraso de propagação afetam a fidelidade das cotas, a forma do canal e a drenagem, e quanto desse controle se conserva na superfície reconstruída?**

Este trabalho entrega a extensão implementada, sua avaliação em condições pareadas com o método original como referência, a instrumentação que permite medir o mesmo campo numérico usado na imagem, uma validação por drenagem no grafo com critério de bom resultado fixado antes da execução e a análise de uma intervenção local nas margens. Tanto o critério de drenagem quanto a intervenção deixaram de ser satisfeitos; esses resultados delimitam a dificuldade do problema. O escopo é um curso prescrito em um domínio de síntese. Não desenvolvemos uma rede de afluentes nem um simulador de escoamento: a drenagem medida segue apenas a direção de descida entre nós do grafo.

# Trabalho de Referência e Trabalhos Relacionados

No método-base, um crescimento do tipo Open Eden Growth ordena os nós de uma discretização do domínio. A ordem de chegada, denominada rank, é convertida em elevações segundo um histograma. O terreno é representado por curvas de nível extraídas dessa estrutura. A representação contínua pode ser obtida por interpolação entre iso-contornos. Grafo, curvas e campo de alturas participam, portanto, de uma mesma cadeia de geração, mas não armazenam a mesma informação.

O controle por probabilidade modifica a distribuição espacial do crescimento. Ele permite favorecer determinadas configurações, incluindo vales, sem estabelecer uma função explícita de altura ao longo de uma linha. Os autores também oferecem controle por regiões e curvas desenhadas. A extensão da equipe atua em outro ponto: fornece posições e cotas para o leito antes do crescimento, permitindo investigar a prescrição de um perfil longitudinal.

O crescimento usado pelo método-base descende do modelo de Eden [-@eden1961], originalmente proposto para colônias em reticulado, e de variantes fora de reticulado [@wang1995]. O problema investigado integra a modelagem digital de terrenos, revisada por Galin et al. [-@galin2019]. Uma linha de trabalhos parte da hidrologia: Génevaux et al. [-@genevaux2013] constroem o relevo a partir de uma rede de rios, enquanto simulações de soerguimento tectônico e erosão fluvial geram terrenos de grande escala cuja drenagem resulta do próprio processo [@cordonnier2016], com versões interativas para autoria [@schott2023] e para amplificação em múltiplas escalas [@schott2024]. Outros trabalhos tratam o rio como objeto de autoria, seja na construção procedural de ambientes fluviais [@peytavie2019], seja na simulação de meandros [@paris2023]. Na autoria por restrições, destacam-se a geração por equação de difusão [@hnaidi2010], a autoria por gradientes [@guerin2022], a análise e síntese baseadas em orometria [@argudo2019] e a modelagem vetorial de terrenos [@perche2025].

Nesses métodos, a coerência hidrológica costuma ser um ponto de partida ou um produto da simulação. No método por iso-contornos, ela decorre da ordem de crescimento, e a pergunta passa a ser o que acontece com essa coerência quando o leito é imposto. Não implementamos os métodos acima como baselines e não realizamos uma comparação experimental entre eles. A referência quantitativa deste estudo é o fluxo do AppIso com o guia de probabilidade.

Uma distinção necessária é o alcance das garantias. Uma relação entre ranks no grafo não constitui, isoladamente, um certificado de que a interpolação produzirá uma trajetória contínua sempre descendente. A cadeia de reconstrução precisa ser verificada. Também não basta uma imagem escura ou um vale aparente para estabelecer a existência de escoamento. Esse cuidado orientou a separação das métricas do estudo e o uso de ferramentas de hidrologia digital para seguir a água [@ocallaghan1984; @garbrecht1997].

# Proposta

## Entradas e projeção no grafo

A entrada do canal é uma polilinha com colunas `x,y,elevation`, ordenada da foz para a nascente. As cotas-alvo são normalizadas no intervalo de zero a um. O domínio usado nos experimentos tem caixa XY de -500 a 500 nos dois eixos; suas unidades horizontais correspondem a metros na configuração da Figura 11 do artigo-base. Não usamos um modelo digital de elevação geográfico como entrada fixa: o sistema sintetiza o relevo sob as restrições fornecidas.

A extensão amostra o traçado em função do raio da discretização e associa as amostras a nós próximos do grafo. As cotas indicadas determinam ranks-alvo para as sementes do leito. A conversão por histograma é discreta; consequentemente, uma cota de entrada não implica um valor real arbitrário no nó resultante. Essa quantização já limita a precisão possível antes de qualquer reconstrução.

## Atraso da propagação

Reservar as sementes do rio e permitir sua influência imediata não produz necessariamente o canal desejado. Por outro lado, impedir permanentemente sua propagação pode separar a evolução das margens. Introduzimos um atraso finito, medido em classes de elevação, para controlar quando o leito passa a influenciar o crescimento de sua vizinhança. D0 propaga assim que o nó recebe sua cota; D1 e D2 aguardam uma e duas classes; na condição sem liberação, o leito nunca propaga.

Formalmente, sejam $n$ o número de nós, $K$ o número de classes do histograma e $H$ a conversão de rank em cota. Um nó do leito $i$ com rank-alvo $t_i$ fica reservado até que o crescimento atribua $t_i$ ranks; nesse momento recebe o rank $t_i$ e a cota $h_i = H(t_i)$. Com atraso $D$, ele só entra na frente de crescimento depois de mais
```{=latex}
\begin{equation}
\Delta = \operatorname{round}\!\left(D\,\frac{n}{K}\right)
\label{eq:atraso}
\end{equation}
```
ranks atribuídos. Até lá, sua vizinhança cresce apenas a partir da costa e dos nós já liberados. Com $n = 2986$ e $K = 12$, D2 corresponde a $\Delta = 498$. Se a frente esvaziar enquanto houver nós reservados ou atrasados, o próximo é liberado à força; esses eventos são contados em cada execução e não ocorreram nos casos avaliados.

Esse parâmetro modifica a relação entre a formação do leito e das regiões próximas, sem procurar um caminho alternativo em um terreno pronto. A estratégia continua sendo uma síntese condicionada: as restrições do rio participam da geração do relevo (Figura \ref{fig:pipeline}). Não se trata de executar busca de caminho para descobrir um curso natural existente, nem de desenhar apenas uma linha sobre uma imagem final.

![Cadeia de geração e medição. O canal participa do crescimento; o protótipo opcional das margens foi aplicado entre cotagem e extração de isolinhas.](figures/pipeline.pdf){#fig:pipeline width=98%}

## Instrumentação do campo reconstruído

Depois de converter ranks em cotas, o programa extrai as isolinhas e reconstrói o campo de alturas. Acrescentamos a exportação numérica do mesmo objeto `HeightField` utilizado para produzir a imagem. Os metadados registram dimensões, caixa, ordem de índices, escala e orientação. Uma rampa analítica variando nos dois eixos validou o vínculo entre coordenadas, valores e pixels. Isso evita estimar cotas somente pelo brilho de imagens normalizadas separadamente.

Preservamos separadamente a cota no grafo e a cota do campo amostrado na mesma posição XY. O campo usa grade de 512 por 512 amostras; seus valores são trazidos à escala normalizada para comparação. A escala vertical do editor não foi calibrada a um terreno real. Assim, a variação transversal é expressa em cota normalizada por metro horizontal, sem interpretá-la como ângulo físico ou limiar universal de naturalidade.

Também fortalecemos o controle da execução. A entrada é verificada quanto a cabeçalho, valores finitos, faixa de coordenadas e monotonicidade das cotas; a projeção deve produzir nós distintos, sem lacunas e a no máximo três raios do traçado. Crescimento incompleto não segue para conversão como se fosse válido, e exportações novas precisam ser verificadas. Essas verificações não alteram o percurso para produzir aprovação.

# Implementação

A extensão foi escrita em C++ sobre o AppIso, com Qt 6. O código dos autores está preservado na etiqueta `original` do repositório. Sobre ele, a equipe aplicou correções de compatibilidade com Linux e acrescentou um modo de execução em lote com as opções `--experiment`, `--river`, `--seed` e `--spread-delay`, uma subclasse do gerador de iso-contornos que recebe as sementes do rio sem alterar a classe original e a exportação do campo. Sem essas opções, o programa se comporta como o original; no modo referência, as isolinhas geradas são idênticas às da Figura 11 reproduzida. A Listagem \ref{lst:laco} resume o laço de crescimento da subclasse, e a Listagem \ref{lst:execucao} gera um caso.

```{=latex}
\begin{lstlisting}[caption={Laço de crescimento com o leito reservado e atrasado (simplificado).},label={lst:laco},numbers=none,literate={ó}{{\'o}}1 {ã}{{\~a}}1 {ç}{{\c{c}}}1 {à}{{\`a}}1 {á}{{\'a}}1 {é}{{\'e}}1 {í}{{\'i}}1 {õ}{{\~o}}1 {ê}{{\^e}}1]
reservar os nós do leito; atribuir rank às bordas
enquanto houver nós sem rank:
    liberar na frente os nós do leito cujo prazo
        t_i + Delta chegou                  (Eq. 1)
    ativar os nós do leito cujo rank-alvo t_i chegou
        (com D = 0, entram direto na frente)
    se não restar nó sem rank: terminar
    se a frente não puder crescer:
        liberar o próximo atrasado ou
        forçar o próximo reservado (contado)
    senão: crescer um nó (Open Eden Growth)
\end{lstlisting}
```

```{=latex}
\begin{lstlisting}[language=bash,caption={Geração de um caso: canal com atraso D2, perfil baixo, semente 239.},label={lst:execucao}]
bash scripts/run.sh --experiment channel \
  --spread-delay 2 --seed 239 \
  --river ../../../experiments/river-fig11-perfil-baixo.csv \
  --out ../../../results/teste/
\end{lstlisting}
```

Cada execução grava os nós (posição, rank, cota, alvo), as arestas, as isolinhas, a imagem e o campo numérico do terreno. As métricas, a drenagem, as tabelas e as figuras deste artigo são calculadas por scripts em Python a partir desses arquivos, e os números do texto são inseridos automaticamente a partir dos resultados. A semente de dispersão do Qt é fixada (`QT_HASH_SEED=0`), de modo que a mesma semente produz o mesmo grafo e os mesmos ranks.

A bancada de 135 execuções, sobre a qual medimos a drenagem, foi gerada em um AMD Ryzen 7 5700X (8 núcleos, 3,40 GHz) com Windows 11 e WSL2/Ubuntu 26.04, Qt 6.10.2, GCC 15.2 e CMake 4.2.3. Os 60 casos do estudo no campo foram gerados em um computador Mac arm64, em contêiner Ubuntu 26.04 com as mesmas versões de Qt e CMake; a versão instrumentada reproduz as execuções da bancada com nós, ranks e cotas idênticos nos casos conferidos. As figuras do estudo no campo usam Matplotlib [@hunter2007]. O código, as entradas, as sementes, os resultados e as instruções de reprodução estão em <https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026>; ferramentas de IA auxiliaram leitura, implementação, revisão e redação, e seu uso está descrito no README do repositório.

# Metodologia Experimental

## Questão experimental

Verificamos se prescrever o leito e atrasar sua propagação melhora o controle das cotas e a forma do canal em relação ao rio sugerido pelo mapa P, se essas propriedades se conservam no campo reconstruído e se o leito prescrito drena o relevo ao redor pelo menos tão bem quanto o rio do método original.

## Baseline e variantes

A referência é o método original com o rio sugerido pelo mapa de probabilidade P, como na Figura 11 do artigo-base. O CSV também fornece a linha e o alvo de medição na referência, mas não atua como semente do rio nessa condição. O controle usa probabilidade uniforme e nenhum rio. As variantes da proposta são o canal explícito com D1 e D2; na análise de drenagem, incluímos também D0, D0,5 e a condição sem liberação. O histograma, a máscara e os parâmetros de discretização são mantidos; cada comparação usa a mesma semente, que produz o mesmo grafo em todas as condições. Conferimos geometria e arestas antes de interpretar diferenças como efeito do tratamento.

## Dados, modelos ou cenas

Usamos a máscara e o histograma da Figura 11 do artigo-base, com cerca de 3.000 nós, e o braço esquerdo de seu rio como traçado. Dois perfis de cota servem de entrada: baixo, com o leito de 0 a 0,15, e terreno, que acompanha as cotas do próprio controle. A fase exploratória contém os dois perfis, quatro condições e cinco sementes, totalizando 40 casos. Uma segunda fase usa o perfil baixo em outro traçado, mantendo as quatro condições e as mesmas cinco sementes: mais 20 casos. As sementes são 239 a 243. Elas variam a realização do mesmo cenário e não equivalem a cinco bacias independentes.

O segundo traçado foi congelado antes de sua geração. Ele desloca lateralmente a linha original por uma função senoidal de amplitude 40 m, preservando extremos e cotas. O sinal foi escolhido apenas pela máscara. Um mapa P acompanha esse traçado, com largura nominal efetiva de 50 m. Os hashes dos dois arquivos ficaram registrados antes dos resultados. A largura do guia probabilístico e a do leito nodal continuam sendo controles distintos; a comparação não os torna mecanismos geometricamente equivalentes.

## Métricas e protocolo

**Fidelidade e forma.** Para cada execução, o erro absoluto médio do leito é calculado nos nós mapeados e, separadamente, no campo amostrado nesses mesmos XY, em relação às cotas-alvo. Para avaliar a forma, construímos cortes perpendiculares à tangente local do percurso, com passo de 2 m e alcance de 60 m para cada lado. Uma seção é excluída quando alguma amostra sai da máscara ou quando sua associação ao trecho do rio se torna ambígua; o critério é compartilhado entre tratamentos. Definimos entalhe bilateral quando a média das alturas entre 20 e 60 m de cada margem fica pelo menos uma classe do histograma acima do centro. O percentil 95 (p95) da variação absoluta entre amostras consecutivas descreve as transições transversais. Uma alta taxa de entalhe não aprova margens suaves.

**Saída e trajetória.** O receptor da foz é o próprio nó de borda ou o vizinho de borda mais próximo, limitado a uma aresta de até três raios, com desempate pelo identificador do nó, sem consultar alturas. No grafo, verificamos continuidade e ausência de subida em direção à saída. No campo, amostramos o percurso com passo de no máximo meia célula e tolerância de $10^{-6}$ em cota normalizada. Patamares são registrados separadamente: conexão sem subida não estabelece força motriz para escoamento.

**Drenagem no grafo.** Erro de cota e entalhe não dizem se o leito recolhe a água do relevo ao redor. Para isso, seguimos o escoamento no grafo das execuções da bancada, no perfil baixo e nas sementes \Sementes{}. Cada nó fora da costa envia sua água ao vizinho de menor rank. Como a cota cresce com o rank, esse vizinho é também o mais baixo; entre vizinhos de mesma cota, situação frequente com doze classes, prevalece o alcançado antes pelo crescimento, papel semelhante ao da atribuição de direção em áreas planas de modelos digitais de elevação [@garbrecht1997]. A acumulação de um nó é o número de nós cuja água passa por ele, como na extração de redes de drenagem de modelos de elevação [@ocallaghan1984]. Pela construção do método-base, todo nó interior tem um vizinho de rank menor; assim, cada percurso termina na costa, sem ciclos. Essa garantia pertence ao grafo e não se transfere integralmente à superfície reconstruída.

Formalmente, com $N(i)$ os vizinhos do nó $i$ no grafo, o receptor e a acumulação são
```{=latex}
\begin{equation}
r(i) = \operatorname*{arg\,min}_{j \in N(i)} \operatorname{rank}(j),
\qquad
A(i) = 1 + \sum_{j\,:\,r(j) = i} A(j).
\label{eq:drenagem}
\end{equation}
```
Como os ranks são distintos, o receptor é único. Sendo $L$ o conjunto dos nós de terra e $R$ o dos nós do leito, a bacia do rio é
```{=latex}
\begin{equation}
B = \frac{\left|\{\, i \in L : r^{k}(i) \in R \text{ para algum } k \ge 0 \,\}\right|}{|L|},
\label{eq:bacia}
\end{equation}
```
em que $r^{k}$ é o receptor aplicado $k$ vezes.

Três medidas compõem o critério de drenagem. O caminho sobre o traçado é a fração do percurso da água, de cada nó do leito até a costa, que permanece a até 20 m de algum nó do leito. O leito na rede de canais é a fração dos nós do leito com $A(i) \ge 30$, cerca de 1% do grafo. A bacia do rio é $B$, na Equação \ref{eq:bacia}. Medidas de chegada à foz foram registradas, mas não entram no critério: toda a água do leito sai por um único percurso final, e o resultado de cada execução passa a depender da tolerância escolhida.

**Critério de bom resultado.** O critério foi fixado antes de calcular a drenagem das condições com canal. Uma condição o satisfaz se, em média nas cinco sementes, as três medidas forem pelo menos iguais às da referência, com três travas: nenhum nó interior sem vizinho de rank menor, erro nodal do leito não maior que o da referência e entalhe nodal não menor que o da referência. As diferenças são calculadas por semente e expressas em pontos percentuais (p.p.). As tabelas apresentam médias por execução agregadas nas cinco sementes; os gráficos incluem desvio padrão. Não realizamos teste de superioridade estatística.

# Resultados

## Controle das cotas e forma do canal

A Tabela \ref{tab:principal} reúne o perfil baixo no caso original e no novo traçado. Cada linha resume cinco sementes. Os atrasos D1 e D2 apresentaram o mesmo erro nodal em cada configuração, mas diferiram na geometria reconstruída. Assim, parte do efeito do atraso é a formação da vizinhança, e não uma melhora adicional do alvo de cota dos nós.

| Caso e condição | MAE nós | MAE campo | Entalhe (%) | p95 |
|:--|--:|--:|--:|--:|
| Original, referência | 0,04055 | 0,03938 | 0,00 | 0,002765 |
| Original, D1 | 0,02304 | 0,03144 | 14,37 | 0,005232 |
| Original, D2 | 0,02304 | 0,03423 | 76,60 | 0,009144 |
| Novo, referência | 0,04605 | 0,03213 | 0,00 | 0,001232 |
| Novo, D1 | 0,02405 | 0,03229 | 18,63 | 0,005305 |
| Novo, D2 | 0,02405 | 0,03525 | 80,44 | 0,009122 |

Tabela 1: Médias de cinco execuções por condição. Erros em cota normalizada; p95 em cota normalizada por metro XY. O entalhe é a porcentagem média das seções elegíveis, não a fração de toda a área da máscara.

O maior entalhe com D2 foi acompanhado por maior variação transversal nos dois traçados (Figura \ref{fig:compromisso}). No perfil terreno, a tendência também apareceu: D1 teve entalhe médio de 0% e p95 de 0,002849, enquanto D2 atingiu 8,61% e 0,005462. A resposta ao atraso, portanto, depende das cotas impostas; a taxa do perfil baixo não pode ser generalizada a qualquer perfil. O controle uniforme apresentou entalhe no campo de 0% nos grupos avaliados, o que ajuda a distinguir o comportamento do canal daquele obtido sem o guia específico.

![Compromisso entre entalhe e variação transversal no perfil baixo, para o caso original e o novo traçado. As barras representam médias de cinco sementes.](figures/compromisso.pdf){#fig:compromisso width=98%}

## Diferença entre nós e campo

No novo traçado, D2 reduziu o erro nodal médio de 0,04605 para 0,02405 em relação à referência. Entretanto, o erro médio no campo foi 0,03525 em D2 e 0,03213 na referência (Figura \ref{fig:erro}). Essa inversão é central: não podemos usar o ganho no grafo para afirmar vantagem na superfície final. No cenário original, D1 também apresentou menor erro no campo que D2, apesar do mesmo erro nodal.

O resultado é compatível com a existência de duas etapas de representação. As cotas discretas condicionam a extração de curvas e estas condicionam uma interpolação. Os experimentos revelam a perda de conservação das propriedades, mas não isolam causalmente cada componente da reconstrução. Em particular, não demonstram que trocar o interpolador, sozinho, resolveria o problema.

![Erro do leito em duas representações. Barras de erro indicam desvio padrão entre cinco sementes. O ganho nodal não implica menor erro do campo no novo traçado.](figures/erro-nos-campo.pdf){#fig:erro width=98%}

## Conexão ao receptor e não ascensão

Os canais D1 e D2 satisfizeram o contrato nodal de curso em quatro das cinco sementes de cada grupo. A semente 242 não apresentou receptor no alcance declarado. No cenário original, a referência satisfez esse contrato em quatro sementes; no novo traçado, em três. Os casos não aprovados permanecem nos relatórios, sem uma seleção posterior de receptor orientada pelas alturas.

Nenhum grupo apresentou percurso aprovado pelo teste estrito no campo (Figura \ref{fig:campos}). A falta de receptor em um caso e as subidas detectadas nos demais são diagnósticos distintos e não devem ser fundidos em uma taxa de falha hidráulica. O que não foi demonstrado é a conservação da trajetória prescrita como percurso não ascendente na superfície reconstruída. O resultado não prova que todo o terreno seja uma bacia fechada ou que inexista uma rota alternativa.

![Campos em escala comum e localização do percurso. A linha azul é um guia de autoria e medição, não água simulada. O terceiro painel mostra o piloto recusado.](figures/campos-e-guia.pdf){#fig:campos width=98%}

## Drenagem no grafo e critério de bom resultado

A Figura \ref{fig:drenagem} compara os percursos da água na semente 239. No controle, a rede de drenagem atravessa o traçado sem segui-lo. Na referência, o vale sugerido pelo mapa P recolhe a água das encostas e a conduz ao longo do traçado. Em D0, o leito também recolhe as encostas próximas, porque o relevo ao redor cresce a partir dele. Em D2, a água que chega ao leito desce pela própria linha prescrita, mas parte das encostas a leste drena para a costa sem passar por ela. A Tabela \ref{tab:drenagem} reúne os valores médios de todas as condições.

```{=latex}
\begin{table}[tb]
\caption{Forma e drenagem no grafo, perfil baixo, média das sementes \Sementes{}. Entalhe: entalhe bilateral nos nós. Caminho: percurso da água sobre o traçado; Rede: nós do leito na rede de canais; Bacia: $B$ (Equação~\ref{eq:bacia}).}
\label{tab:drenagem}
\centering\footnotesize
\setlength{\tabcolsep}{4pt}
\input{gerado/tab-resultados}
\end{table}
```

```{=latex}
\begin{figure*}[t]
\centering
\def\figw{0.232\textwidth}%
\begin{tabular}{@{}c@{\hspace{0.01\textwidth}}c@{\hspace{0.01\textwidth}}c@{\hspace{0.01\textwidth}}c@{}}
\input{gerado/fig-drenagem-control} & \input{gerado/fig-drenagem-baseline} & \input{gerado/fig-drenagem-reserve} & \input{gerado/fig-drenagem-ddois} \\
\small Controle & \small Referência & \small D0 & \small D2
\end{tabular}
\caption{Drenagem no grafo, perfil baixo, semente 239. Linhas azuis: direção de descida entre nós, mais espessas conforme o logaritmo da acumulação (apenas nós com acumulação de pelo menos 5). Tracejado vermelho: traçado prescrito. Fundo: campo reconstruído de cada execução, com normalização própria.}
\label{fig:drenagem}
\end{figure*}
```

Em média, D2 manteve o percurso da água sobre o traçado em \CaminhoDdois{}%, contra \CaminhoBaseline{}% na referência e \CaminhoControle{}% no controle, e colocou \RedeDdois{}% dos nós do leito na rede de canais, contra \RedeBaseline{}% na referência. Esses ganhos têm leitura limitada: os ranks do leito crescem da foz para a nascente, de modo que a água que cai no leito tende a seguir a própria linha por construção. A medida que depende do relevo gerado ao redor é a bacia. Nela, D2 ficou em \BaciaDdois{}% do terreno, contra \BaciaBaseline{}% na referência, uma diferença de \BaciaDdoisMenosBaselinePP{} p.p. (\BaciaDdoisMenosBaselineRel{}% em termos relativos). O valor coincide com o do controle sem rio, \BaciaControle{}%, e fica abaixo da referência em \BaciaDdoisSementesAbaixo{} das cinco sementes. Nenhuma condição satisfez o critério, sempre por causa da bacia (Tabela \ref{tab:criterio}).

```{=latex}
\begin{table}[tb]
\caption{Critério de drenagem no perfil baixo: diferença média para a referência, em p.p., no caminho sobre o traçado, no leito na rede de canais e na bacia do rio. Sementes: quantas das cinco têm bacia menor que a da referência. Passa?: se a condição satisfaz o critério. Todas as condições respeitam as travas.}
\label{tab:criterio}
\centering\footnotesize
\setlength{\tabcolsep}{3pt}
\input{gerado/tab-criterio}
\end{table}
```

A Figura \ref{fig:troca} mostra a origem dessa perda. Quanto maior o atraso, maior o entalhe e menor a bacia: D0 tem entalhe nodal de \EntalheReserve{}% e bacia de \BaciaReserve{}%; D1, \EntalheDum{}% e \BaciaDum{}%; D2, \EntalheDdois{}% e \BaciaDdois{}%; sem liberação, \EntalheCanal{}% e \BaciaCanal{}%. Quando o leito propaga cedo, o relevo próximo cresce a partir dele: as encostas se inclinam para o rio e a água chega a ele, mas as margens ficam na cota do leito. Quando a propagação é atrasada, o relevo próximo cresce a partir da costa, como no controle: o leito fica entalhado, mas as encostas continuam inclinadas para a costa, e a água passa ao lado do canal. A referência capta bem e não entalha. Nenhuma condição avaliada faz as duas coisas; o compromisso repete, na drenagem, o observado entre entalhe e variação transversal.

O mesmo padrão aparece no perfil terreno, em que o leito pedido fica apenas cerca de 0,1 abaixo do relevo natural (Tabela \ref{tab:perfis}). Nele, D2 tem entalhe de \EntalheDdoisTerreno{}% e bacia de \BaciaDdoisTerreno{}%, enquanto D0 capta \BaciaReserveTerreno{}% do terreno sem entalhar. Nenhuma condição satisfaz o critério em nenhum dos dois perfis.

```{=latex}
\begin{table}[tb]
\caption{Entalhe nos nós e bacia do rio (\%) nos dois perfis com a varredura completa do atraso, média das sementes \Sementes{}, e resultado do critério de drenagem.}
\label{tab:perfis}
\centering\footnotesize
\setlength{\tabcolsep}{3pt}
\input{gerado/tab-perfis}
\end{table}
```

```{=latex}
\begin{figure}[tb]
\centering
\def\figw{0.92\linewidth}%
\input{gerado/fig-troca}
\caption{Compromisso entre entalhe e captação no perfil baixo. Eixo horizontal: entalhe bilateral nos nós; eixo vertical: bacia do rio. Pontos: média de cinco sementes; barras: desvio padrão. Nenhuma condição alcança o canto superior direito, com entalhe e captação altos.}
\label{fig:troca}
\end{figure}
```

Essas medidas usam as cotas nodais. Como o percurso no campo não passou na verificação de não ascensão, não afirmamos que a mesma drenagem ocorra na superfície reconstruída.

## Ensaio de adaptação das margens

A observação das transições motivou um piloto delimitado. O operador foi aplicado entre a atribuição de cotas e a extração das isolinhas. Ele mistura o terreno original com a altura interpolada do leito em um corredor de suporte compacto, preservando nós do curso, costa e exterior do corredor. Não desloca a trajetória. Essa alteração pode modificar o histograma e invalidar argumentos de altura baseados apenas no rank original.

Fixamos antes do piloto as larguras de 30 e 60 m, o caso D2/baixo/semente 239 e os critérios de aceitação. Era necessário preservar leito e exterior, reduzir p95, não aumentar o máximo transversal, manter o entalhe acima do maior entre 80% do original e o original menos dez pontos percentuais, não aumentar a barreira longitudinal além da tolerância e não criar novas células inalcançáveis no campo. Para o último item, verificamos conexão não ascendente em grade de oito vizinhos até células terrestres adjacentes à máscara de mar; o teste não calcula vazão nem evolução erosiva, e serve para detectar perda de conectividade na representação exportada.

Com 30 m, p95 caiu de 0,008683 para 0,006320 e o máximo transversal de 0,014187 para 0,010348 (Figura \ref{fig:perfil}). O entalhe mudou de 61,90% para 52,38%, dentro da retenção exigida. Leito e exterior nodais permaneceram inalterados. A distância entre distribuições acumuladas das alturas nodais foi 0,022438, evidenciando que a intervenção não é neutra para a distribuição de elevações.

Entretanto, surgiram 1.622 células novamente sem conexão não ascendente à costa no teste de grade. O total de células sem conexão passou de 37.038 para 38.568; a diferença dos totais é menor porque algumas células anteriormente inalcançáveis se recuperaram. O teste foi conferido em campos sintéticos com pico, patamar e depressão fechada. A conectividade nodal havia passado, demonstrando novamente a necessidade de medir a representação final.

O candidato de 30 m foi recusado. O de 60 m foi considerado incompatível por sete nós associados a sobreposição ambígua de trechos, antes de exportar um campo aceito como completo. Não ampliamos a busca de larguras após os resultados. O operador permaneceu desligado na confirmação e não integra a solução recomendada para uso.

![Um corte identificado do piloto: perfil baixo, semente 239, estação 22. A curva W30 representa um candidato não aprovado. O corte ilustra o mecanismo; não substitui as medidas agregadas.](figures/perfil-transversal.pdf){#fig:perfil width=98%}

# Discussão

A extensão permite expressar uma intenção que o mapa P não fornece diretamente: associar um perfil longitudinal ao traçado. Os resultados sustentam benefícios nodais e tornam explícito um compromisso geométrico. Maior entalhe pode ser útil para autoria, mas não é uma melhoria simultânea em suavidade, fidelidade do campo e conectividade. A seleção de D deve estar ligada à propriedade desejada e acompanhada das perdas observadas.

O critério de drenagem, fixado antes da execução, não foi satisfeito, e o motivo é informativo. O atraso controla a cota e a forma do leito, mas a captação depende de o relevo próximo crescer a partir do leito, justamente o que o atraso adia. Uma extensão que combinasse entalhe e captação precisaria fazer as encostas crescerem em direção ao leito depois do entalhe, por exemplo semeando faixas das margens. Essa hipótese não foi testada.

A avaliação tem limites de generalização. Utilizamos uma máscara, dois perfis de exploração e um novo traçado na mesma máscara. Cinco sementes fornecem repetição das condições, sem uma amostra abrangente de terrenos. D1 e D2 foram selecionados em exploração anterior; o segundo traçado confirma tendências sem transformar essa escolha em ótimo global. Também não avaliamos convergência em múltiplas resoluções.

A comparabilidade entre mapa P e leito nodal é operacional: os tratamentos usam a mesma geometria, alvo e condições controladas, mas seus mecanismos e larguras de influência diferem. O mapa do novo traçado foi construído antes dos resultados e preservado. Ainda assim, outra parametrização do guia poderia alterar as médias. Por isso a conclusão se refere às condições documentadas e não a todos os mapas possíveis.

Os cortes excluem regiões incompletas ou ambíguas. As taxas são condicionadas às seções elegíveis e podem envolver conjuntos diferentes conforme a discretização. O p95 resume uma distribuição local; isoladamente, não elimina descontinuidades raras nem determina se uma margem parece natural em uma aplicação. A drenagem, por sua vez, foi medida no grafo; o teste de grade do piloto mostra que o campo exportado tem células sem descida até a costa mesmo antes da intervenção.

As medidas de drenagem também têm limites próprios. A área é contada em nós; como a amostragem de Poisson distribui os nós com densidade aproximadamente uniforme, cada nó representa área semelhante, mas não idêntica. O limiar de 30 nós para a rede de canais e a distância de 20 m para o caminho sobre o traçado foram fixados antes da execução, mas sua sensibilidade não foi avaliada. O desempate pela ordem de crescimento nas áreas planas é análogo, mas não idêntico, aos tratamentos da hidrologia digital e poderia deslocar a fronteira entre bacias. Por fim, o caminho sobre o traçado é quase garantido por construção no canal explícito, de modo que a bacia concentra a maior parte da informação do critério.

O estudo tampouco caracteriza eficiência computacional relativa ao artigo. Tempos dependem de etapas adicionais de instrumentação, compilação, contêiner e hardware. Não realizamos um protocolo de desempenho que autorize alegar aceleração. A contribuição avaliada é controle geométrico e sua verificabilidade, acompanhados dos limites constatados.

# Conclusão

Investigamos uma extensão de autoria de leito fluvial no AppIso, vinculada à direção futura de rios com cotas explícitas do artigo-base. A prescrição melhora o controle nodal nas condições avaliadas, enquanto o atraso regula um compromisso entre entalhe e transições nas margens. O segundo traçado reproduziu essa tendência e revelou que o ganho nodal não implica menor erro na superfície. No grafo, o leito prescrito conduz a água ao longo do traçado, mas recolhe menos água das encostas que a referência: nenhuma condição satisfez o critério de drenagem, e o atraso troca captação por entalhe.

A trajetória reconstruída não satisfez a verificação estrita de não ascensão, e a adaptação local de margens perdeu conectividade no piloto válido. Consequentemente, não afirmamos uma solução hidráulica completa, superioridade geral ou ganho de desempenho. A contribuição é uma extensão implementada e avaliada com evidências reproduzíveis que identificam tanto seu benefício quanto a fronteira de sua validade.

Como trabalhos futuros, destacamos três passos concretos: medir a drenagem diretamente no campo exportado, com tratamento de depressões e áreas planas; testar a semeadura das margens depois do entalhe, avaliada pelo mesmo critério de drenagem; e repetir a avaliação em outras máscaras, traçados e resoluções do grafo.
