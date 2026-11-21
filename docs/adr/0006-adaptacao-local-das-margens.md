# ADR 0006 — Pesquisar adaptação local das margens

**Estado: direção de pesquisa vigente; operador proposto, não implementado · 18/11/2026.** Complementa o [ADR 0005](0005-consolidar-canal-e-prioridades.md), sem remover a prioridade de integração e validade.

## Atualização de execução — 21/11

O operador opcional foi implementado entre cotas e isolinhas, com caminho desligado compatível e testes. W30 reduziu os desníveis, mas criou células sem conexão no teste de grade e não foi aprovado; W60 foi rejeitado por ambiguidade. O resultado é negativo, o padrão continua sem adaptação e nenhuma garantia física foi alegada. [Relatório E4](../../artifacts/execucao-2026-11-21/e4/README.md). As decisões seguintes são o histórico que orientou o ensaio.

## Contexto

O percurso é definido antes do crescimento, mas o relevo do leito e das margens é gerado em conjunto. O atraso controla propagação em ranks; não especifica uma largura ou limite de inclinação. O [estudo pareado](../../artifacts/estudo-margens-2026-11-18/README.md) mostra compromisso entre entalhe e variação local inclusive nos atrasos intermediários.

## Decisão

1. Exportar e medir o campo reconstruído antes de corrigir margens. Completar a integração pendente do AppIso e das saídas visuais.
2. Avaliar primeiro D=1 e D=2 já implementados pelo colega, sem substituir sua contribuição.
3. Se o diagnóstico justificar, prototipar adaptação confinada ao corredor com leito e exterior fixos, desligada por padrão.
4. Preferir, para essa variante, cotas nodais depois do histograma e antes das isolinhas, mantendo a extração/reconstrução. A inserção depende dos testes de M1–M3 e não está implementada.
5. Medir a mudança no histograma e verificar conexão pelas novas alturas. Não usar ranks antigos como certificado do relevo alterado.

O [plano de pesquisa e implementação](../adaptacao-margens.md) contém fontes primárias, mapa de funções, hipótese do operador, alternativas, critérios de conclusão e testes adversos. É a referência detalhada para esta frente.

## Consequências

Preservar os geradores originais, a baseline, os modos do colega e o caminho desligado. Manter estados originais/adaptados identificados. Uma faixa estreita, cotas rígidas e baixa inclinação podem ser incompatíveis; ampliar alcance, alterar cotas ou rejeitar precisa ser explícito.

Adaptar só o PNG é descartado como intervenção geométrica. Adaptar apenas o campo final exigiria assumir e exportar a divergência em relação às isolinhas e cotas nodais. Difusão/Poisson permanece alternativa posterior com custo de integração maior. Não há alegação de novidade ou superioridade comprovada para o operador proposto.
