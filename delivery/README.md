# Camada mise isolada sobre a base do colega

Branch local `entrega/mise-colega`, commit `cf8cd6b`, worktree `../../entrega-mise-local`. Base: `8de54ec`. A branch compartilha o histórico da cópia de investigação. Ambas foram publicadas no repositório da equipe em 29/11, sem criar um fork. O checkout original permaneceu intocado.

O patch `mise-colega.patch` contém apenas essa camada: scripts/mise/Docker/documentação e o ajuste de build do header Qt. Não altera `.cpp`, entradas ou resultados publicados. Não contém o protótipo recusado, exportador do campo ou as métricas adicionais. A investigação e seus dados permanecem na branch `docs/viabilidade-curso-dagua`.

A camada compilou e rodou referência e canal D2, perfil baixo/semente239. Ranks, cotas e topologia publicados foram preservados. Pequenas diferenças de coordenadas entre ambientes ficaram registradas em `../artifacts/entrega-2026-11-24/qa-mise.json`; não se declarou igualdade binária completa.

## Integração futura, ainda não executada

Preferir revisar o commit `cf8cd6b` e aplicar somente essa camada em uma branch limpa da equipe. Nesta cópia, ela já está disponível na worktree; não aplicar o patch sobre a branch de investigação, que já contém os arquivos operacionais.

Para outro clone, primeiro conferir base e alterações locais. `git apply --check CAMINHO/mise-colega.patch` apenas verifica aplicabilidade; `git am CAMINHO/mise-colega.patch` faria a integração e deve ser usado somente no destino escolhido e limpo. Não descartar alterações para forçar a aplicação. Se o colega tiver novos commits, revisar conflitos antes de integrar. Esses comandos são instruções, não ações já feitas no repositório dele.

O mise uniformiza a entrada dos comandos; não torna Qt/OpenGL nativos do Mac nem dispensa Docker no modo em lote. Para reproduzir o artigo adicional, entregar também a versão instrumentada e seus insumos, com procedência explícita.
