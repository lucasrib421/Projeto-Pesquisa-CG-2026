# Fechamento para a entrega de 29/11/2026

Decisão operacional de 24/11/2026: congelar novas tentativas de alterar a geometria até a entrega. O prazo restante será dedicado a redação, revisão da equipe, reprodução curta e organização do pacote. Corrigir apenas defeitos que impeçam reproduzir ou interpretar a evidência. Não iniciar Physarum, reconstrução alternativa, novos traçados ou outra busca de parâmetros.

## O que continua e o que fica encerrado

A contribuição do colega — traçado/cotas explícitas e atraso de propagação — permanece central. O protótipo opcional de margens foi ensaiado, recusado e fica desligado. Isso não descarta a contribuição da investigação: tratamento de falhas, exportação do campo real, validação e medições continuam sendo instrumentos do estudo e precisam estar disponíveis para reproduzir os resultados.

Pergunta do artigo: **como prescrever o leito e controlar a propagação afeta a fidelidade das cotas, o entalhe e as transições nas margens, e em que medida essas propriedades se conservam na reconstrução?**

Resposta sustentada: há ganho de controle nodal e um compromisso entre entalhe e variação transversal. A reconstrução limita a conservação das propriedades do percurso; a correção local avaliada não preservou a conectividade do campo. Não houve demonstração de superioridade geral nem certificação hidráulica.

## Versões e procedência

| Frente | Base e branch | Função na entrega |
| --- | --- | --- |
| Implementação do colega | `8de54ec` | Origem do canal explícito e do atraso; preservar atribuição |
| Operação enxuta | `entrega/mise-colega`, worktree `../entrega-mise-local` | Mise/Docker sobre essa base, sem alterar algoritmos; opção de integração isolada |
| Investigação | `docs/viabilidade-curso-dagua`, esta worktree | Instrumentação, testes, campos e resultados adicionais; fonte dos dados do artigo |

O nome `docs/` da branch de investigação é histórico: ela contém código. A cópia é local e sem remotos. A nova frente usa `git worktree`, portanto compartilha o histórico desta cópia; nenhum fork remoto foi criado e o checkout original não foi alterado. Não renomear branches agora nem mover resultados de uma versão para outra sem procedência.

A branch enxuta não substitui a versão que gerou os dados. Para a entrega reproduzível dos resultados adicionais, conservar a branch de investigação com o adaptador desligado e seus comandos. Não transportar apenas imagens para a branch do colega e declarar que aquela versão reproduz as novas medições.

## Redação e pacote

O manuscrito passa a ser [paper/artigo.md](../paper/artigo.md). O relatório anterior e `conteudo.md` são registros técnicos da execução; não usar sua sequência E0–E6 como organização do artigo. O manuscrito organiza problema, método, protocolo, resultados, discussão e conclusão, distinguindo autores do artigo, extensão da equipe e avaliação adicional.

As figuras existentes são suficientes. Priorizar pipeline, comparação de erros nós/campo, compromisso entalhe/transição e campos na mesma escala. O piloto negativo ocupa uma subseção secundária. Os relatórios numéricos, a seção de uso de IA e os comandos permanecem vinculados. Não apresentar os 40 testes como 40 experimentos científicos nem somar os estudos históricos aos 60 casos novos.

## Sequência sugerida para os cinco dias restantes

| Data | Entrega interna sugerida |
| --- | --- |
| 24/11 | Congelar escopo; preparar manuscrito e camada mise isolada; conferir procedência |
| 25/11 | Equipe revisar pergunta, autoria, método e conclusões do candidato já compilado |
| 26/11 | Incorporar revisão; conferir referências, figuras, tabelas e diagramação |
| 27/11 | Revisar o PDF e reproduzir um caso curto na revisão escolhida; conferir pacote |
| 28/11 | Equipe revisar versão candidata e preparar arquivos de entrega |
| 29/11 | Conferência final e envio pela equipe; publicação somente por comando explícito |

Este cronograma é uma proposta de organização, não uma automação nem uma promessa de trabalho em segundo plano. Em 24/11 o usuário esclareceu que não há modelo específico, apenas perfil acadêmico; essa orientação substitui a espera documental anterior. Foi preparado um candidato de nove páginas em duas colunas. A apresentação final de 03/12 pode aproveitar a mesma narrativa e o roteiro existente.

Revisão da equipe: confirmar nomes dos autores, títulos e cadastro; ler método e conclusões; conferir que o repositório entregue identifica as revisões e permite reproduzir as figuras. Decisões institucionais e envio não são inferidos da execução local.
