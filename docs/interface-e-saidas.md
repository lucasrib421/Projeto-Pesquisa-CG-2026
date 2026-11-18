# Interface, bancada e produtos de saída

Conferência por leitura de código em 18/11/2026. Não houve abertura da interface nesta revisão. A instalação atual deste Mac dispõe dos comandos de análise; Qt/OpenGL e o AppIso modificado ainda precisam ser compilados no backend de geração.

## Existe interface?

Sim. AppIso é um aplicativo desktop C++/Qt com visualização 3D/OpenGL e editor 2D de isolinhas. O arquivo `contours/AppIso/AppIso/UI/interface.ui` descreve os controles; o CMake chama `Qt6::uic` para gerar `uic_interface.h`; `MainWindow` monta a janela e acrescenta o widget de terreno. Não é a página HTML de resultados do projeto.

Na interface é possível carregar máscara, mapa P e imagem para obter histograma de cotas; ajustar domínio, partículas e número de classes; gerar isolinhas; visualizar o terreno em 3D; editar isolinhas; mover a câmera; exportar imagens e SVGs. O grafo é uma estrutura interna da síntese, não um editor interativo de caminhos.

O controle chamado **Noise** fornece o mapa `P` usado na escolha ponderada da frente de crescimento nesse pipeline. O tutorial o descreve como perturbação aditiva de altura, mas essa descrição não corresponde ao uso de `m_generation_noise` pelos geradores examinados. O histograma reutiliza uma distribuição de cotas da imagem de referência, não sua topografia ponto a ponto.

## O que é possível fazer na prática

| Ação | Fluxo existente | Limite para nosso experimento |
| --- | --- | --- |
| Experimentar outra forma de ilha/domínio | Carregar outra máscara, ajustar parâmetros e clicar `Generation`. | O botão usa o gerador original V3; não é a extensão do rio. |
| Inspecionar o terreno | Ver isolinhas em 2D e relevo em 3D; orbitar, aproximar ou olhar de cima. | A câmera muda a apresentação, não as cotas. Registrar câmera para comparar imagens. |
| Editar relevo | Desenhar isolinhas fechadas, suavizar, deformar, modelar declives e proteger regiões. | A edição cria outra versão; os CSVs exportados antes dela não passam a medir essa versão automaticamente. |
| Gerar o rio do colega | Executar `--experiment` com CSV de posições/cotas, modo e atraso. | Não há controles de CSV ou atraso no formulário gráfico atual. |
| Manter um experimento aberto | Acrescentar `--stay` em uma sessão gráfica Linux/WSL. | Clicar `Generation` depois gera pelo V3 original e não reaplica o rio CSV. |
| Exportar resultados | Isolinhas SVG, campo de alturas PNG, captura ou render 3D. | São produtos distintos; render PBR inclui erosão e não é apenas outra câmera do mesmo campo. |

## Por que a bancada parece gerar sempre “do mesmo lugar”?

`RunRiverExperiment` repõe entradas fixas: `Box2(500)`, `input/mask.png`, histograma de `rockies_zoom_breach.png` com 12 classes e aproximadamente 3 mil pontos. A referência usa `input/proba.png`; controle e variantes usam P uniforme. Os CSVs publicados seguem uma mesma linha.

- Mudar **semente** muda a realização da malha e o crescimento nesse cenário.
- Mudar **perfil do CSV** muda as cotas prescritas sobre a linha.
- Mudar **modo ou atraso** muda a interação entre leito e crescimento.
- Outra **localidade, máscara ou traçado** é um caso independente; as cinco sementes não substituem essa variação.

A interface original pode usar outras máscaras e histogramas. A bancada CLI atual sobrescreve suas próprias entradas, portanto editar os controles da interface não parametriza automaticamente `RunRiverExperiment`. Para confirmar outro caso, precisamos tornar esses insumos explícitos na bancada, com mapa P correspondente e registro dos parâmetros.

## Roteiro de uso e preservação da evidência

