# E5 — confirmação em traçado independente

20 casos novos sequenciais, perfil baixo, sementes239–243, baseline/controle/D1/D2. Insumos congelados no commit d47c7fd antes da geração, com hashes em experiments/confirm/manifest.json. A segunda linha desloca X em40m*sin(pi*s/L), preservando extremidades e cotas do perfil; o sinal foi escolhido somente pela máscara. Não houve ajuste após observar as saídas.

O mapa P acompanha essa mesma linha: gaussiana com FWHM nominal efetiva50m após potência4, antes da quantização8bits e do piso de pesos. Mesma máscara, histograma, densidade e geometria pareada por semente. A largura do guia e a de um leito de nós continuam diferentes; declarar essa limitação.

A tendência se repetiu: D1 campo18,63% de entalhe/p95 0,005305; D2 80,44%/0,009122. Baseline e controle0% nesse corte. O canal explícito continua oferecendo controle nodal; maior entalhe custa transições mais íngremes. Quatro das cinco sementes do canal satisfazem o contrato de receptor≤3r; nenhuma passou na verificação estrita da trajetória no campo reconstruído.

Não se comprovou drenagem física nem superioridade geral. A confirmação é outro traçado na mesma máscara, não outra região geográfica ou uma amostra ampla de bacias. O protótipo de margens não foi usado, pois falhou na aceitação E4. Resultados desfavoráveis foram preservados.

Reprodução: `mise run field-study --out artifacts/execucao-2026-11-21/e5 --case confirm --profiles baixo --generate`. O comando recusa divergência dos hashes congelados. `summary.md` e `report.json` contêm pares e diagnósticos, e datasets/confirm contém artefatos locais regeneráveis.

Resultado desfavorável adicional: no campo da confirmação, MAE médio da referência0,03213; D1 0,03229; D2 0,03525. A melhoria nodal não implica vantagem média da superfície; não omitir esse resultado no artigo.
