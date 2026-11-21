# E6 — pacote interno e revisão final

Preparados `paper/conteudo.md`, conteúdo LaTeX modular, tabela quantitativa, bibliografia e cinco figuras científicas em PNG/PDF. `output/pdf/relatorio-revisao.pdf` é um relatório interno de oito páginas, não o artigo final da disciplina. [Índice do pacote](../../../paper/README.md) e [roteiro de demonstração](../../../docs/demonstracao.md).

O enunciado requer o modelo LaTeX próprio do professor. Sua localização não foi encontrada nos materiais recebidos e já foi solicitada ao usuário. Não foi substituído por outro modelo. Permanecem pendentes a integração no modelo oficial, compilação e QA do artigo de 8–12 páginas. Não houve publicação, envio ao professor ou cadastro externo.

## Verificação realizada

- Dependências Python isoladas em `.venv`, fixadas em `pyproject.toml` e `uv.lock`, acessíveis pelo mise. Docker continua responsável por Qt/C++ no Mac.
- 40 testes leves passaram após a revisão do agregador. A reprodução curta real já havia aprovado compilação, integração e preservação das saídas com o adaptador desligado.
- Reanálise final, sem novas gerações: E3=40, E4=1 campo +1 rejeição, E5=20; grupos E3/E5 exatamente iguais aos relatórios anteriores e decisão E4 preservada.
- PDF interno renderizado integralmente com Poppler e inspecionado visualmente. Textos distinguem grafo, superfície e hidráulica, incluem resultados desfavoráveis e identificam a linha desenhada como guia, não como água simulada.
- `mise run reproduce --dry-run` confere a sequência completa em destinos novos. Serviços não são iniciados implicitamente. O desligamento do backend recusa encerrar Docker se houver contêineres ativos.

As figuras combinam os dados E3/E5 com o piloto E4; não há novas amostras produzidas somente para o relatório. A revisão corrigiu o agregador e reforçou o preflight da comparação com dimensões, escala, configuração e hashes dos insumos. Os testes cobrem seleção contaminada por análise antiga, cache desatualizado e campos incompatíveis.

Comando do pacote: `mise run report`. A primeira chamada sincroniza as dependências com lock. Fontes, artefatos e ambiente estão inventariados em `qa-final.json`; logs e renderizações intermediárias são locais e ignorados pelo Git.
