# ADR 0002 — Roteamento de referência e patamares

**Estado proposto · 13 de novembro de 2026**

**Exploração histórica, fora do plano vigente.** O [ADR 0005](0005-consolidar-canal-e-prioridades.md) prioriza consolidar o canal manual. Este texto não aprova nem exige implementar um solver de caminhos.

## Contexto

No terreno atual, a cota de cada nó vem de uma das 12 classes do histograma. No controle do perfil baixo, a queda estrita a cada aresta deixou a origem mapeada sem rota nas cinco realizações. Exigir rank decrescente permitiu chegar a alguma costa, mas excluiu as duas fozes manuais válidas. Ambas se tornaram atingíveis com cotas não crescentes. O rank é uma ordenação de crescimento e desempata cotas iguais segundo o Eden. [Prova nos dados do projeto](../curso-dagua.md#prova-em-memória-com-dados-publicados)

## Decisão

Usar Dijkstra como referência exata para **um curso**. A cada aresta existente `{u,v}`, admitir o passo `u → v` se `h[v] <= h[u]`. A cota quantizada do CSV pode ser comparada diretamente. Cada arco custa o comprimento XY, estritamente positivo. Em cota igual, os dois sentidos são candidatos, e só entram na rota os passos que levem ao destino pela cadeia de predecessores. A positividade do custo dá um caminho ótimo sem ciclos, mesmo que o grafo candidato tenha ciclos. Resolver empates de modo reproduzível com ordem estável de IDs e fila de prioridade. [Algoritmo de Dijkstra](https://ir.cwi.nl/pub/9256)

1. Validar entradas, adjacência, unidades e saídas. Tornar toda borda aberta terminal, conforme o [ADR 0001](0001-escopo-e-grafo.md).
2. Buscar da nascente até a primeira saída permitida. No modo fixo, qualquer outra borda aberta encerra aquele ramo e a busca continua pelos demais.
3. Retornar a cadeia de IDs com comprimento, desnível total e extensão plana. Retornar `sem rota` se a busca esgotar os candidatos. Se houver uma rota inteiramente plana, registrar o desnível zero e tratar o resultado como conectividade, sem evidência de gradiente no leito.

Uma busca reversa a partir das saídas, com os mesmos arcos invertidos e a mesma regra de terminais, verifica quais nós conseguem drenar a alguma saída. Para várias origens com a mesma política de foz, Dijkstra reverso também calcula o menor custo de cada nó a uma saída e permite reutilizar os sucessores. No caminho encontrado, o custo restante diminui a cada passo inclusive dentro de um patamar. Essa orientação por custo garante progresso algorítmico, enquanto a declividade física continua dependente do relevo numérico. Com uma fila binária, o custo do Dijkstra é `O((V + E) log V)` e o espaço é `O(V + E)`. [Tratamento de áreas planas em MDEs](https://arxiv.org/abs/1511.04433)

## Alternativas e consequências

- **Maior declive local** é simples para uma descida a qualquer costa. Pode parar em um patamar, em uma depressão ou em uma costa diferente da pedida. Serve como comparação quando essas falhas são registradas. [Fluxo por declive em dados triangulados](https://doi.org/10.1029/2004JF000150)
- **Programação dinâmica por rank** resolve o problema em `O(V + E)` quando a ordem de rank já está disponível e os arcos a obedecem. É uma comparação útil no Eden, com conjunto de rotas mais restrito que o permitido pelas cotas discretas.
- **A\* com foz fixa** usa a distância em linha reta como estimativa do custo restante quando cada arco custa seu comprimento XY ou recebe uma penalidade adicional não negativa. A estimativa preserva o custo ótimo e pode reduzir o número de vértices visitados. Comparar com Dijkstra na mesma rota, incluindo tempo e memória. [Ensaio exploratório no controle](../curso-dagua.md#candidato-a-reduzir-o-trabalho-da-busca)
- **Preferência por vales** pode entrar como penalidade não negativa por desvio de um corredor baixo, por exemplo. Só introduzir esse custo se a rota mais curta falhar visualmente ou produzir um perfil inadequado. Medir a mudança de traçado e declarar a unidade e o peso do termo. Custo mínimo em metros é um critério geométrico de referência, com plausibilidade fluvial a avaliar na síntese.
- **Depressão fechada** retorna `sem rota` no relevo observado. Se a equipe autorizar alterar cotas, o preenchimento com *Priority-Flood* ou a abertura de um canal por corte constitui outro experimento. Registrar máscara de saídas, volume ou profundidade de alteração e validar a superfície condicionada. [Priority-Flood em malhas e rasters](https://arxiv.org/abs/1511.04463)