Para explorar o editor original em Linux/WSL com sessão gráfica e dependências:

```bash
APPISO_BACKEND=native mise run setup
mise run gui
```

Carregar máscara/P/histograma, gerar, inspecionar e exportar. Para uma demonstração inicial, usar a reconstrução interpolada e a câmera, sem edição ou erosão entre a medição e a captura.

Para inspecionar a extensão do colega nessa mesma sessão:

```bash
APPISO_BACKEND=native mise run experiment channel \
  experiments/river-fig11-perfil-baixo.csv \
  artifacts/demonstracao/channel-d2/seed-239 \
  --seed 239 --spread-delay 2 --stay
```

Guardar os artefatos e metadados dessa execução. Mover a câmera é adequado para inspecionar. Se editar isolinhas ou clicar `Generation`, tratar o resultado como outra versão. Para mudar o CSV/atraso com controle experimental, iniciar nova execução em outro destino.

No macOS, `mise run experiment` seleciona Docker com Xvfb: gera arquivos em uma tela virtual, sem janela interativa visível. O lançador recusa `--stay` nesse modo. `mise run gui` não converte automaticamente essa tela virtual em uma interface utilizável no Mac. Um acesso interativo ao Linux ou uma portabilidade gráfica nativa seria outra tarefa; não foi implementado aqui. [Operação e pré-requisitos](operacao.md).

## Como interpretar as saídas

| Produto | O que representa | Uso na pesquisa |
| --- | --- | --- |
| `nodes.csv`, `edges.csv` | Grafo, ranks, cotas nodais e mapeamento do curso. | Integridade, conectividade e métricas na malha. |
| `isos.svg` | Curvas de nível extraídas. | Forma do terreno e comparação geométrica. |
| `terrain.png` | Imagem do campo reconstruído por interpolação, em vista superior. | Inspeção visual; não é fotografia da câmera nem exportação numérica completa. |
| `proba.png` | Mapa P usado na geração. | Conferir a entrada probabilística. |
| Captura/render 3D | Aparência do relevo sob câmera e apresentação escolhidas. | Comunicar a forma; guardar câmera e escala para comparar. |
| `run_info.txt`, `run.log`, `run_status.txt` | Parâmetros, tempos, mensagens e estado da tentativa. | Rastreabilidade. `complete` ainda não certifica os arquivos visuais. |

O PNG padrão usa normalização pelo intervalo de cada campo e inversão vertical na gravação. A interpolação exportada usa `IsoView::ViewRect()`, enquanto a resolução é calculada com a caixa de geração. É preciso conferir e registrar essas caixas, orientação e escala antes de sobrepor o rio ou comparar brilho entre imagens. A exportação numérica do campo é uma pendência específica do [ADR 0005](adr/0005-consolidar-canal-e-prioridades.md).

`Export PBR` interpola e aplica erosão MSE antes de renderizar. Para que uma imagem represente o caso medido nos CSVs, não assumir que essa saída mantém suas cotas. A [auditoria local](../artifacts/auditoria-2026-11-18/README.md) atual mede os dados nodais, não o resultado erodido.

## Fontes conferidas no código

- [Formulário Qt](../contours/AppIso/AppIso/UI/interface.ui), [montagem e conexões da janela](../contours/AppIso/AppIso/Source/main-window.cpp), [compilação da interface](../contours/AppIso/AppIso/CMakeLists.txt).
- [Opções de linha de comando e --stay](../contours/AppIso/AppIso/Source/main.cpp), [bancada e exportações do rio](../contours/AppIso/AppIso/Source/river-experiment.cpp).
- [Geradores, reconstrução e exportadores](../contours/AppIso/AppIso/Source/main-window-app.cpp), [normalização da imagem](../contours/AppIso/AppIso/LibCore/Source/scalarfield2.cpp).
- [Tutorial existente](../contours/TUTORIAL.md), com a ressalva sobre o controle Noise descrita acima.
