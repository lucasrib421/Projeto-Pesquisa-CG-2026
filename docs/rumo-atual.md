# Rumo da investigação do canal manual

Revisão local de 18/11/2026. Este documento fixa o foco da investigação nesta cópia; não representa aprovação do professor nem alteração publicada pela equipe.

## Procedência e isolamento

A base do colega é o commit `8de54eccc5d8196c2a92892e39415cd4860dccd1` de `lucasrib421/Projeto-Pesquisa-CG-2026`. A consulta remota em 18/11 encontrou esse mesmo commit em `main`. A página pública foi lida e seu HTML coincide com o `index.html` dessa base (SHA256 `3fe557ac982a720378040b8e0919d8c59df1577a5ea0ff4cdf26d829e98467ba`).

Esta pasta foi criada por clone local independente e remoção do remoto, preservando também as modificações locais anteriores de documentação e operação. Não é uma cópia intocada dos autores nem apenas do colega: `git diff 8de54ec HEAD` mostra as alterações registradas sobre a base e `git diff` mostra o que ainda não foi commitado. A branch de trabalho é `docs/viabilidade-curso-dagua`, fora da main. Não foram copiados os diretórios ignorados de compilação. O checkout anterior permanece separado; esta etapa não escreveu nele nem enviou alterações ao GitHub. Os resultados analisados aqui são os artefatos publicados, sem nova geração do AppIso nesta revisão.

## Decisão de escopo

Consolidar a contribuição já implementada pelo colega: autoria de um curso d'água por traçado e cotas prescritas, com propagação atrasada a partir do leito. Manter o método de síntese por isolinhas e seu grafo. O sistema sintetiza o relevo sob essas restrições; não está apenas procurando um rio em um terreno real imutável.

Pergunta proposta: **nas mesmas condições, prescrever as cotas e atrasar a propagação melhora o controle do leito e seu entalhe, sem introduzir desníveis locais indesejados, preservando a conexão não ascendente à saída declarada?**

Roteamento automático, Physarum, afluentes e delimitação de bacias ficam como possibilidades futuras. Os ADRs 0001–0004 registram explorações anteriores e não tornam essas frentes obrigatórias. O [ADR 0005](adr/0005-consolidar-canal-e-prioridades.md) registra a decisão vigente, as prioridades e seus critérios de conclusão. O protocolo de execução continua em [protocolo-experimental.md](protocolo-experimental.md); esta decisão delimita seu uso.

## Professor, artigo e implementação

| Fonte | O que sustenta | Consequência para o trabalho |
| --- | --- | --- |
| Enunciado `../../Untitled.pdf`, pp. 1–3, §§4.1–4.2 | Investigação delimitada, implementação e comparação reproduzível; superar o artigo não é obrigatório; resultado negativo bem investigado é válido. | Demonstrar uma extensão e seus limites. Redução de tempo e ausência absoluta de precipícios não aparecem como exigências gerais. Orientações verbais adicionais são desconhecidas. |
| Artigo de Huftier et al., §6.6, p. impressa 12 / PDF 13 | Sugere rios desenhados com cotas explícitas como trabalho futuro. | A proposta do colega tem uma ligação direta com o artigo. |
| Artigo, §4.5 e Figura 12, p. impressa 7 / PDF 8 | Discute penhasco artificial entre regiões e uma estratégia que considera ambas as fronteiras. | Oferece uma analogia para investigar interação entre lados do canal. Não demonstra que a causa ou a correção sejam iguais. |
| Implementação e página do colega | Evolução de sementes explícitas para reserva, canal sem propagação e atraso finito; comparação com mapa de probabilidades `P`. | Continuar essa linha, primeiro fortalecendo avaliação e tratamento das entradas. |

