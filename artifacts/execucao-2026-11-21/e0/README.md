# E0 — integração real, 21/11/2026

Resultado: aprovado. Compilação Ubuntu 26.04/arm64, Qt 6/Mesa/Xvfb via Docker; execução serial, paralelismo de compilação 2. Nenhum contêiner alheio estava em execução ao iniciar.

`mise run qa-integration --out artifacts/execucao-2026-11-21/e0/qa-v2` executou a classe real com 63 nós (27 costa, 19 anel, 17 interiores bloqueados), os casos baseline e canal D2 da semente239/perfil baixo, colisão de caminho visual e tentativa inválida sobre arquivos antigos. Todos tiveram os códigos esperados. Ranks, cotas e topologia dos dois casos normais coincidiram com os publicados. O teste leve também passou (17 testes).

Foram corrigidos: checagem de imagens novas/decodificáveis e SVG válido antes de complete; rejeição de diretórios no lugar de imagens; tradução de caminhos absolutos do checkout Mac para /workspace no Docker.

A primeira configuração de build antecedeu a inclusão da nova fixture e falhou ao ligar seu símbolo; a reconfiguração seguinte compilou e ligou. A primeira QA revelou o problema real de tradução de caminhos absolutos; qa-v2 confirmou a correção. Logs preservados. Os diretórios de execuções positivas/negativas ficam locais e são regeneráveis; não executar validação agregada sobre a raiz de QA como se os casos negativos fossem resultados científicos.

`report.json` contém comandos, códigos e hashes dos fontes usados. A verificação de E0 não certifica drenagem física. E1 é a próxima etapa: campo numérico do mesmo HeightField que gera o PNG.
