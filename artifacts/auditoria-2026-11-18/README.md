# Auditoria local e desníveis das margens — 18/11/2026

Análise dos CSVs publicados no commit `8de54eccc5d8196c2a92892e39415cd4860dccd1`. Não houve nova geração do AppIso nem inicialização de Docker. Python 3.12.13 via mise; dados e bancada do colega preservados. As mudanças C++ locais ainda não foram compiladas no AppIso completo.

Integridade: 135/135 casos com ranks completos e dados estruturais válidos. Nenhum nó ficou sem caminho à borda por ranks estritamente decrescentes nos dados auditados. Isso não certifica drenagem hidráulica do terreno interpolado.

## Variação local nas arestas leito–margem

Para cada caso, mede-se `abs(h_margem - h_leito) / comprimento_XY` nas arestas com exatamente uma extremidade no rio. A tabela resume cinco sementes por modo: média dos p95 calculados em cada execução e o máximo observado entre elas. O p95 usa interpolação linear; não é o p95 de uma mistura das cinco malhas. As arestas são as da malha e podem ser oblíquas ao curso; não são cortes perpendiculares. Sem escala vertical física, a unidade é **cota normalizada por metro XY** no cenário Figura 11.

| Perfil | Modo | Média dos p95 por semente | Máximo observado |
| --- | --- | ---: | ---: |
| baixo | baseline | 0.003364 | 0.006148 |
| baixo | control | 0.005745 | 0.006485 |
| baixo | channel-d0 | 0.005555 | 0.006406 |
| baixo | channel-d2 | 0.012077 | 0.018735 |
| baixo | channel-dnever | 0.033586 | 0.042919 |
| terreno | baseline | 0.003364 | 0.006148 |
| terreno | control | 0.005745 | 0.006485 |
| terreno | channel-d0 | 0.005530 | 0.006406 |
| terreno | channel-d2 | 0.011059 | 0.013228 |
| terreno | channel-dnever | 0.020088 | 0.028868 |

**Interpretação:** D=2 reduz a variação local em relação a D=never, mas a aumenta em relação a D=0 e ao controle nos dois perfis. No perfil baixo, isso acompanha o aumento de entalhe bilateral de cerca de 0,4% (D=0) para 85,9% (D=2) nos resumos publicados. Há um compromisso entre entalhe e transição das margens. Esses números não definem um limiar de precipício aceitável e não provam que D=2 seja ótimo ou que os artefatos desapareçam na superfície reconstruída.

A referência probabilística tem outra forma de vale e largura de influência; a comparação D=0 versus D=2 isola melhor o atraso. Os perfis baixo e terreno usam a mesma linha, e as sementes variam a realização da malha. Ainda falta confirmar em um traçado independente com mapa P correspondente.

## Reprodução da análise

Executar na raiz desta cópia. Os comandos JSON abaixo só leem resultados; os redirecionamentos gravam o relatório no destino indicado.

```bash
mise run test
mise run validate results/experiment-river results/experiment-delay > artifacts/auditoria-2026-11-18/integridade.json
mise run bank-slopes results/experiment-river/perfil-baixo/baseline results/experiment-delay/perfil-baixo/control results/experiment-delay/perfil-baixo/channel-d0 results/experiment-delay/perfil-baixo/channel-d2 results/experiment-delay/perfil-baixo/channel-dnever > artifacts/auditoria-2026-11-18/margens-baixo.json
```

Para o segundo perfil, substituir `perfil-baixo` por `perfil-terreno` e o arquivo de destino por `margens-terreno.json`. As medições não regravam resumos ou imagens.

## Limites e próximas verificações

- Verificação desta etapa: 17 testes passaram, incluindo a compilação e execução de nove casos do verificador C++ de ranks. A recalculação de 20 casos do perfil baixo preservou todos os campos numéricos publicados; os resumos de conferência foram gravados apenas em pasta temporária. Sintaxe Bash, diferenças de whitespace e links da documentação também foram conferidos.
- Testes leves: dados sintéticos válidos e inválidos, inclusive sentinela finita DBL_MAX, duplicatas, interrupção de exportação, arquivos antigos de tentativa fracassada, patamares e margens simétricas muito íngremes. O teste C++ usa o mesmo verificador de ranks chamado pela geração.
- Pendente: compilação completa do AppIso com Qt/OpenGL e um caso de integração após a mudança C++; a suíte leve não cobre esse fluxo.
- Pendente: perfis transversais perpendiculares, campo interpolado numérico, escala vertical e contrato de saída/planos.
- Conclusão limitada: integridade dos casos publicados e diagnóstico de qualidade na malha; não certificação hidráulica ou generalização a qualquer entrada.

## Identificação do código de análise

- `mise.toml`: SHA256 `8a72aa12891976729064ee3aebbc9033e9e407ea40d72be45e558e6dd302eddf`
- `scripts/validate_runs.py`: SHA256 `dda27adcc9a4a6831dc5bfb8dc064bfa4dd5c7bf377c573f76f44429f8d7e742`
- `scripts/bank_slopes.py`: SHA256 `8b4436906a0be35757e99c58d37a4901effc340dffab05aba6fe269624c8b4e5`
- `scripts/metrics.py`: SHA256 `cd906c04d399818268d6226f38f80ddeb6ded87955b7a2414ea0db4731f9f040`
- `contours/AppIso/AppIso/Include/rank-validation.h`: SHA256 `22c23199005a9e179483c9dddadd546fb0d4d377bcd00e997aa746a66e863f92`
