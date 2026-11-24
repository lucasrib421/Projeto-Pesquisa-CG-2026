# Plano de trabalho contínuo — canal e adaptação do terreno

**Estado em 24/11: E0–E5 executadas; E4 negativo. E6: artigo candidato de nove páginas compilado e revisado visualmente, pendente da revisão da equipe. Usuário esclareceu que não há modelo específico; congeladas novas alterações de geometria.**

Elaborado em 18/11/2026, a partir do checkpoint `0e1ee93`, dos ADRs 0005/0006 e da revisão consultiva já realizada. Este documento organiza a execução; não autoriza iniciar a implementação durante a solicitação de planejamento.

## 1. Resultado que vamos buscar

Entregar uma investigação reproduzível sobre o canal manual implementado pelo colega: demonstrar o controle das cotas e da forma do canal, verificar sua conexão à saída e avaliar a necessidade de adaptar as margens. Produzir código, testes, dados numéricos, imagens comparáveis e material para o trabalho acadêmico.

O resultado pode ser um compromisso bem demonstrado entre entalhe e forma das margens, ou uma limitação/resultado negativo bem analisado. Não assumir superioridade geral, ganho de tempo, ausência de precipícios ou drenagem física sem verificação correspondente.

## 2. Contexto de partida em 18/11 (histórico)

O quadro abaixo registra o ponto de partida do plano. Para o estado após a execução, consulte a seção 7 e [o relatório consolidado](artifacts/execucao-2026-11-21/README.md).

| Assunto | Estado conhecido |
| --- | --- |
| Autoria | O artigo e o sistema-base são de outro grupo. O colega acrescentou o rio prescrito por CSV/cotas e o atraso da propagação. Nosso trabalho continua essa contribuição. |
| Funcionamento | O método já usa grafo. O percurso é definido antes; leito e margens surgem durante o crescimento. Ranks viram cotas pelo histograma, depois isolinhas e campo reconstruído. |
| Evidência disponível | 135 casos publicados auditados; estudo de 70 casos reaproveitados dessas bancadas; 17 testes leves aprovados na última rodada. Não somar os estudos como execuções novas. |
| Limite atual | A proteção C++ local ainda não foi compilada/exercitada no AppIso completo desta cópia. As imagens ainda não têm confirmação completa de exportação. O adaptador de margens não existe. |
| Compromisso observado | D=1 e D=2 mantêm erro semelhante de cota do leito, mas diferem em entalhe e variação das margens. É evidência exploratória nodal, não confirmação no campo final. |
| Professor e artigo | Só dispomos do enunciado conhecido; superar o artigo não é obrigatório. A §6.6 do artigo propõe rios desenhados com cotas explícitas como trabalho futuro. |
| Ambiente | Na última conferência: Mac arm64, Python 3.12.13 pelo mise, Docker desligado, CMake nativo ausente e esta cópia sem AppIso compilado. Reavaliar ao iniciar execução. |
| Isolamento | Trabalhar em `investigacao-canal-local`, branch `docs/viabilidade-curso-dagua`, sem remotos. Preservar o checkout anterior e os resultados de referência. |

Base documental: [rumo e checkpoint](docs/rumo-atual.md), [operação](docs/operacao.md), [prioridades](docs/adr/0005-consolidar-canal-e-prioridades.md), [pesquisa das margens](docs/adaptacao-margens.md) e [interface/saídas](docs/interface-e-saidas.md). A pesquisa existente será reutilizada; novas buscas só devem resolver uma dúvida específica ainda aberta.

## 3. Sequência de entregas

| Etapa | Entrega | Depende de | Estado inicial |
| --- | --- | --- | --- |
| E0 | Execução completa e exportação confiáveis | Comando para iniciar | Aguardando execução |
| E1 | Campo numérico reconstruído e imagens rastreáveis | E0 | Pendente |
| E2 | Contrato verificável de entrada, curso e saída | E1 para verificação no campo | Pendente |
| E3 | Diagnóstico da forma e escolha experimental fundamentada | E1 e E2 | Pendente |
| E4 | Adaptador local opcional, se justificado | E3 | Condicional |
| E5 | Confirmação em outro traçado | E3; E4 se adotado | Pendente |
| E6 | Pacote acadêmico e demonstração reproduzível | Evidências anteriores | Pendente |

