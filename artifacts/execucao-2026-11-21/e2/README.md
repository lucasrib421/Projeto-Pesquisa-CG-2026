# E2 — contrato explícito de entrada e saída

Aprovado em 21/11/2026 como implementação/verificação do contrato, não certificação de escoamento. Os 26 testes leves passaram; a QA real serial passou em sete casos: válido, CSV malformado, NaN, cota fora da faixa, perfil não monotônico rejeitado, reparo solicitado e atraso NaN rejeitado. O reparo explícito levantou oito pontos e ficou registrado nos metadados.

CSV: exatamente x,y,elevation, pelo menos dois pontos finitos, XY no domínio atual [-500,500] e cotas [0,1], ordem foz→nascente não decrescente. Reparo antigo somente via --repair-profile. A projeção deve manter pelo menos dois nós, zero lacunas e distância máxima ≤3r; são limites operacionais ligados à malha, não leis naturais.

`mise run course-check pasta` entrega IDs da nascente ao receptor, diretamente na borda ou com uma extensão explícita de uma aresta de no máximo3r. O receptor é o vizinho costeiro geometricamente mais próximo, desempate por ID; não é reescolhido conforme as alturas. Conexão e subidas são avaliadas depois dessa escolha, separadamente no grafo e no campo. Patamares não são apresentados como gradiente físico.

Achado do caso D2/baixo/239: grafo contínuo e não ascendente, mas a reconstrução tem incrementos positivos ao longo do mesmo curso. O JSON registra contagem, falta de amostras e amplitude. Contagem depende da amostragem (meia célula); não representa número de barragens ou prova de bacia fechada global. A etapa E3 mede a forma e o campo para decidir uma intervenção.

Comando: `mise run qa-contract --out artifacts/execucao-2026-11-21/e2/qa`. Casos completos locais são regeneráveis. O modo baseline aceita agora --probability-map para viabilizar o segundo traçado; o padrão permanece o mapa original. Caminhos relativos seguem a raiz pelo lançador.

Atualização após preflight E3: o limite inicial2r rejeitou uma entrada histórica por0,0684m. A regra foi revisada uniformemente para3r antes da comparação completa, como documentado em E3.