Fontes externas: [artigo-base](https://doi.org/10.1111/cgf.70389), [página do projeto](https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/). Os PDFs locais estão na pasta superior a esta cópia.

## O que sabemos e o que ainda falta

| Questão | Evidência observada | Limite da conclusão |
| --- | --- | --- |
| O crescimento dos casos publicados completou? | Reauditoria dos 135 casos: ranks são permutações de `0..n-1`, alturas finitas e todos os nós alcançam a borda por ranks decrescentes. Sem avisos de crescimento incompleto ou ativações forçadas nesses casos. | A base `8de54ec` permitia exportar após interrupção; há proteção local implementada, com integração completa ainda pendente. Os artefatos publicados não acionaram essa falha. Não há evidência de vazamento de memória associada a ela. |
| O canal D=2 controla melhor o perfil baixo? | Nas cinco sementes, erro médio normalizado: referência `0,0406`, D=2 `0,0230`. Entalhe bilateral: referência `0%`, D=2 `85,9%`. | Uma linha, um histograma e uma máscara; não prova superioridade geral. |
| O atraso tem efeito próprio? | D=0 e D=2 têm o mesmo erro de cotas; no perfil baixo, o entalhe passa de cerca de `0,4%` para `85,9%`. | D=2 foi escolhido durante exploração desses casos. Precisa de confirmação independente. |
| D=2 elimina precipícios? | A assimetria média das margens no perfil baixo cai de aproximadamente `0,146` em D=never para `0,023` em D=2. | Assimetria não é declividade. Duas margens igualmente íngremes podem ter assimetria zero. “Sem degrau” é uma interpretação mais forte que a medida permite. |
| O rio chega à saída? | Nos dez casos D=2 dos perfis baixo e terreno, linha contínua e sem subida rumo à foz. Em cada perfil, duas sementes terminam em nó de borda e três em nó interior adjacente à borda com passagem sem subida. Esse encaixe também ocorre na referência. | Definir se a saída aceita essa extensão de uma aresta e registrá-la no curso. Há trechos planos. Conectividade no grafo não demonstra escoamento no campo interpolado. |

## Três significados de “precipício”

1. **Margens íngremes nos dois lados:** impor leito baixo em faixa estreita pode exigir forte variação transversal. A implementação não limita explicitamente largura ou declividade. É uma questão de compatibilidade da entrada e de qualidade do relevo.
2. **Parede ou assimetria entre lados:** impedir o rio de propagar crescimento pode separar a evolução das margens. O atraso finito foi introduzido pelo colega para permitir a influência posterior. A queda da assimetria média apoia essa decisão, sem certificar todos os trechos.
3. **Patamares e degraus da representação:** as cotas nodais usam 12 classes; as isolinhas depois são interpoladas. Uma medida sobre o grafo e uma imagem reconstruída não representam exatamente o mesmo campo.

`scripts/metrics.py:119–125` mede diferenças de médias, não diferença de altura por distância. Médias assinadas também podem cancelar efeitos locais. Para investigar precipícios, registrar perfis transversais, distribuições e extremos de variação de altura por distância, além de assimetria. Sem escala vertical física definida, usar explicitamente cota normalizada por distância horizontal; não apresentar ângulos físicos ou um limiar universal de naturalidade.

## Ordem de continuidade

1. **P0 — execução e artefatos:** compilar e testar a integração do AppIso, incluindo falha de crescimento e verificação de PNG/SVG. O marcador atual verifica o fluxo e os CSVs, mas não o sucesso dos exportadores visuais.
2. **P1 — entrada, saída e representação:** formalizar a foz e eventual extensão explícita, escolhendo o mesmo receptor geométrico nos pares; registrar transformações e exportar o campo numérico reconstruído. Registrar também projeções, colapsos e correções de monotonicidade da entrada.
3. **P2 — forma:** localizar margens íngremes com medidas locais e perfis, usando escala comum e distinguindo malha de campo interpolado. Essa análise pode avançar sobre os dados existentes enquanto P0/P1 são implementados.
4. **P3 — confirmação:** outro traçado com D=2 fixado previamente e mapa P correspondente; mesmas sementes e condições equivalentes. Só escolher uma correção geométrica depois de identificar onde e por que a forma é indesejada.

Os critérios verificáveis e o contrato proposto estão no [ADR 0005](adr/0005-consolidar-canal-e-prioridades.md). A interface original e a bancada do rio são fluxos distintos; ver [interface e saídas](interface-e-saidas.md).

A [pesquisa de adaptação das margens](adaptacao-margens.md) e o [ADR 0006](adr/0006-adaptacao-local-das-margens.md) detalham a frente P2: fronteiras do código, literatura primária, compromisso entre atrasos existentes e operador opcional a avaliar. A hipótese é uma transição confinada ao corredor, com leito e exterior fixos. O adaptador ainda não foi implementado; histograma e conexão teriam de ser reavaliados após mudar cotas.

Critérios de validade vêm antes das médias de qualidade. A comparação só sustenta a alegação delimitada que suas medidas verificam. Um resultado suficientemente bom para a investigação pode mostrar ganho de controle acompanhado de limitações de forma, desde que isso seja explicitamente demonstrado e analisado.

## Entrega acadêmica proposta

Artigo e apresentação com problema delimitado, vínculo com §6.6, descrição do canal e do atraso, referência equivalente, casos/sementes, resultados por par, perfis transversais e limitações. Separar validade da geração, controle de cotas, forma das margens e conectividade; não resumir tudo em uma taxa única de sucesso. Registrar ambiente e comandos conforme [operacao.md](operacao.md).

Estado atualizado em 18/11: o usuário confirmou que só dispomos do enunciado, sem orientações verbais adicionais. Nesta cópia, acrescentamos mise, auditoria estrutural, medições locais de variação nas arestas e o bloqueio C++ de conversão após crescimento incompleto. Métricas recusam dados estruturalmente inválidos e marcadores de execução evitam aceitar arquivos antigos após tentativa fracassada. A suíte leve testa a proteção de ranks e os diagnósticos com casos pequenos. A compilação e integração do AppIso alterado ainda dependem de reativar o backend Qt/Docker, que permaneceu desligado nesta etapa. Exportação numérica da superfície, perfis perpendiculares e novo traçado de confirmação continuam pendentes. Veja [auditoria e medições locais](../artifacts/auditoria-2026-11-18/README.md).
