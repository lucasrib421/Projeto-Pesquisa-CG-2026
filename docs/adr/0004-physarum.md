# ADR 0004 — Physarum como comparação experimental

**Estado proposto · 13 de novembro de 2026**

**Exploração histórica, fora do plano vigente.** O [ADR 0005](0005-consolidar-canal-e-prioridades.md) mantém Physarum como possibilidade futura, sem implementação prevista nesta etapa.

## Contexto

O Physarum clássico representa canais por condutâncias que se adaptam ao fluxo entre origem e destino. Sua formulação de caminho mínimo usa grafo não orientado, portanto o fluxo pode percorrer uma aresta contra a direção admitida pelo relevo. Há formulações orientadas com convergência para programas lineares de custo positivo sob hipóteses do modelo. Uma unidade de fluxo entre nascente e foz, com conservação nos nós intermediários e fluxo não negativo por arco, é um problema desse tipo. A dinâmica numérica requer resolver repetidamente um sistema para o fluxo, atualizar condutâncias e extrair um único caminho a partir do resultado. [Tero et al. (2007)](https://pubmed.ncbi.nlm.nih.gov/17069858/) · [Bonifaci et al. (2012)](https://arxiv.org/abs/1106.0423) · [Facca et al. (2020)](https://arxiv.org/abs/1906.07781)

## Decisão

Usar Dijkstra como referência e avaliar **Physarum orientado** após fixar a política de saídas, patamares e custos. Começar com foz fixa e alcançável. Aplicar o mesmo conjunto de arcos e custos positivos nos dois métodos. Para comparar foz livre em uma etapa posterior, pode-se ligar as saídas admissíveis a um destino virtual com o mesmo custo positivo em cada arco adicional e remover esse destino ao devolver a rota.

- Verificar alcançabilidade antes de resolver. Manter os custos e as restrições iguais aos da referência para que a diferença observada venha do método. O modelo dirigido clássico discutido em trabalho anterior tem uma errata sobre hipóteses de convergência. A variante, a discretização e as condições empregadas devem estar documentadas. [Errata do modelo orientado](https://www.iasi.cnr.it/~vbonifaci/pub/physarum-icalp-erratum.pdf)
- Registrar passo de atualização, condutâncias iniciais, tolerância de convergência, resíduo de conservação, limite de iterações e regra de extração determinística. Em empates, a solução de fluxo pode repartir peso entre rotas. Validar o caminho extraído quanto a sentido, adjacência, ciclos e término. Registrar falha de convergência ou extração como resultado do ensaio.
- Medir taxa de rotas válidas, custo e diferença percentual em relação ao ótimo, tempo e memória incluindo extração, número de iterações e estabilidade com diferentes parâmetros. Comparar em malhas de mesmo tamanho e em tamanhos crescentes. Reportar também a qualidade do perfil quando o ensaio incluir síntese.

## Consequências

Há viabilidade algorítmica para o comparador. A garantia de escoamento vem dos arcos e do destino, e permanece sujeita à validação da superfície final. Com o mesmo custo, a solução exata já fixa o melhor valor possível. A pergunta experimental é quanto custa a abordagem bioinspirada e com que estabilidade ela encontra uma rota válida de custo comparável. Qualquer alegação de melhor desempenho depende das medições. Se houver interesse posterior em rotas alternativas, redes ou objetivos com múltiplas demandas, o problema e a comparação precisarão de outra formulação. [Exemplo de síntese de terrenos por redes de drenagem](https://perso.liris.cnrs.fr/apeytavi/website/publication/hal-01339224/)
