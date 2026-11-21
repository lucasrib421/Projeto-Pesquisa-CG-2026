# Pacote técnico para revisão acadêmica

**Ainda não é o artigo final da disciplina.** O enunciado exige o modelo LaTeX próprio do professor. Não há `.cls`, `.sty`, `.tex` ou arquivo de modelo no material recebido; o PDF do enunciado não contém URL de download, inclusive nas anotações. A localização do modelo foi solicitada ao usuário. Não foi escolhido outro template em substituição.

## Material pronto

- `conteudo.md`: texto técnico com resultados favoráveis e desfavoráveis, hipóteses e limites.
- `conteudo.tex`: o mesmo conteúdo como fragmento modular, sem `documentclass` inventado; não é compilável isoladamente.
- `resultados.tex`: tabela produzida dos JSONs verificados, para inserir/reorganizar no modelo correto.
- `referencias.bib`: referências primárias e ferramenta de figuras.
- `figures/`: figuras PNG e PDF vetoriais de dados reais; não são imagens ilustrativas fabricadas.
- `../output/pdf/relatorio-revisao.pdf`: relatório INTERNO de oito páginas para revisar conteúdo e figuras; não substitui a diagramação obrigatória de 8–12 páginas.

O texto deve passar por revisão da equipe, confirmação de autoria e adaptação à estrutura do modelo oficial antes da entrega ao professor. O material explicita que o artigo original é de terceiros, que o canal manual é contribuição anterior do colega e que o novo protótipo local não foi aprovado pelos critérios do ensaio.

## Reprodução

As tarefas do mise fixam Python e uv. `uv.lock` trava as dependências do relatório em `.venv`, sem modificar o Python global. `mise run report` sincroniza o lock e chama esse Python diretamente: `uv run` apresentou erro com o caractere `:` do caminho deste workspace, embora `uv sync` funcione.

```bash
mise run backend start              # macOS; apenas quando for gerar terrenos
mise run reproduce --quick          # build + testes + integração curta
mise run reproduce --out artifacts/repro-nova
mise run report --run-root artifacts/execucao-2026-11-21
```

`reproduce` é serial e recusa um destino já preenchido. O modo completo usa as entradas de confirmação já congeladas e gera campos, cortes, pilotos e relatório; não chama novamente `prepare-confirmation` para retunar a linha. A tarefa `qa-banks` conclui a auditoria mesmo com aceitação científica negativa, que permanece explícita no JSON.

`reproduce --dry-run` lista as chamadas sem executar. Em Linux/WSL nativo, instalar dependências conforme o guia de operação e selecionar `APPISO_BACKEND=native`; `backend start` não instala serviços Linux.

## Pontos para defesa e revisão

1. A melhoria nodal não garante menor erro no campo: no novo traçado, a média observada da referência foi0,03213, contra0,03525 em D2.
2. D2 entalha mais e também produz maior variação local que D1. A escolha é um compromisso, não uma vitória em todas as medidas.
3. A conexão por ranks, o percurso explícito, a superfície e a imagem são objetos diferentes. O campo reconstruído não passou no teste estrito da trajetória.
4. O piloto W30 ficou mais suave, mas introduziu células sem conexão no teste de grade; por isso não foi aprovado. W60 foi rejeitado por ambiguidade.
5. A escala vertical do editor não é um MDE geográfico calibrado; não interpretar o desenho azul como água simulada.

## Pendência externa

Fornecer o modelo oficial ou sua URL. Depois será possível integrar o conteúdo, obedecer às instruções de estrutura/citações, compilar o artigo, ajustar suas 8–12 páginas e fazer uma nova QA visual. Cadastro no Cajuí, publicação GitHub e apresentação não foram realizados pelo agente.