A execução avança entre etapas quando seus critérios forem satisfeitos. Uma tarefa falha deve ser corrigida ou registrada como impedimento antes de utilizar sua saída como evidência. Não marcar etapas concluídas apenas porque houve commit ou exportação de imagem.

### E0 — fechar a integração do sistema existente

**Trabalho:** conferir ambiente e Git; compilar o AppIso com paralelismo 2; corrigir a propagação de falhas dos artefatos; rodar `baseline` e `channel D=2`, perfil baixo, semente 239, em destinos próprios.

**Código principal:** [bancada](contours/AppIso/AppIso/Source/river-experiment.cpp), [gerador do canal](contours/AppIso/AppIso/Source/river-generation.cpp), [exportadores](contours/AppIso/AppIso/Source/main-window-app.cpp), [testes](tests/test_validation.py) e lançadores em `scripts/`.

**Testes de conclusão:**

- AppIso compila e os dois casos normais produzem CSVs completos, PNG decodificável e SVG válido da tentativa atual.
- A classe real do gerador é testada com crescimento bloqueado: sementes em um anel interior adjacente à borda, sem propagação, com nós além do anel. A fixture verifica essas precondições e exige retorno de falha.
- O experimento não converte/exporta como sucesso uma geração incompleta.
- Falha de gravação visual e tentativa fracassada em destino com arquivos antigos não recebem `complete` nem são aceitas pela análise como resultados novos.

**Entrega verificável:** relatório curto de integração com revisão, ambiente, comandos, códigos de saída e verificações dos artefatos, sob `artifacts/`. Não repetir toda a matriz de 135 casos nesta etapa.

Conferir posições, arestas, ranks e cotas com a referência adequada, registrando diferenças de ambiente/arquitetura. Não usar apenas igualdade de hash do PNG como teste de preservação do método.

### E1 — medir o mesmo terreno que produz a imagem

**Trabalho:** exportar numericamente o mesmo objeto `HeightField` usado pelo PNG interpolado; registrar índices, XY, cotas, caixa, resolução, orientação, escala vertical e codificação da imagem. Conferir enquadramento e normalização separadamente da câmera da GUI.

**Ponto de implementação:** reconstrução em `ExportIsosInterpolate`, antes de normalizar/inverter a imagem. Preservar o funcionamento padrão do editor e a geração dos autores.

**Critério de conclusão:** uma rampa que varie nos dois eixos comprova a correspondência entre coordenadas, valores e pixels; grafo, campo e imagem de cada caso têm identificação inequívoca. Metadados permitem reproduzir a transformação, sem inferir cotas apenas do brilho de um PNG.

**Entrega verificável:** exportador, teste de orientação/escala e um caso real com campo numérico e imagem correspondentes.

### E2 — definir o que significa entregar o curso até a saída

**Trabalho:** validar CSV numérico, ordem foz–nascente, cotas admissíveis, projeção na malha, pontos colapsados e continuidade. Registrar qualquer correção da entrada. Formalizar término direto na borda ou extensão explícita e limitada por uma aresta existente.

O receptor é escolhido geometricamente uma vez por realização e reutilizado nos métodos comparados. Registrar distâncias; declarar antes da rodada a tolerância de projeção/extensão, em relação à resolução. Uma entrada incompatível não será corrigida silenciosamente.

**Critério de conclusão:** casos com foz direta, extensão válida, desconexão, subida e patamar são distinguidos. Verificações usam as alturas efetivas do grafo e do campo, separadamente. Conectividade em patamares não é apresentada como prova hidráulica.

**Entrega verificável:** contrato de entrada/saída, verificadores com casos adversos e diagnóstico explícito dos casos de referência. O escopo continua sendo um curso prescrito, não uma rede de afluentes ou delimitação completa de bacia.

### E3 — decidir com evidência como tratar as margens

**Trabalho:** comparar D=1 e D=2 no campo reconstruído, começando pela semente 239; ampliar às cinco sementes e ao perfil terreno após verificar o fluxo. Reusar referência, controle e atrasos existentes quando forem comparáveis.

**Medidas:** erro do leito, entalhe bilateral, cortes perpendiculares identificados por estação/lado, distribuições e extremos de variação de altura por distância, patamares, conexão à saída e custo das etapas. Manter apresentação na mesma escala. Amostra fora da máscara ou ambígua não conta como sucesso.

