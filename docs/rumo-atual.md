# Rumo da investigação do canal manual

Revisão local de 18/11/2026. Este documento fixa o foco da investigação nesta cópia; não representa aprovação do professor nem alteração publicada pela equipe.

## Checkpoint atual — fechamento de 24/11/2026

Congeladas novas intervenções de geometria para priorizar a entrega de 29/11. O protótipo de margens permanece recusado, mas instrumentação e correções continuam válidas. O usuário esclareceu que não há modelo específico: foi adotada diagramação acadêmica local, em duas colunas. Artigo compilado com nove páginas e revisão visual, ainda candidato à revisão da equipe. Fontes em [paper/artigo.md](../paper/artigo.md); compilação via `mise run artigo`. A antiga espera pelo modelo não se aplica mais. A publicação foi posteriormente autorizada e executada em 29/11; ver [registro](publicacao-2026-11-29.md).

Criada branch `entrega/mise-colega` sobre `8de54ec`, em worktree independente `../entrega-mise-local`: mise/Docker e ajustes de build, sem mudanças nos geradores. Compilada e conferida em dois casos normais. Essa branch não produz as métricas de superfície; preservar a investigação para reproduzir os dados do artigo. [Fechamento e versões](fechamento-2026-11-29.md), [entregas](../artifacts/entrega-2026-11-24/README.md).

## Histórico — execução de 21/11/2026

O usuário autorizou executar o plano inteiro, serialmente. E0–E5 foram executadas: integração e falhas reais, campo numérico/PNG, contrato de curso/foz, 40 casos exploratórios, piloto opcional recusado e 20 casos de confirmação. A rodada terminou com 40 regressões leves e uma reprodução rápida final aprovada. O [registro de execução](../artifacts/execucao-2026-11-21/README.md) concentra evidências e comandos.

O protótipo E4 é código experimental desligado: W30 preservou leito/exterior e suavizou, mas introduziu1.622 células sem conexão no teste de grade; W60 foi recusado por sobreposição. Não foi incorporado como solução aprovada. D1/D2 reproduziram o compromisso de entalhe/desnível na nova linha; nenhum percurso de campo passou no teste estrito de não ascensão.

E6: conteúdo Markdown/LaTeX, bibliografia, figuras e relatório interno de oito páginas prontos para revisão. O modelo oficial não está nos arquivos recebidos e não há URL no enunciado; foi solicitado ao usuário. Não substituir esse modelo nem declarar o artigo final concluído. Próxima ação externa: receber modelo e adaptar/compilar/revisar o artigo. Revisão da equipe e publicação permanecem pendentes; nenhum push ou alteração no checkout anterior.

## Histórico do checkpoint de planejamento (18/11)

O [plano de trabalho contínuo](../PLANO_DE_TRABALHO.md) consolida entregas, critérios e modo de execução. Está pronto para revisão e aguarda comando do usuário; a preparação desse plano não iniciou P0.

**Próxima entrega: fechar P0, com geração e exportação verificadas de ponta a ponta.** Revisão consultiva independente em 18/11 confirmou esse recorte. Não iniciar o adaptador de margens nem ampliar a bancada antes de concluir essa entrega.

Contexto que precisa acompanhar a continuidade:

- A contribuição vigente é o CSV de percurso/cotas e a propagação atrasada do colega, dentro do AppIso. Continuar essa implementação. Physarum, busca automática, afluentes e novo editor gráfico permanecem fora desta etapa.
- Esta cópia é independente e não tem remotos; branch `docs/viabilidade-curso-dagua`. Não transferir alterações ao checkout anterior ou publicar por consequência deste trabalho.
- O professor só forneceu o enunciado conhecido, sem orientação verbal adicional. Superar o artigo não é obrigatório. O vínculo com o artigo é a autoria de rios com cotas explícitas, §6.6.
- Há 135 casos publicados auditados e um estudo de 70 casos reaproveitados dessas bancadas. **Não são 205 execuções novas.** Esses resultados não certificam drenagem física na superfície reconstruída.
- Há 17 testes leves aprovados, incluindo o verificador C++ de ranks. O AppIso com a proteção local ainda não foi compilado/exercitado nesta cópia. A validação anterior em Docker no Mac não testa automaticamente esses novos commits C++.
- D=1 e D=2 têm compromisso exploratório entre entalhe e variação local. O adaptador de margens não está implementado; não há evidência para chamá-lo de solução concluída.
- Ambiente conferido por `mise run doctor`: Mac arm64, Python 3.12.13, CMake nativo ausente, daemon Docker indisponível e esta cópia sem AppIso compilado. O diagnóstico não iniciou serviços.
- Marcos de implementação: `5c31620` (operação/mise), `59a4fae` (guarda e auditoria), `1f817f4` (estudo dos atrasos); pesquisa/plano em `c726dde`. Use `git log` e `git status` para conferir o estado atual.

### Entrega imediata e critérios de conclusão

1. Compilar o AppIso local com paralelismo 2, registrando ambiente e revisão. Executar só `baseline` e `channel D=2`, perfil baixo, semente 239, em destinos próprios sob `artifacts/`. Não repetir as 135 execuções para essa integração.
2. Confirmar que CSVs e PNG/SVG são novos, legíveis e pertencem à mesma tentativa. O marcador `complete` só deve ser aceito depois dessas verificações; hoje as chamadas visuais não propagam essa confirmação.
3. Testar crescimento realmente bloqueado usando `IsoVectoGenerationRiver`, sem injetar ranks inválidos. Fixture proposta: malha pequena com interior profundo; reservar como sementes de rank-alvo 0 todos os nós interiores adjacentes à borda, em `Channel` com atraso -1. Esse anel não propaga; a fixture deve confirmar previamente que existem nós além dele. A geração deve devolver `false`. É um caso artificial de regressão da classe, não um novo curso de referência.
4. Verificar que o caminho de experimento interrompe antes da conversão/exportação quando o crescimento falha. Testar também falha de gravação visual e nova tentativa fracassada em um destino que contém artefatos antigos.
5. Guardar um relatório de integração com comandos, códigos de saída, verificações e limitações. Não marcar P0 concluído sem compilação e execuções reais. Se a infraestrutura impedir a rodada, registrar exatamente a etapa não executada.

Formato de relatório, fixture e diretórios são decisões técnicas que podem avançar sem novos requisitos do usuário. Tolerância da foz, largura de corredor e limite de precipício não bloqueiam P0; não inventá-los para concluir essa etapa.

**Entrega seguinte, após P0:** exportar numericamente o mesmo `HeightField` usado no PNG, com transformação espacial e escala, e conferir uma rampa nos dois eixos. Só então medir os cortes D=1/D=2 e decidir se a adaptação local é necessária. Fontes, pontos de intervenção e critérios permanecem no [plano de margens](adaptacao-margens.md), sem reabrir a pesquisa geral.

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
