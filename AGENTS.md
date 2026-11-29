# Operação do projeto

O usuário autorizou em 21/11/2026 executar o [plano de trabalho contínuo](PLANO_DE_TRABALHO.md) inteiro, sequencialmente, com testes e revisão. Atualizar o andamento no plano e seguir as etapas e seus critérios, preservando o checkpoint. Não repetir a antiga espera por autorização; manter os limites de isolamento e recursos.

Esta é uma cópia local independente. Em 29/11/2026 o usuário autorizou publicar as duas branches; origin foi configurado para lucasrib421/Projeto-Pesquisa-CG-2026 e ambas foram publicadas. Leia [docs/rumo-atual.md](docs/rumo-atual.md) para o escopo vigente: consolidar e avaliar o canal manual implementado pela equipe. As propostas anteriores de roteamento automático nos ADRs 0001–0004 são exploratórias e não constituem o plano atual. Preservar main e o checkout `../Projeto-Pesquisa-CG-2026`. A autorização de 29/11 cobre publicação dessas branches; não implica merge, publicação do artigo ao professor ou alterações em outras frentes.

Estado em 24/11: escopo de geometria congelado até a entrega de 29/11; priorizar redação e revisão. E0–E5 executadas; protótipo E4 recusado e desligado. O usuário esclareceu que não há modelo específico, apenas perfil acadêmico: essa orientação substitui a espera anterior pelo template. Artigo de nove páginas compilado em duas colunas, fontes em paper/artigo.md e paper/artigo.tex, PDF em output/pdf/artigo.pdf, candidato à revisão da equipe. Leia docs/fechamento-2026-11-29.md e artifacts/entrega-2026-11-24/README.md. Não repetir bancadas sem alteração relevante.

Branch adicional entrega/mise-colega, worktree ../entrega-mise-local, commit cf8cd6b: base 8de54ec com mise/Docker, sem alterar geradores. Dois casos normais compilados/testados; não contém campo numérico nem os 40 testes/60 casos adicionais. O artigo usa a instrumentação desta branch de investigação; não atribuir as novas medições à branch enxuta. Nenhuma integração no checkout original foi feita; publicação das duas branches realizada em 29/11, conforme docs/publicacao-2026-11-29.md. Patch isolado está em delivery/mise-colega.patch.

As prioridades e critérios de conclusão estão no [ADR 0005](docs/adr/0005-consolidar-canal-e-prioridades.md). Para demonstrar a GUI, leia [interface e saídas](docs/interface-e-saidas.md): `Generation` chama o V3 original, não reaplica o CSV do rio; `--stay` mantém o experimento aberto, mas edições posteriores não atualizam automaticamente seus CSVs.

Para a frente das margens, leia [pesquisa e plano de adaptação](docs/adaptacao-margens.md) e [ADR 0006](docs/adr/0006-adaptacao-local-das-margens.md). O operador local está implementado como experimento desligado por padrão: W30 perdeu conectividade de grade e W60 foi recusado por ambiguidade. Não o ativar como correção validada. O campo numérico e os cortes já foram medidos. Não usar ranks como certificado das alturas adaptadas ou da superfície.

Leia [docs/operacao.md](docs/operacao.md) antes de compilar, rodar experimentos ou recalcular métricas. Use `mise tasks ls` e `mise run doctor`. O mise fixa Python e chama os scripts existentes; Docker/Qt continuam necessários para geração. Não inicie serviços automaticamente para uma tarefa de análise de CSVs.

Para planejar a rodada que entra no artigo e na apresentação, use o [protocolo experimental](docs/protocolo-experimental.md).

Abra a interface em uma sessão Linux com Qt e OpenGL disponíveis. Para gerar artefatos em lote no macOS com Docker ativo, use `bash scripts/project.sh docker setup` e depois rode os experimentos pelo mesmo ponto de entrada com o prefixo `docker`. Para inspecionar dados já gerados, use os comandos Python do lançador diretamente.

Use um diretório de saída próprio para ensaios pontuais. As baterias publicadas escrevem sob `results/` e os seus resumos incluem os casos que já estiverem na pasta do perfil. Registre modo, perfil, semente e ambiente ao reportar resultados. Distinga resultados recalculados de execuções novas do AppIso.

Após alterar geração ou validação, rode `mise run test`. A suíte leve compila o verificador C++ de ranks e testa os leitores/métricas com casos válidos e inválidos; não substitui compilar o AppIso e executar um caso de integração. `mise run validate` verifica integridade dos arquivos; seu código de saída não certifica a qualidade do curso ou a drenagem física. Leia os diagnósticos separados. Registre limitações de verificação quando Qt/Docker não estiverem disponíveis.