**Critério de conclusão:** localizar os desníveis que motivam a intervenção e explicar o compromisso observado. Assimetria média baixa não aprova margens suaves. Não inventar um limite universal de precipício sem escala vertical física.

**Decisão de passagem:** se os controles existentes oferecem um resultado defensável, seguir para E5. Se houver artefato identificado que justifique controle espacial adicional, formular a hipótese e os parâmetros de E4 antes de medir o ganho. Se a preferência entre resultados permanecer indeterminada, apresentar o compromisso sem escolher um ótimo arbitrário.

**Entrega verificável:** relatório comparativo com casos individuais, cortes e recomendação justificada de manter o método ou testar o adaptador.

### E4 — adaptar localmente as margens, se necessário

**Trabalho:** prototipar um operador separado, desligado por padrão, entre ranks→cotas e extração das isolinhas. Fixar o percurso e as cotas quantizadas do leito; limitar a alteração ao corredor declarado. Reutilizar extração e reconstrução existentes.

**Restrições:** corredor estreito, leito profundo e baixa inclinação podem ser incompatíveis. Reportar incompatibilidade/ambiguidade. Não mover o rio, elevar seu leito ou ampliar indefinidamente o alcance para esconder uma falha. A alteração pode mudar o histograma e desfazer relações entre rank e altura; isso precisa ser medido e declarado.

**Testes de conclusão:**

- Desligado, o operador preserva os resultados anteriores no mesmo ambiente.
- Ligado, mantém os nós e cotas do leito dentro da tolerância numérica previamente definida; exterior do corredor permanece inalterado.
- Reavalia conexão, subidas e nós que se tornem inalcançáveis nas cotas novas e no campo final.
- Exercita margens simétricas altas, faixa insuficiente, uma margem abaixo do leito, meandro com faixas sobrepostas e encontro com a costa.
- Quantifica qualidade, diferença no histograma, alteração espacial e tempo adicional; guarda estados original/adaptado separados.

**Entrega verificável:** protótipo, testes e relatório do compromisso obtido. Um resultado negativo documentado também encerra o ensaio. Uma troca de solver, reconstrução global ou trajetória do rio excede esta etapa e exige revisão do escopo antes de ser executada.

### E5 — confirmar fora do caso que orientou a escolha

**Trabalho:** parametrizar os insumos necessários da bancada; definir outro traçado e mapa P correspondente, inicialmente na mesma máscara. Fixar configuração antes de gerar. Comparar referência e proposta nas mesmas sementes, registrando largura/intensidade do guia e condições de geração.

**Critério de conclusão:** resultados por par, inclusive falhas e perdas, com parâmetros e critérios declarados antes da rodada. Cinco sementes de uma linha não são tratadas como cinco traçados diferentes. Não ajustar os parâmetros a cada caso de confirmação para preservar a conclusão desejada.

**Entrega verificável:** caso independente, comandos, artefatos e relatório que delimite a generalização sustentada.

### E6 — consolidar a entrega acadêmica

**Trabalho:** preparar metodologia, tabela de diferenças em relação aos autores e ao colega, resultados visuais/numéricos, limitações, uso de IA e roteiro curto de demonstração. Organizar entradas, comandos e artefatos que sustentam o texto. Preparar artigo de 8–12 páginas, com PDF, fontes `.tex`/`.bib` e figuras. A previsão inicial de usar modelo específico foi substituída pelo esclarecimento do usuário em 24/11: adotar perfil acadêmico sem modelo obrigatório específico.

**Critério de conclusão:** uma pessoa consegue reproduzir um caso curto e relacionar cada figura/conclusão aos dados e à revisão do código. A demonstração distingue editor original, experimento do rio e etapas de reconstrução. Não usar edição manual ou erosão PBR como se fossem a mesma versão medida nos CSVs.

**Entrega verificável:** pacote local para revisão, com fontes do texto acadêmico, figuras, referências, relatórios e roteiro. Publicação, push e apresentação ao professor não estão incluídos na execução local deste plano.

## 4. Como vou conduzir o trabalho após seu comando

