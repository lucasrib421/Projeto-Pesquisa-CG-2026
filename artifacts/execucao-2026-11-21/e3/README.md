# E3 — diagnóstico real do campo reconstruído

40 casos novos, sequenciais: perfis baixo/terreno, baseline/controle/D1/D2, sementes239–243. Todos foram gerados e tiveram geometria/arestas/linha conferidas entre pares. 32 testes leves passaram, incluindo rampa, seções transversais analíticas e barreira entre nós.

`summary.md` e `report.json` guardam resultados. Os cortes têm passo2m e alcance±60m; seções incompletas ou ambíguas são excluídas e suas contagens são explícitas. Não são médias de toda a área ou parâmetros geomorfológicos calibrados.

No perfil baixo, D1: entalhe de campo14,37%, p95 médio0,005232; D2:76,60%,0,009144. Na malha os entalhes eram64,59% e85,85%. Portanto, a reconstrução muda a leitura da forma, e o atraso traz um compromisso real. Os campos não passaram na verificação estrita de não ascensão ao longo do curso prescrito. Isso não prova que toda a superfície seja endorreica; o teste trata a trajetória indicada.

No contrato geométrico fixo de extensão≤3r, quatro das cinco sementes do canal têm receptor; a242 não tem vizinho costeiro dentro desse alcance. Não foi ampliada a tolerância da saída para obter aprovação. Diferenciar esse resultado da antiga contagem de nós diretamente na borda (2/5).

Correção de engenharia durante a preparação: projeção≤2r rejeitava a semente histórica243 (11,9564m, contra11,888m). Foi revisada para3r em TODOS os casos antes da rodada completa; todo o conjunto foi regenerado. Não muda altura, percurso ou otimiza métrica visual. O limite é uma convenção de admissibilidade documentada.

Decisão E4: ensaiar o adaptador opcional sobre D2 com larguras30m e60m, primeiro semente239/perfil baixo, sem mover leito, costa ou exterior. Avaliação prevista antes dos ensaios: preservar cotas/IDs; não criar nós sem conexão por cotas; reduzir p95 sem aumentar o máximo; manter pelo menos max(80% do entalhe anterior, entalhe anterior−10 pontos percentuais); não aumentar amplitude da barreira ao longo do curso no campo além de1e-6 normalizado. Histograma e mudança espacial serão registrados. São critérios experimentais, não limites físicos universais. Se falhar, registrar resultado negativo e confirmar o método existente em E5.

Reprodução: `mise run field-study --out artifacts/execucao-2026-11-21/e3 --generate`. Dados completos ficam em datasets/original, ignorados pelo Git e regeneráveis. Não interpretar a escala arbitrária de apresentação0–2500 como altitudes geográficas.
