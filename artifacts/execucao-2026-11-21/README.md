# Execução sequencial — 21/11/2026

Atualização posterior: em 24/11 o usuário esclareceu que não há modelo específico; artigo candidato compilado e camada mise isolada estão no [registro de fechamento](../entrega-2026-11-24/README.md). Este documento conserva o estado histórico da execução de 21/11.

E0–E5 foram executadas nesta cópia independente, na branch `docs/viabilidade-curso-dagua`, sem remotos. Nenhum push foi feito e o checkout do colega foi preservado. As etapas, os experimentos e os contêineres de geração foram executados um por vez; a compilação usou no máximo dois processos.

| Etapa | Resultado | Evidência |
| --- | --- | --- |
| E0 | AppIso compilado; crescimento incompleto e falhas de exportação deixam de aparentar sucesso | [Integração](e0/README.md) |
| E1 | Campo numérico corresponde ao mesmo objeto do PNG; rampa verifica eixos, escala e orientação | [Exportação](e1/README.md) |
| E2 | Entrada validada; receptor explícito; diagnóstico separado para grafo e superfície | [Contrato](e2/README.md) |
| E3 | 40 casos novos: dois perfis, quatro modos, cinco sementes | [Comparação](e3/README.md) |
| E4 | Dois pilotos; W30 perde conectividade e W60 é incompatível. Protótipo desligado | [Resultado negativo](e4/README.md) |
| E5 | 20 casos novos em outro traçado, com insumos congelados antes da rodada | [Confirmação](e5/README.md) |
| E6 | Conteúdo, figuras, referências, demonstração e relatório interno prontos; artigo no modelo oficial pendente | [Pacote e revisão](e6/README.md) |

## O que os resultados sustentam

O canal explícito mantém controle das cotas dos nós e torna o entalhe mais frequente. D2 produz maior entalhe que D1, com transições mais íngremes. Isso se repetiu no segundo traçado. Porém, controlar os nós não garante a trajetória na superfície reconstruída: nenhuma das cinco sementes de cada comparação passou na verificação estrita do percurso no campo. Na confirmação, o erro médio de cota no campo foi menor na referência do que em D2. Não há demonstração de superioridade geral, drenagem hidráulica ou bacia completa.

W30 melhorou algumas medidas de inclinação, preservando leito e exterior no grafo, mas criou 1.622 células novamente inalcançáveis no teste discreto do campo. O critério já estava fixado e o candidato foi recusado. W60 foi recusado por sobreposição ambígua. Não houve ajuste posterior para forçar aprovação.

## Testes, revisão e contagem

- **40 testes leves aprovados**, com módulos C++ reais, campos analíticos e regressões do agregador. O número de 36 em E4 é o histórico daquela etapa.
- QA real do AppIso: crescimento bloqueado, exportação, arquivos antigos, entradas incompatíveis e execução normal. A reprodução curta final passou, com adaptador desligado e valores publicados preservados.
- **60 casos de comparação novos**, mais dois pilotos de largura e ensaios de integração/contrato. Os 135 casos históricos auditados e os 70 reaproveitados anteriormente não são somados como execuções novas.
- A revisão identificou seleção excessiva de análises em cache. O agregador agora usa somente os casos solicitados; E3 permanece com 40, E5 com 20 e E4 com um campo e uma rejeição. A reanálise preservou exatamente as médias E3/E5 e a rejeição E4. Preflight verifica geometria, configuração, escala e hashes para impedir comparações incompatíveis ou análises desatualizadas.

## Como reproduzir

Leia [operação](../../docs/operacao.md) e [demonstração](../../docs/demonstracao.md). `mise run backend start` ativa explicitamente o Docker Desktop no Mac. `mise run reproduce --quick --out artifacts/nova-qa` compila e executa integração em destino novo. Sem `--quick`, executa toda a sequência, serialmente. `--dry-run` exibe os comandos sem gerar dados. A análise de dados existentes e `mise run report` não iniciam Docker.

Os campos e logs volumosos ficam locais em `datasets/` e são ignorados pelo Git; metadados, análises, insumos, código, figuras e o relatório interno são versionados. Campos ignorados podem ser regenerados pela receita, sem alterar os insumos congelados. O relatório interno está em `output/pdf/relatorio-revisao.pdf`, relativo à raiz desta cópia.

## Continuação delimitada

Receber o modelo oficial, integrar o conteúdo e revisar o artigo compilado. Uma futura tentativa de corrigir a superfície deve partir dos diagnósticos de reconstrução/conectividade; não ativar o protótipo recusado. Mudar o percurso, trocar o solver ou adotar reconstrução global exige revisão do escopo. O Physarum não é necessário para reproduzir os resultados atuais.
