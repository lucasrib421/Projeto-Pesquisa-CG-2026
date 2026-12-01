# Como operar o AppIso e os experimentos

Atualização de 24/11: `mise run artigo` compila o manuscrito acadêmico em `output/pdf/artigo.pdf`, usando Pandoc 3.9.0.2 e Tectonic 0.17.0 disponíveis no host. Não inicia Docker. O mise é o ponto de entrada; esses dois binários externos devem estar instalados para compilar o artigo. A tarefa verifica presença, registra versões e confere a tabela contra os relatórios. O esclarecimento do usuário dispensou modelo específico; o candidato usa formato acadêmico local. `mise run report` continua sendo a geração do relatório técnico histórico, não o artigo. Leia [fechamento](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/docs/fechamento-2026-11-29.md).

O ponto de entrada desta cópia independente é `mise run <tarefa>`. O [mise.toml](../mise.toml) fixa Python 3.12.13 e chama os scripts existentes. A configuração foi verificada com mise 2026.6.1; a sintaxe segue a [documentação oficial de tarefas](https://mise.jdx.dev/tasks/toml-tasks.html). Os comandos Bash continuam disponíveis como alternativa. Os caminhos relativos são interpretados a partir da raiz do projeto, inclusive ao chamar mise de uma subpasta.

## Toolchain e comandos padronizados

No primeiro uso: `mise trust` nesta pasta e `mise install`. O Python já está instalado neste computador. O mise não instala nem inicia Docker Desktop, drivers gráficos ou uma sessão Linux. No macOS, as tarefas de geração selecionam Docker; no Linux/WSL selecionam o ambiente nativo. Use `APPISO_BACKEND=docker` ou `APPISO_BACKEND=native` para escolher explicitamente. Windows usa WSL com Bash. A interface gráfica continua dependente de Linux/WSL com Qt/OpenGL; `mise run gui` é sempre nativo.

```bash
mise tasks ls
mise run doctor
mise run test
mise run validate results/experiment-river results/experiment-delay
mise run bank-slopes results/experiment-delay/perfil-baixo/channel-d2
mise run study-banks --out artifacts/estudo-margens-2026-11-18

# Geração: exige o backend ativo e compilado; não é necessária para analisar CSVs.
mise run setup
mise run experiment channel experiments/river-fig11-perfil-baixo.csv \
  artifacts/novo-caso/channel-d2/seed-239 --seed 239 --spread-delay 2
```

`setup` compila, `experiment` gera um caso, `fig11`, `river` e `delay` chamam as bancadas existentes, `metrics`, `compare` e `site` processam resultados. `river`, `delay`, `fig11`, `metrics` e `site` mantêm os destinos e regravações descritos abaixo. O mise fixa `QT_HASH_SEED=0` e paralelismo de compilação 2 para reduzir pressão de memória. Python no host é controlado pelo mise; Qt, compilador e bibliotecas de geração são os do Linux ou da receita Docker. Isso padroniza os comandos e o Python, sem prometer imagens idênticas entre arquiteturas ou uma imagem Docker imutável.

### Verificação e diagnóstico

`mise run test` executa testes de regressão em dados pequenos e compila o verificador de ranks com o compilador C++ disponível, sem Qt ou tela. Sem compilador, esse teste é explicitamente marcado como ignorado; os demais ainda rodam. Essa suíte não exercita o crescimento completo nem a reconstrução Qt/OpenGL.

`validate` aceita um caso ou árvores de resultados. Emite JSON na saída padrão; não regrava os casos. Retorna 1 para arquivos malformados, ranks incompletos, valores não finitos e tentativas marcadas como interrompidas; retorna 2 se não encontrar casos. `generation_valid` indica apenas integridade estrutural. A alcançabilidade por rank, as lacunas, as subidas, os patamares e a posição da foz são campos separados; um retorno 0 não significa que todos esses critérios passaram ou que existe escoamento físico. As exportações históricas sem marcador são aceitas como dados legados sujeitos às mesmas checagens estruturais.

No C++ local, o experimento verifica ranks antes de convertê-los em cotas. `run_status.txt` marca a tentativa como `running`, `invalid` ou `complete`. Isso impede que a análise aceite arquivos antigos deixados por uma tentativa nova que falhou no mesmo destino. Falhas de gravação dos CSVs também propagam erro. A rotina também decodifica os PNGs e valida o SVG antes de complete. Isso verifica integridade dos arquivos, não a qualidade visual ou a drenagem do curso.

`bank-slopes` mede `abs(Δcota)/distância XY` nas arestas entre leito e vizinhos fora do rio. Informa mediana, p95 interpolado, máximo e a aresta extrema por execução. As arestas podem ser oblíquas ao rio; isso ainda não é um perfil transversal perpendicular nem uma medida do campo reconstruído. As unidades são cotas normalizadas por unidade XY, não ângulos físicos. Os dados publicados permitem medir esse compromisso sem gerar terreno novamente. Consulte [a auditoria local](../artifacts/auditoria-2026-11-18/README.md).

`study-banks --out DIR` compara referência, controle e todos os atrasos publicados dos perfis baixo/terreno, nas cinco sementes. Confere compatibilidade dos pares, calcula medidas de leito/entalhe/variação local e grava README/JSON somente sob `artifacts/`. Não altera os casos ou resumos de referência. Consulte [o estudo](../artifacts/estudo-margens-2026-11-18/README.md) e o [plano de adaptação](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/docs/adaptacao-margens.md).

| Uso | Onde rodar | Comandos |
| --- | --- | --- |
| Editar ou inspecionar um terreno em 3D | Linux ou WSL2 com sessão gráfica, Qt 6 e OpenGL compatível | `bash scripts/project.sh setup` e `bash scripts/project.sh gui` |
| Gerar figuras e experimentos em lote | Sessão gráfica Linux/WSL2, ou Docker com tela virtual Xvfb e OpenGL via Mesa | `fig11`, `river`, `delay` e `experiment`, com o prefixo `docker` para o contêiner |
| Recalcular métricas ou preparar a página | Qualquer ambiente com Bash e Python 3.9 ou superior | `metrics`, `compare` e `site` |

## Interface e modo em lote

Consulte [interface e saídas](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/docs/interface-e-saidas.md) para as ações práticas e as diferenças entre editor original e bancada do rio. O botão `Generation` usa V3 e não reaplica o CSV, mesmo em uma janela aberta com `--stay`. O [ADR 0005](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/docs/adr/0005-consolidar-canal-e-prioridades.md) define a prioridade de validar imagens e suas transformações; a checagem atual exige PNG decodificável e SVG válido da mesma tentativa; `complete` não certifica qualidade ou drenagem.

O AppIso usa o mesmo executável nos dois modos. Sem argumentos de experimento, ele abre o editor Qt. Use esse modo para explorar máscaras, histogramas, isolinhas e a visualização 3D. O [tutorial do AppIso](../contours/TUTORIAL.md) descreve os controles. O comando `experiment` aceita `--stay` para manter a janela aberta depois de gerar um caso.

Em lote, `--figure 11` chama a rotina que reproduz a figura dos autores. `--experiment` chama a bancada dos rios com modo, CSV, semente, atraso e destino. O programa encerra depois de exportar os arquivos. O lote ainda cria uma janela e um contexto OpenGL antes de iniciar a geração. No contêiner, a janela usa uma tela virtual.

Para compilar no Ubuntu ou WSL2, veja as [dependências do ambiente nativo](../README.md#dependências). Mantenha `QT_HASH_SEED=0` nas comparações reproduzíveis. O script nativo seleciona o backend Qt `xcb` por padrão e configura `GALLIUM_DRIVER=d3d12` quando detecta a GPU do WSL. Os tempos de execução devem registrar qual ambiente e renderer foram usados.

## Execução em contêiner

Com o Docker ativo e o repositório acessível ao daemon Docker local, compile uma vez por checkout e repita após alterar C++ ou Qt:

```bash
bash scripts/project.sh docker setup
```

A imagem usa Ubuntu 26.04, Qt 6, Mesa e Xvfb. A compilação do contêiner fica em `build-container/` e a compilação nativa fica em `build/`. O contêiner grava arquivos no checkout usando o UID e GID do usuário. Para diminuir o paralelismo de compilação, use `CMAKE_BUILD_PARALLEL_LEVEL=2 bash scripts/project.sh docker setup`.

Para gerar um único terreno do perfil baixo com atraso 2, gravando em um destino próprio:

```bash
bash scripts/project.sh docker experiment channel \
  experiments/river-fig11-perfil-baixo.csv \
  build-container/validacao/channel-d2/seed-239 \
  --seed 239 --spread-delay 2
```

Dentro do contêiner, use caminhos relativos à raiz do repositório para as entradas e saídas. A tela virtual serve para geração em lote. Use a sessão Linux/WSL2 para interagir com a interface.

Na validação em Docker Desktop no Mac com Apple Silicon, o caso `D=2` da semente 239 reproduziu as arestas, os ranks e as cotas do grafo publicado. Houve diferenças de até 0,0001 m nas coordenadas exportadas e diferenças no PNG interpolado. Para comparar tempos, imagens ou exigir igualdade exata entre execuções, use a mesma arquitetura e o mesmo ambiente nos dois lados da comparação.

## Experimentos publicados e análise

Da raiz do repositório, os comandos abaixo executam as baterias nas pastas padrão. Acrescente `docker` antes do nome do comando para usar o ambiente em contêiner.

```bash
bash scripts/project.sh fig11
bash scripts/project.sh river
bash scripts/project.sh delay
```

- `fig11` reproduz a referência dos autores em `results/baseline/fig11/`.
- `river` compara a referência, o controle e as variantes da proposta com três perfis de cotas nas sementes 239–243. Escreve em `results/experiment-river/`. Para selecionar casos, use `PROFILES`, `MODES` e os números de semente como argumentos.
- `delay` compara `control` e os atrasos nos perfis baixo e terreno, nas mesmas sementes. Escreve em `results/experiment-delay/`. Para selecionar casos, use `PROFILES`, `DELAYS` e as sementes. Por exemplo, `PROFILES=baixo DELAYS=2 bash scripts/project.sh docker delay 239` roda o controle e o canal com atraso 2.

As entradas fixas da bancada são a máscara da Figura 11, o histograma de 12 níveis e cerca de 3 mil pontos. O arquivo `x,y,elevation` define o traçado e as cotas-alvo normalizadas, da foz à nascente. O gerador exporta isolinhas, imagens, `nodes.csv`, `edges.csv` e `run_info.txt`. As baterias também salvam `run.log`, resumos e páginas de comparação. Veja os [resultados e as definições das métricas](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/docs/curso-dagua.md).

As baterias reescrevem a pasta dos casos selecionados. O resumo lê todos os casos presentes em cada perfil. Para uma rodada independente, use `experiment` com saída própria ou rode a bateria em uma cópia com a pasta de resultados vazia.

Para analisar dados que já existem, os comandos abaixo funcionam diretamente no Mac, sem inicializar o AppIso:

```bash
bash scripts/project.sh metrics results/experiment-delay/perfil-baixo
bash scripts/project.sh compare \
  results/experiment-river/perfil-baixo/baseline \
  results/experiment-delay/perfil-baixo/channel-d2
bash scripts/project.sh site
```

`metrics` reescreve `summary.csv` e `summary.md` no perfil informado. `compare` lê os pares de sementes e imprime a comparação na malha. `site` reescreve o `index.html` da raiz a partir dos resumos publicados.

## Execução concluída em 21/11 e novos comandos

O [registro](../artifacts/execucao-2026-11-21/README.md) contém E0–E5 e a preparação E6 daquele dia. Em 24/11 o esclarecimento do usuário dispensou modelo específico; o candidato acadêmico foi compilado com `mise run artigo`. O protótipo --bank-width é experimental, desligado e não aprovado pelo piloto.

- `mise run backend start|status|stop`: ação explícita; stop recusa encerrar com contêineres ativos.
- `mise run reproduce --quick --out artifacts/demo-nova`: compila, roda 40 testes e QA real em destinos novos.
- `mise run reproduce --dry-run`: lista o roteiro completo serial, sem executá-lo.
- `mise run field-test pasta` / `field-check pasta`: rampa e leitor float64/PNG.
- `mise run qa-contract --out artifacts/qa-nova`: sete entradas reais, incluindo erros e reparo explícito.
- `mise run course-check pasta`: receptor fixado geometricamente e diagnósticos separados do grafo/campo.
- `mise run field-study --out artifacts/RUN/e3 --generate`: campos originais e cortes em sequência.
- `mise run report`: sincroniza uv.lock e gera figuras, conteúdo modular e PDF interno; não depende de Docker.

As dependências gráficas testadas foram Ubuntu26.04, Qt6.10.2, Mesa/Xvfb e GCC15; não se promete compatibilidade com qualquer Qt6. Os dados volumosos de datasets/ e os logs ficam locais e regeneráveis; relatórios, entradas, códigos, lock e figuras são versionados.