- Seguir a sequência, realizando implementação, testes e documentação juntos. Evitar encerrar uma etapa em uma proposta quando a implementação e a verificação estiverem autorizadas e viáveis.
- Resolver autonomamente detalhes reversíveis dentro do escopo: nomes de funções, formato de relatório, fixtures e organização das saídas. Solicitar esclarecimento só quando faltar um requisito material ou a solução exigir mudar o escopo acordado.
- Usar agentes quando houver autorização aplicável e uma questão independente de consultoria/revisão; fornecer o checkpoint e uma tarefa delimitada. A responsabilidade de integrar, testar e explicar permanece comigo.
- Fazer commits locais coerentes por entrega e registrar resultados/limites. Não configurar remotos, publicar ou alterar o checkout anterior. Preservar alterações do usuário que apareçam durante o trabalho.
- Informar descobertas relevantes e, ao concluir uma etapa, resumir o que mudou, como foi verificado, o que falta e qual é a próxima ação. Não exigir nova confirmação para cada etapa já autorizada.
- Manter o contexto no checkpoint e atualizar a tabela de andamento abaixo. Nas retomadas, ler este plano, o checkpoint e somente os documentos necessários à etapa atual.

## 5. Recursos, impedimentos e pontos de revisão

Análise de CSVs e documentação não iniciam Docker. Etapas de geração exigem backend ativo; após autorização da execução, conferir a máquina e usar apenas a frente deste projeto, com um caso por vez, contêiner efêmero e compilação inicialmente limitada a dois processos. Não iniciar serviços alheios nem encerrar aplicações/contêineres do usuário por suposição. Não repetir matrizes completas sem uma pergunta experimental que justifique o custo.

Falhas obrigatórias interrompem a interpretação daquele resultado. Investigar e corrigir dentro do escopo; se depender de uma condição externa que não possa ser resolvida, registrar o comando, erro, etapa não verificada e a informação/intervenção necessária. Não declarar conclusão baseada apenas nos testes leves quando a integração real estiver pendente.

Os pontos de revisão científica são E3, a avaliação de E4 e a confirmação E5. Eles produzem resultados concretos para avaliação. Se o usuário autorizar o plano integral, decisões que caibam nos critérios acima podem avançar; mudanças de trajetória, objetivos ou método principal são apresentadas como alteração de escopo.

## 6. Como iniciar depois da revisão

Comando para começar apenas pela primeira entrega:

> Execute a etapa E0 do PLANO_DE_TRABALHO.md e entregue o relatório de integração.

Comando para autorizar a sequência inteira, incluindo a etapa condicional conforme seus critérios:

> Execute o PLANO_DE_TRABALHO.md em sequência, preserve os limites documentados e mantenha o checkpoint atualizado.

O usuário deu o comando de execução integral em 21/11/2026. Não há automação periódica: as etapas são conduzidas nesta frente de trabalho, uma por vez.

## 7. Registro de andamento

| Etapa | Situação | Evidência/commit | Próxima ação |
| --- | --- | --- | --- |
| Planejamento | Pronto para revisão | Este documento; base de contexto `0e1ee93` | Revisão e comando do usuário |
| E0 | Concluída em 21/11 | [Relatório](artifacts/execucao-2026-11-21/e0/README.md) | Integração e falhas verificadas |
| E1 | Concluída em 21/11 | [Campo numérico](artifacts/execucao-2026-11-21/e1/README.md) | Rampa e dois casos verificados |
| E2 | Concluída em 21/11 | [Contrato](artifacts/execucao-2026-11-21/e2/README.md) | Verificador distingue falhas do campo |
| E3 | Concluída em 21/11 | [40 campos e diagnóstico](artifacts/execucao-2026-11-21/e3/README.md) | Compromisso e critérios E4 registrados |
| E4 | Executada; candidatos não aprovados | [Piloto e QA](artifacts/execucao-2026-11-21/e4/README.md) | Manter desligado; confirmar D1/D2 |
| E5 | Concluída em 21/11 | [Confirmação](artifacts/execucao-2026-11-21/e5/README.md) | Tendência replicada; limites preservados |
| E6 | Candidato acadêmico de nove páginas pronto em 24/11 | [Redação, camada mise e QA](artifacts/entrega-2026-11-24/README.md) | Revisão da equipe e preparação do envio |
