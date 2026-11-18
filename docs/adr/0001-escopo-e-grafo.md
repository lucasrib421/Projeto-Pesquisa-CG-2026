# ADR 0001 — Escopo, grafo e saídas válidas

**Estado proposto · 13 de novembro de 2026**

**Exploração histórica, fora do plano vigente.** O [ADR 0005](0005-consolidar-canal-e-prioridades.md) prioriza consolidar o canal manual. Este texto não aprova nem exige implementar roteamento automático.

## Contexto

O método aberto de Huftier et al. já sintetiza relevo sobre um grafo a partir de iso-contornos. A extensão manual publicada no repositório acadêmico permite introduzir um canal desenhado. A nova proposta calcula o traçado sobre esse relevo e entrega uma linha de escoamento por execução, com início indicado e destino que represente uma saída do sistema. Uma bacia hidrográfica é a área que contribui para um exutório. Essa área e a rede de afluentes são resultados adicionais ao traçado principal. [Proveniência e proposta](../curso-dagua.md#origem-do-método-e-contribuição-proposta)

## Decisão

Reusar os vértices e as arestas de `GraphPoisson` como base da busca. O grafo de escoamento é uma vista dessa adjacência, com o sentido de cada passo definido pelas cotas e pela política do [ADR 0002](0002-roteamento-e-patamares.md). Para a primeira prova, ler `nodes.csv` e `edges.csv` do terreno de controle. Ler dados de `channel-d2` para avaliar o canal manual introduzido, pois suas cotas já respondem a esse traçado.

| Contrato | Dados |
| --- | --- |
| Domínio | Identificador da realização da malha, unidade horizontal e vertical, máscara de pontos e segmentos permitidos e conjunto de bordas abertas. |
| Vértices | ID, posição `(x,y)`, cota `h` e rank opcional para diagnóstico. No conjunto da Figura 11, XY está em metros e `h` é normalizada. |
| Arestas | Pares existentes na malha, com comprimento XY positivo. Validar que o segmento fica no domínio admitido em máscaras recortadas. |
| Origem | ID interior fornecido ou ponto do usuário projetado uma única vez para um nó interior, com tolerância espacial registrada. |
| Destino | Um ID autorizado no modo fixo, ou qualquer ID de um conjunto permitido no modo livre. Bordas abertas são terminais. Uma borda aberta que não pertence ao conjunto permitido é um término inválido para aquela solicitação. |
| Saída | IDs únicos ordenados da nascente à foz, coordenadas, cotas e diagnóstico. Distinguir entrada inválida de caso válido sem rota admissível. |

Na Figura 11, `coast=1` é uma indicação inicial de saída. O campo vem de `IsBorder`, que trabalha com a máscara e o recorte da triangulação. O dado aceita, inclusive, a exceção de vértice isolado. Para o experimento de foz fixa, selecionar um nó costeiro autorizado. Se a coordenada manual estiver fora da costa, reportar isso. Um eventual ajuste da posição deve respeitar tolerância declarada e ser registrado como outro ponto.

Para estender a outra máscara ou a um MDE, declarar quais segmentos dão acesso a um receptor externo. Uma borda interna, lacuna de dados ou recorte do raster pode parecer costa ao algoritmo. Um exutório na borda de um recorte demonstra apenas a saída do domínio modelado enquanto a continuidade até um receptor externo estiver por comprovar. [Borda no código](../../contours/AppIso/AppIso/Include/graph.h#L182) · [CSV exportado](../../contours/AppIso/AppIso/Source/river-experiment.cpp#L254)

## Alternativas e consequências

- Rasterizar o relevo sintético antes da busca acrescentaria escolha de resolução, vizinhança e uma transformação espacial. Um raster numérico faz sentido como fonte em um experimento futuro com MDE ou como verificação da superfície final.
- Usar uma imagem ou um SVG como entrada principal exigiria inferir escala, cotas e conectividade. A malha e seus CSVs já expõem esses dados de forma direta.
- O caminho no grafo prova que o curso entregue chega ao exutório designado sob a política de cotas. Se a equipe quiser declarar que todo o domínio drena para fora, medir também a alcançabilidade global a partir das saídas autorizadas. Em nenhum dos dois casos a garantia do grafo substitui o teste da superfície final.
