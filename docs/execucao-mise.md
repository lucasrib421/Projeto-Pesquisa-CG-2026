# Executar a extensão do colega com mise

Preparação local em 24/11/2026, a partir do commit `8de54ec`. Esta branch oferece a extensão do colega com uma camada operacional padronizada. Nenhum `.cpp`, entrada ou resultado publicado foi alterado. CMake e um include Qt foram ajustados para que o header da interface seja gerado na pasta de build, sem reescrever os fontes.

## Preparação e um caso curto

Instalar o mise conforme seu ambiente e executar estes comandos na raiz desta cópia. Python 3.12.13 é fixado no arquivo de configuração. Em um clone novo, `mise trust` autoriza a configuração local e `mise install` instala a versão declarada.

```bash
mise trust
mise install
mise run doctor
mise run backend start           # macOS: somente para compilar/gerar
mise run setup
mise run experiment channel experiments/river-fig11-perfil-baixo.csv artifacts/demo-d2 --seed 239 --spread-delay 2
```

Usar saída nova a cada tentativa. As saídas do experimento incluem CSVs, PNG e SVG, dentro do diretório informado. Os arquivos `field.bin`/`field.json` pertencem à outra versão, usada na investigação adicional, e não são produzidos aqui.

No Mac, a seleção automática usa Docker/Ubuntu com Mesa e tela virtual. O mise não substitui Docker, Qt nem OpenGL. O backend não é iniciado implicitamente; `doctor` só inspeciona. Para liberar recursos, após verificar que não há outros contêineres ativos, usar `mise run backend stop`.

No Linux/WSL com dependências e sessão gráfica disponíveis, a seleção automática é nativa. `mise run gui` abre o editor. `APPISO_BACKEND=docker` seleciona o contêiner explicitamente; `APPISO_BACKEND=native` seleciona execução nativa. Não foi implementada janela Qt nativa do Mac.

## Tarefas disponíveis

`mise tasks ls` lista os comandos. `experiment` gera um caso; `fig11`, `river` e `delay` chamam as bancadas anteriores, que escrevem em `results/`. Não rodá-las apenas para conferir a instalação, pois podem sobrescrever saídas publicadas. `metrics` recalcula resumos de dados existentes e `site` regenera a página. A GUI mantém o comportamento do colega; o botão Generation não reaplica automaticamente o CSV de um experimento.

## Separação para entrega

- Branch `entrega/mise-colega`: base do colega e operação padronizada; não contém o protótipo de margens.
- Branch `docs/viabilidade-curso-dagua`: investigação adicional, correções, exportação numérica, testes, dados e fontes da redação.
- Checkout `../Projeto-Pesquisa-CG-2026`: preservado, com suas alterações locais anteriores.

Esta worktree e a de investigação compartilham o histórico Git local. Isso não é um fork publicado no GitHub. A integração futura deve ocorrer por revisão de commit/patch sobre uma branch apropriada da equipe, sem substituir arquivos locais ou aplicar todo o histórico experimental.

Os resultados adicionais do artigo precisam apontar para a branch de investigação e para seus relatórios, pois esta branch enxuta não contém os instrumentos que os produziram. A execução da camada mise, sozinha, não elimina as limitações de geração/validação documentadas naquela investigação.

## QA executada em 24/11

Compilação completa e dois casos seriais, referência e canal D2, perfil baixo, semente 239. Ambos preservaram exatamente ranks, cotas e topologia publicados. As coordenadas diferiram em até 0,0001 unidade XY em relação aos arquivos publicados, e foram idênticas entre os dois casos desta rodada. A diferença foi registrada, sem chamá-la de igualdade binária. PNGs têm cabeçalhos/dimensões válidos e SVG é XML legível; essa conferência curta não substitui a QA visual/numérica da investigação. O backend foi desligado após os casos. [Registro](qa-mise-2026-11-24.json).

## Publicação em 29/11

Esta branch e a de investigação foram publicadas no repositório lucasrib421/Projeto-Pesquisa-CG-2026 por autorização do usuário. Main continuou em 8de54ec; o checkout original não foi alterado. Não houve merge nem envio ao professor. O commit operacional continua sendo cf8cd6b; o commit posterior registra somente esta atualização documental.
