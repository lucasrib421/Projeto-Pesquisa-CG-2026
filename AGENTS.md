# Operação do projeto

O usuário autorizou em 21/11/2026 executar o [plano de trabalho contínuo](PLANO_DE_TRABALHO.md) inteiro, sequencialmente, com testes e revisão. Atualizar o andamento no plano e seguir as etapas e seus critérios, preservando o checkpoint. Não repetir a antiga espera por autorização; manter os limites de isolamento e recursos.

Esta é uma cópia local independente, sem remotos Git. Leia [docs/rumo-atual.md](docs/rumo-atual.md) para o escopo vigente: consolidar e avaliar o canal manual implementado pela equipe. As propostas anteriores de roteamento automático nos ADRs 0001–0004 são exploratórias e não constituem o plano atual. Não configurar remotos, publicar ou alterar o checkout `../Projeto-Pesquisa-CG-2026` por consequência deste trabalho.

Estado em 21/11: E0–E5 executadas e verificadas; o protótipo E4 foi recusado e fica desligado. E6 tem relatório interno, figuras e conteúdo modular prontos, mas o artigo final depende do modelo LaTeX oficial solicitado ao usuário. Leia o checkpoint atualizado e artifacts/execucao-2026-11-21/README.md. Não repetir bancadas já aprovadas sem nova pergunta ou alteração relevante.

As prioridades e critérios de conclusão estão no [ADR 0005](docs/adr/0005-consolidar-canal-e-prioridades.md). Para demonstrar a GUI, leia [interface e saídas](docs/interface-e-saidas.md): `Generation` chama o V3 original, não reaplica o CSV do rio; `--stay` mantém o experimento aberto, mas edições posteriores não atualizam automaticamente seus CSVs.

Para a frente das margens, leia [pesquisa e plano de adaptação](docs/adaptacao-margens.md) e [ADR 0006](docs/adr/0006-adaptacao-local-das-margens.md). O operador local está implementado como experimento desligado por padrão: W30 perdeu conectividade de grade e W60 foi recusado por ambiguidade. Não o ativar como correção validada. O campo numérico e os cortes já foram medidos. Não usar ranks como certificado das alturas adaptadas ou da superfície.

Leia [docs/operacao.md](docs/operacao.md) antes de compilar, rodar experimentos ou recalcular métricas. Use `mise tasks ls` e `mise run doctor`. O mise fixa Python e chama os scripts existentes; Docker/Qt continuam necessários para geração. Não inicie serviços automaticamente para uma tarefa de análise de CSVs.

Para planejar a rodada que entra no artigo e na apresentação, use o [protocolo experimental](docs/protocolo-experimental.md).

Abra a interface em uma sessão Linux com Qt e OpenGL disponíveis. Para gerar artefatos em lote no macOS com Docker ativo, use `bash scripts/project.sh docker setup` e depois rode os experimentos pelo mesmo ponto de entrada com o prefixo `docker`. Para inspecionar dados já gerados, use os comandos Python do lançador diretamente.

Use um diretório de saída próprio para ensaios pontuais. As baterias publicadas escrevem sob `results/` e os seus resumos incluem os casos que já estiverem na pasta do perfil. Registre modo, perfil, semente e ambiente ao reportar resultados. Distinga resultados recalculados de execuções novas do AppIso.

Após alterar geração ou validação, rode `mise run test`. A suíte leve compila o verificador C++ de ranks e testa os leitores/métricas com casos válidos e inválidos; não substitui compilar o AppIso e executar um caso de integração. `mise run validate` verifica integridade dos arquivos; seu código de saída não certifica a qualidade do curso ou a drenagem física. Leia os diagnósticos separados. Registre limitações de verificação quando Qt/Docker não estiverem disponíveis.
