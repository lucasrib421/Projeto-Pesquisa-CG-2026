# Geração de um canal com leito explícito

13 de novembro de 2026 · Diagnóstico sobre o commit `8de54eccc5d8196c2a92892e39415cd4860dccd1`

## Origem do método e contribuição proposta

**Método de referência externo.** O artigo e a implementação original são de Huftier et al. e da Arches Team. A revisão `090e35a` do código aberto, sob licença MIT, foi importada em `contours/` e está identificada pela tag `original` no repositório acadêmico. O grafo triangulado, o crescimento Eden, o mapa de probabilidade `P` e os ranks `R` vêm dessa base. Na Figura 11, o desenho no mapa `P` favorece o crescimento em um corredor e sugere o curso d’água. [Artigo de Huftier et al.](https://doi.org/10.1111/cgf.70389) · [Código original](https://github.com/Arches-Team/Contours/tree/090e35a929a0746c68264f89f16335d86da61e8a) · [Importação no repositório acadêmico](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/1c45f2bce1)

**Contribuição implementada pela equipe.** O repositório acadêmico acrescenta à base importada uma extensão que recebe um traçado com cotas explícitas e usa seus pontos como sementes do crescimento. O modo de canal com atraso `D` adia a propagação a partir do leito, permitindo que as margens fiquem mais altas antes de o crescimento se espalhar pelo entorno. Essa extensão muda como o rio entra no gerador e como ele influencia a geometria do terreno. Ela reaproveita a malha, o Eden e a reconstrução por isolinhas. [Página do projeto](https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/) · [Histórico da extensão](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/f3f63cb)

### Escopo pelo enunciado da disciplina

O enunciado do Prof. Wagner Ferreira de Barros (pp. 1–3) pede uma investigação delimitada em computação gráfica, implementação e comparação experimental reproduzível com uma referência. Aceita uma extensão ou a investigação de um trabalho futuro e diz expressamente que superar o artigo é opcional. Pede condições equivalentes, múltiplos casos quando possível, repetição com sementes registradas e evidência visual e quantitativa. A seção 6.6 de Huftier et al. sugere o traçado manual com cotas explícitas como trabalho futuro. Esse é o ponto de partida da contribuição já implementada. O enunciado geral deixa a métrica de qualidade e os critérios de escoamento a cargo da investigação. [Artigo-base, §6.6](https://doi.org/10.1111/cgf.70389)

**Questão para o artigo da equipe.** No mesmo domínio costeiro e com a mesma malha por semente, o leito com cotas prescritas e propagação atrasada se aproxima mais do perfil desejado e produz um canal mais definido do que o guia pintado em `P` da Figura 11?

### Comparação pareada já executada

O modo de referência usa o mapa `P` da Figura 11 para gerar o relevo. Nessa execução, o CSV serve apenas para indicar onde medir. A proposta usa o mesmo traçado e as cotas do CSV para influenciar a geração, com `P` uniforme. O traçado acompanha o braço esquerdo do guia pintado. Essa é uma comparação entre as duas formas de especificar o rio. A comparação entre `D=0` e `D=2` com `P` uniforme isola o efeito do atraso.

Para reproduzir a comparação nos CSVs publicados, na raiz do repositório:

```bash
python3 -B scripts/compare_outlet.py \
  results/experiment-river/perfil-baixo/baseline \
  results/experiment-delay/perfil-baixo/channel-d2
```

O script verifica, em cada par, IDs, posições, arestas, marcações de borda, sequência e cotas-alvo da linha de referência, semente, raio de amostragem e histograma. Depois mede saltos de adjacência, subidas no sentido nascente–foz e a posição do fim da linha, e recalcula as métricas de perfil e entalhe nos CSVs brutos. A geometria das isolinhas do modo `baseline` com semente 239 coincide com a Figura 11 reproduzida no repositório. [Baseline por semente](../results/experiment-river/perfil-baixo/summary.md) · [Varredura com D=2](../results/experiment-delay/perfil-baixo/summary.md)

| Medida, perfil baixo e sementes 239–243 | Figura 11 com `P` pintado | Leito explícito com `D=2` |
| --- | ---: | ---: |
| Erro médio em relação ao perfil-alvo, na escala normalizada | 0,0406 | 0,0230 |
| Pontos avaliáveis com leito pelo menos um nível abaixo da média de cada margem | 0% | 85,9% |
| Execuções com cotas sem subida na linha de referência da nascente à foz | 4/5 | 5/5 |
| Execuções em que o nó final da linha de referência é de borda | 2/5 | 2/5 |

Em 239 e 241, o nó final da linha de referência fica na borda nos dois métodos. Em 240, 242 e 243, ele fica no interior e tem vizinhos de borda na mesma cota, também nos dois métodos. O resultado de 2/5 mede o encaixe da coordenada do CSV na malha e dá o mesmo valor antes e depois da extensão. O teste de cotas, por sua vez, encontrou uma subida de 0,0901 na referência da semente 242 e nenhuma subida no mesmo trecho com `D=2`. A melhoria observada é de controle de cota e de entalhe na malha. O escoamento no terreno interpolado segue como questão experimental.

Repetindo o comando com `perfil-terreno` nos dois caminhos, o erro médio foi de 0,0985 para 0,0245 e o entalhe foi de 0% para 36,7%. É a mesma linha em XY com cotas derivadas das execuções de controle. A melhora no erro se repete e a definição das margens varia com o perfil pedido. A generalização para outra linha ainda requer um caso novo. [Preparação do perfil derivado do terreno](../scripts/make_profile.py)

Nas cinco sementes de cada perfil, `D=2` teve menor erro de cota e maior entalhe que a referência. A comparação interna ajuda a explicar o resultado. Para cada semente, o erro de cota é igual com `D=0` e `D=2`. No perfil baixo, o entalhe passa de 0,4% para 85,9% ao introduzir o atraso. No perfil derivado do terreno, passa de 0% para 36,7%. O atraso ajuda a definir as margens, e as cotas prescritas já controlam o perfil mesmo com propagação imediata. Na faixa de 0 a 60 m do perfil baixo, a referência rebaixa o terreno em 0,161 em relação ao controle, enquanto `D=2` rebaixa 0,071. O ganho observado é de fidelidade ao perfil e de entalhe, com uma forma de vale diferente. [Varredura do perfil baixo](../results/experiment-delay/perfil-baixo/summary.md) · [Varredura do perfil derivado do terreno](../results/experiment-delay/perfil-terreno/summary.md)

### Testes prioritários para a solução implementada

**Regra para o próximo experimento.** Para cada ganho alegado, use a mesma referência e a mesma medida nos métodos comparados. Fixe os parâmetros em um caso e verifique se o resultado se repete em outro caso. O próximo caso pode ser um novo traçado na máscara atual, com perfil-alvo definido antes de gerar. Fixe `D=2`, compare `P` pintado, `D=0` e `D=2` nas mesmas sementes e publique os resultados por par.

1. **Medir a superfície final com a mesma régua.** Reproduzir a geração em Ubuntu/WSL2 e exportar o `HeightField` numérico dos dois métodos com o mesmo domínio, resolução e escala vertical. Amostrar em coordenadas iguais ao longo do leito e em perfis transversais. Se a equipe assumir a chegada à foz como hipótese, marcar previamente o mesmo trecho de costa receptor e o mesmo corredor nos dois métodos. Usar a mesma regra para seguir o escoamento, incluindo o tratamento de patamares, e registrar se ele alcança o receptor pelo corredor, onde desvia e qual a maior subida no perfil. Verificar o procedimento em um terreno sintético simples com descida até a saída e em outro com uma barreira ou depressão fechada no corredor. [Critérios de superfície](adr/0003-reintegracao-e-validacao.md#aceitação)
2. **Testar outros perfis e traçados.** Começar com a mesma máscara, histograma e semente. Variar só as cotas do CSV para testar inclinação. Em outro traçado, usar a mesma linha para orientar o mapa `P` e para criar as sementes, registrando a largura e a intensidade do guia pintado. A base da malha é a mesma e cada execução volta a sintetizar o campo de alturas com as restrições do rio. Depois repetir com outras sementes para variar a malha na mesma região, e com outra máscara para testar outra costa. [Varredura publicada](https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/results/experiment-delay/index.html)
3. **Medir custo para a mesma tarefa.** Para sustentar ganho computacional, registrar tempo total e por etapa e pico de memória, com repetições na mesma máquina e saídas avaliadas com os mesmos critérios de qualidade. Para medir esforço de autoria, registrar separadamente o tempo e as intervenções para produzir um canal com o perfil pedido. Os dados atuais já medem controle de cota e entalhe. O tempo de crescimento sozinho cobre apenas uma etapa da geração.

Para avaliar o canal, fixar critérios antes das novas execuções e publicar o resultado de cada par, incluindo os casos em que `D=2` aumenta o erro, perde o entalhe ou deixa de atingir a saída escolhida. A varredura existente serviu para escolher `D=2` no perfil baixo. Usar pelo menos um caso novo com esse valor fixado para avaliar se o resultado se repete.

**Extensão futura em estudo.** Calcular automaticamente o traçado a partir do relevo, orientar o escoamento até uma foz autorizada e testar a incorporação do canal à síntese por iso-contornos. Os ensaios de A*, Dijkstra e a proposta de Physarum abaixo pertencem a essa extensão. A validação do canal já implementado usa o traçado fornecido e o campo de alturas final.

### Auditoria da importação

O hash da árvore Git de `original:contours` é `4a271e60dddfeafc897499aadae08a1845e752ce`, igual ao da raiz publicada pelos autores em `090e35a`. A cópia importada é idêntica àquela revisão. O `main` acadêmico em `8de54ec` tem 22 commits após a importação, registrados no Git como Lucasrib. Dentro de `contours/`, são sete arquivos modificados e três adicionados. O comparativo completo inclui scripts, dados de experimentos e a página de resultados. [Revisão original](https://github.com/Arches-Team/Contours/tree/090e35a929a0746c68264f89f16335d86da61e8a) · [Comparação da tag com o main](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/compare/original...main)

| Mudança | Efeito |
| --- | --- |
| Compatibilidade e reprodução | Correções de GCC/Qt e caminhos de imagens, modo em lote para a Figura 11 e fixação de `QT_HASH_SEED` no script de execução. [Compatibilidade](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/0e18ff0) · [Modo em lote](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/19ff228) |
| Experimento com leito explícito | A extensão recebe um CSV manual, projeta o traçado na malha e usa as cotas como alvos para sementes. Acrescenta controle com `P` uniforme, modo de canal e atraso de espalhamento. [Cotas explícitas](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/f3f63cb) · [Canal](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/2a9015d) · [Atraso](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/3ef6705) |

Os arquivos de implementação da malha, do Eden original, da extração de isolinhas e da interpolação coincidem com os da revisão importada. A extensão cria uma variante do Eden com sementes prescritas e reutiliza `P` e `R`. A página pública confirma a proposta apresentada com traçado manual. O link do Checkpoint 2 exige autenticação. O escopo da disciplina acima foi conferido no enunciado entregue pelo professor. [Página do projeto](https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/) · [Checkpoint 2](https://claude.ai/artifact/1UBaWMzWhfY5voAZN24pEk)

## Pergunta para uma extensão futura de roteamento

É possível obter automaticamente um curso d’água contínuo entre uma nascente indicada e uma saída válida, usando o relevo gerado por iso-contornos, e incorporar esse traçado ao terreno mantendo o escoamento? O primeiro experimento usa um curso principal por execução, em um domínio sintético costeiro, com nascente indicada e foz fixa ou escolhida entre saídas permitidas. A seleção automática da nascente, os afluentes, a delimitação da bacia e a simulação hidráulica ficam para outra etapa.

O **roteamento no relevo existente** é a primeira etapa. Produz uma polilinha, um perfil e a comprovação de que o caminho no grafo chega ao exutório. A **síntese do canal** é o resultado proposto em computação gráfica. Usa o caminho como restrição para gerar o terreno e precisa comprovar que o leito reconstruído chega ao mesmo exutório. O roteamento já é viável nos dados examinados. A síntese ponta a ponta ainda precisa ser validada no campo de alturas interpolado.

## O que existe hoje

- Huftier et al. já constroem uma rede irregular triangulada (TIN) com amostragem Poisson e vizinhança Delaunay. O crescimento *Inward Open Eden Growth* começa na borda e atribui um índice de chegada a cada nó. O mapa **P** pesa o sorteio da frente. **R** guarda a ordem de chegada no código. O histograma **H** converte essa ordem em cotas e pode dar a mesma altura a nós com ranks diferentes. Isolinhas são extraídas da triangulação e o campo de alturas é reconstruído a partir delas. [Artigo, §§3.2–3.3, 4.2–4.5 e 6.6](https://doi.org/10.1111/cgf.70389)
- A extensão manual publicada obteve, para o **perfil baixo** com atraso `D = 2`, **85,9% de leito entalhado nos dois lados** e **erro médio de cota de 0,023** em cinco sementes, usando um único traçado e 12 níveis. No perfil derivado do controle, o entalhe com `D = 2` foi **36,7%**. Esses valores dão referências para o experimento, com a forma do vale dependente do perfil. [Resultados da varredura de atraso](https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/results/experiment-delay/index.html) · [README](../README.md)
- Na Figura 11, máscara, mapa de probabilidade e histograma são entradas diferentes. `rockies_zoom_breach.png` fornece uma distribuição de alturas. As coordenadas da imagem do DEM original se perdem nessa conversão, então o terreno da Figura 11 não corresponde à topografia georreferenciada daquele lugar. O `terrain.png` é uma exportação para visualização. [Leitura do histograma](../contours/AppIso/AppIso/Source/main-window-app.cpp#L3971) · [Exportação do terreno](../contours/AppIso/AppIso/Source/main-window-app.cpp#L4570)

```mermaid
flowchart LR
    A["Máscara → GraphPoisson"] --> B["Eden de controle → R e H → cotas"]
    B --> C["Grafo de escoamento → rota nascente–foz"]
    C --> D["Polilinha e perfil no terreno de controle"]
    C --> E["Sementes do canal na mesma malha"]
    E --> F["Isolinhas → HeightField interpolado"]
    F --> G["Validação do leito e da foz"]
```

### Mapa do código

| Etapa | Onde ler | Implicação |
| --- | --- | --- |
| Construção e leitura da malha | [`graph.cpp`](../contours/AppIso/AppIso/Source/graph.cpp#L13), [`GraphPoisson::Neighbours` e `IsBorder`](../contours/AppIso/AppIso/Include/graph.h#L166) | Reusar a vizinhança e as posições. `coast` exporta a borda computacional. |
| Sorteio e ranks | [`iso-vecto-generation-v1.cpp`](../contours/AppIso/AppIso/Source/iso-vecto-generation-v1.cpp#L135) | `P` é um peso de crescimento. `R` é ordinal e não fornece declive em metros. |
| Entrada, geração e exportação do experimento | [`RunRiverExperiment`](../contours/AppIso/AppIso/Source/river-experiment.cpp#L139), [exportação CSV](../contours/AppIso/AppIso/Source/river-experiment.cpp#L245) | Já há `nodes.csv` e `edges.csv`. A integração por IDs entra entre a criação do grafo e a montagem das sementes. |
| Sementes e atraso | [`river-generation.cpp`](../contours/AppIso/AppIso/Source/river-generation.cpp#L79) | Sementes prescritas podem ser ativadas sem conferir ligação a jusante. Há fallback que adianta ativações quando a frente esvazia. |
| Cotas e superfície | [`SetIsosFromHistogram`](../contours/AppIso/AppIso/Source/main-window-app.cpp#L5435), [`SetIsos`](../contours/AppIso/AppIso/Source/main-window-app.cpp#L5413), [`InterpolateField`](../contours/AppIso/AppIso/Source/iso-line-terrain.cpp#L133) | O terreno numérico vem de isolinhas reescaladas e interpoladas. As alturas nodais e as da superfície podem divergir. |
| Métricas | [`metrics.py`](../scripts/metrics.py#L26), [declive e fluxo no `HeightField`](../contours/AppIso/AppIso/LibHeightfield/Source/heightfield-flow.cpp#L11) | A métrica atual é global e usa ranks. O código de raster auxilia o diagnóstico de declive, com tratamento de patamares ainda necessário. |

## O que foi verificado

O repositório acadêmico foi clonado a partir de `origin/main`. A conta ativa tem `WRITE` no repositório da equipe e `READ` no dos autores, conforme a API do GitHub. O `git push --dry-run` aceitou a simulação de envio a uma branch nova. Uma consulta posterior confirmou a ausência da branch no remoto. O site é publicado a partir da raiz de `main`. [Repositório da equipe](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026) · [Importação do código original](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/commit/1c45f2bce1) · [Repositório dos autores](https://github.com/Arches-Team/Contours)

### Prova em memória com dados publicados

Dados de `results/experiment-delay/perfil-baixo/{control,channel-d2}/seed-{239..243}`. O `control` usa `P` uniforme e lê o CSV manual só para medir. Para o ensaio, a origem foi o último nó do traçado manual (`river_index` máximo). A foz manual foi o nó com `river_index=0`, considerado válido somente se marcado como costa. A prova usou a adjacência exportada e todos os nós com `coast=1` como saídas candidatas. A verificação de segmentos contra a máscara e de conexão com um receptor externo fica para a integração. Usou-se Dijkstra com comprimento XY, parando na primeira costa, e compararam-se as regras de admissão `R[v] < R[u]`, `h[v] < h[u]` e `h[v] <= h[u]` para cada passo `u → v`.

| Semente | Saída livre por rank decrescente | Saída livre por altura não crescente | Foz manual por altura não crescente | Arestas planas do canal manual em `channel-d2` |
| --- | --- | --- | --- | --- |
| 239 | 17 nós, 257,96 m | 16 nós, 255,42 m | 34 nós, 554,75 m | 46 de 48 |
| 240 | 17 nós, 261,86 m | 17 nós, 260,36 m | Nó fora da costa | 47 de 49 |
| 241 | 15 nós, 238,39 m | 15 nós, 238,39 m | 34 nós, 575,09 m | 47 de 49 |
| 242 | 15 nós, 252,07 m | 15 nós, 252,07 m | Nó fora da costa | 44 de 46 |
| 243 | 16 nós, 248,05 m | 16 nós, 248,05 m | Nó fora da costa | 44 de 46 |

A queda estrita em cada cota deixou a origem mapeada sem rota nas cinco realizações de controle. A regra de rank levou as cinco a alguma costa, mas não chegou às duas fozes manuais marcadas como costa. A regra que admite patamares chegou às duas. Com o mesmo solver, a política de patamares e de exutório mudou quais rotas eram possíveis. [CSV e artefatos por execução](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/tree/8de54eccc5d8196c2a92892e39415cd4860dccd1/results/experiment-delay/perfil-baixo)

Nos dez grafos da tabela, todos os nós atingem alguma borda por ranks decrescentes e por cotas não crescentes, verificado por busca reversa iniciada nas costas. As cinco rotas manuais de `channel-d2` não têm salto de adjacência nem subida nas cotas do grafo. Em três delas, o último nó a jusante ainda está no interior. Logo, a contagem global de vizinhos de rank menor pode dar zero falhas enquanto a linha desenhada termina antes da costa. Uma triagem visual por interpolação bilinear no PNG exportado, usando o mapeamento da Figura 11 e tolerância de 0,001 da faixa de cada imagem, sinalizou de duas a sete possíveis subidas por semente entre nós consecutivos. O teste no `HeightField` deve confirmar a transformação espacial e medir com a escala numérica do terreno. [Métrica atual](../scripts/metrics.py#L35) · [Transformação usada pelo site para a Figura 11](../scripts/site_page.py#L85)

### Reprodutibilidade e ambiente

Em cópia temporária dos 30 runs da varredura do perfil baixo, a reexecução de `scripts/metrics.py` produziu os mesmos `summary.csv` e `summary.md`, byte a byte. A sintaxe dos scripts Bash passou. Os scripts e os resultados versionados são a referência disponível para regressão. A leitura dos arquivos versionados não encontrou suíte de testes automatizados nem CI do projeto.

O comando `bash scripts/setup.sh` parou na checagem de `cmake`, `pkg-config` e GLEW neste Mac. O script e o modo em lote presumem o ambiente Linux do projeto. Uma sonda local retornou OpenGL 4.1 e GLSL 4.10, enquanto o renderizador já usa GLSL 4.30. A geração do AppIso e a validação numérica do terreno reconstruído seguem pendentes. Os CSVs existentes permitem testar a busca em CPU neste ambiente. Para reproduzir a geração original, a referência é o ambiente Ubuntu/WSL2 documentado com Qt, GLEW, contexto gráfico compatível e `QT_HASH_SEED=0`. [Dependências e execução](../README.md#dependências) · [Inicialização do modo em lote](../contours/AppIso/AppIso/Source/main.cpp#L56) · [Shader do renderizador](../contours/AppIso/AppIso/LibMaya/Shaders/heightfield_raytrace.glsl#L1)

## Ordem de desenvolvimento da extensão de roteamento

| Etapa | Trabalho | Critério de conclusão |
| --- | --- | --- |
| 1. Reproduzir a busca em CPU | Ler os CSVs do `control`, escolher origem e saídas, implementar Dijkstra e emitir IDs, coordenadas, perfil e diagnóstico. Usar a linha manual apenas para fixar pontos de comparação. | Uma rota simples por execução, saída válida, arestas presentes no grafo, cotas não crescentes e resultado repetível. Casos inválidos retornam diagnóstico. |
| 2. Ver a rota no terreno de controle | Sobrepor a rota a isolinhas e terreno e plotar cota por distância. Exercitar foz fixa e livre, patamares e várias posições de nascente. | A linha está no domínio e termina no receptor declarado. O perfil e o mapa explicam desvios e extensões planas. |
| 3. Reintegrar e validar o canal | Em Ubuntu/WSL2, reaproveitar a realização de `GraphPoisson`, passar os IDs ao modo `channel`, comparar com o controle e medir o `HeightField` reconstruído. | O leito reconstruído conecta a nascente à foz, sem subidas acima da tolerância registrada. Documentar erro de perfil, efeito nas margens e mudanças dentro e fora do corredor. |
| 4. Testar Physarum orientado | Usar as mesmas entradas, custos e critérios de validade do solver de referência. | Obter comparação reproduzível de validade, custo, tempo, memória e convergência, com falhas registradas. |

Antes da etapa 3, definir quanto a síntese pode alterar o relevo de controle, especialmente fora do corredor, e se há uma foz específica que deve ser mantida. O roteador de referência admite foz fixa e foz livre. Para um teste posterior com terreno real, escolher um MDE com cotas, escala espacial, máscara de dados ausentes e saída documentada. O dado real pode ser um adaptador raster com vizinhança definida, usando o mesmo contrato de roteamento. [Dados de elevação SRTM/USGS](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-shuttle-radar-topography-mission-srtm)

### Como medir a melhoria

| Comparação | O que medir |
| --- | --- |
| Figura 11 com `P` pintado e síntese com rota automática | Comparar o resultado no terreno usando a mesma máscara, histograma, semente e resolução. Medir o tempo completo da síntese, a validade da saída e a forma do canal. Registrar o tempo de preparação das entradas e as intervenções manuais em separado. A Figura 11 entrega terreno e isolinhas, então o tempo de Dijkstra isolado não é comparável ao tempo total do método original. |
| Canal manual e canal com rota automática | Usar o mesmo sintetizador e a mesma malha. Medir o esforço para preparar o traçado, o tempo computacional por etapa, a chegada à foz e a qualidade do leito reconstruído. Usar o controle com `P` uniforme para medir a alteração de relevo causada por cada canal. |
| Dijkstra e Physarum orientado | Fixar grafo, origem, foz, custo e validação. Medir tempo e memória, taxa de rotas válidas e custo da rota. Fazer repetições na mesma máquina, registrar falhas e relatar mediana e dispersão em diferentes tamanhos de malha. [ADR 0004](adr/0004-physarum.md) |

A hipótese é obter um canal de qualidade comparável com menos preparação manual. Um ganho computacional exige reduzir tempo ou memória em uma tarefa equivalente, com a mesma exigência de saída e qualidade. Os ensaios em memória deste diagnóstico verificam viabilidade de roteamento. A comparação de eficiência fica para a implementação e os experimentos pareados.

### Candidato a reduzir o trabalho da busca

Para foz fixa e custo igual à soma dos comprimentos XY das arestas, A* pode usar a distância em linha reta até a foz como limite inferior do custo que falta. Um ensaio em memória comparou A* com Dijkstra sobre as mesmas arestas de cota não crescente dos cinco controles. Em cada realização, uma foz candidata encontrada pelo ensaio de saída livre foi fixada como destino para os dois algoritmos. Nas sementes 239 e 241 também foi testada a foz manual válida. Toda borda foi tratada como terminal. [Artigo de Hart, Nilsson e Raphael sobre A*](https://ai.stanford.edu/~nilsson/OnlinePubs-Nils/PublishedPapers/astar.pdf)

Nos sete pares de origem e destino, A* encontrou o mesmo custo mínimo e retirou da fila de prioridade de 76% a 91% menos vértices com distância válida, incluindo o destino. Para a foz 392 na semente 239, foram 42 vértices com A* e 331 com Dijkstra, ambos com percurso de 255,42 m. A contagem mede o trabalho de busca nesses casos selecionados. Tempo, memória e impacto na geração completa continuam por medir. Se a foz ou o conjunto de saídas se mantiver fixo enquanto o usuário muda a nascente, outra opção é reaproveitar as distâncias calculadas por Dijkstra reverso na mesma malha.

Se a atividade exigir acelerar o próprio método de Huftier et al. para a mesma tarefa e com a mesma política de crescimento, a seção 6.3 do artigo já sugere uma árvore de segmentos para o sorteio ponderado da frente de Eden em tempo logarítmico. Nesse caso, a contribuição seria implementar e medir essa otimização contra o sorteio atual, preservando as probabilidades de seleção e verificando o efeito nas saídas. Essa hipótese precisa de um benchmark do Eden, além da medição do roteador. [Artigo de Huftier et al., §6.3](https://doi.org/10.1111/cgf.70389)

### Casos de teste da próxima etapa

- **Malhas pequenas:** descida direta, duas rotas de mesmo custo, patamar com saída, patamar fechado, depressão, componente desconectado e rota que só existe se houver subida.
- **Contrato:** nascente ausente ou coincidente com a foz, foz fora do conjunto permitido, duas costas com parada na primeira, borda interna fechada, aresta que atravessa área inválida, coordenada/cota inválida e preservação dos IDs na reintegração.
- **Experimentos existentes:** sementes 239–243, execução de controle, canal manual com `D=2` e pelo menos uma rota automática por semente. Usar a mesma topologia, máscara, histograma e semente em cada comparação pareada. Testar também uma segunda geometria de máscara e casos com foz designada.
- **Superfície:** medir desnível total, maior subida, extensão plana, erro de cota do leito, entalhe nas duas margens, assimetria e alteração de altitude dentro e fora do corredor. Fixar unidades, resolução e tolerâncias antes de comparar. A largura e os resultados de desempenho devem ser relatados com a resolução e os parâmetros que os produziram.

## Decisões propostas

- [ADR 0001 — Escopo, grafo e saídas válidas](adr/0001-escopo-e-grafo.md)
- [ADR 0002 — Roteamento de referência e patamares](adr/0002-roteamento-e-patamares.md)
- [ADR 0003 — Reintegração e validação do relevo](adr/0003-reintegracao-e-validacao.md)
- [ADR 0004 — Physarum como comparação experimental](adr/0004-physarum.md)
