# Experimentos para melhorar a drenagem

Branch `experimentos-drenagem`, criada a partir de `integracao-artigo` em 29/11/2026. Protocolo: prever → rodar → comparar. As previsões de cada experimento são registradas e commitadas **antes** de rodar. O critério de bom resultado é o mesmo do artigo: caminho sobre o traçado, leito na rede de canais e bacia do rio maiores ou iguais aos da referência (média das sementes 239–243), com as travas de zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da referência e entalhe maior ou igual ao da referência.

## Experimento 1: curva fina do atraso (por que o entalhe satura em D = 2?)

### O que já se sabe (perfil baixo, 5 sementes)

| D (níveis) | Atraso em senhas | Entalhe nos nós (%) | Bacia do rio (%) |
|---|---|---|---|
| 0 | 0 | 0,4 | 49,2 |
| 0,5 | 124 | 18,8 | 43,6 |
| 1 | 249 | 64,6 | 41,4 |
| 2 | 498 | 85,9 | 32,7 |
| nunca | — | 85,9 | 12,5 |

O atraso em senhas é Δ = round(D · n / K), com n ≈ 2986 nós e K = 12 caixas, ou seja, cerca de 249 senhas por nível. O entalhe de D = 2 é **igual** ao de "nunca", mas a bacia continua caindo.

### Hipótese: o entalhe tem um teto geométrico

O entalhe mede se o nó do leito fica pelo menos um nível abaixo da média das duas margens (20–60 m). Com atraso suficiente, as margens deixam de ser rebaixadas pelo rio e ficam com a altura que teriam sem rio: elas crescem a partir da costa, como no controle. A partir daí, o entalhe só depende de quanto o perfil pedido fica abaixo do terreno natural. Os cerca de 14% restantes seriam trechos onde o leito pedido não fica um nível inteiro abaixo das margens naturais, por exemplo perto da foz, onde tudo é baixo.

**Teste direto do teto:** para cada semente, combinar a altura do leito da execução "nunca" (o leito exatamente na cota pedida, quantizada) com as alturas das margens do **controle** (o terreno natural, sem rio), e medir o entalhe com a mesma regra do `metrics.py`. Se a hipótese estiver certa, esse teto fica próximo de 85,9%.

### Previsões (registradas antes de rodar)

Rodada nova: D = 0,25; 0,75; 1,5; 3; 4, perfis baixo e terreno, sementes 239–243, com o mesmo executável das execuções publicadas (`build/AppIso`).

| D | Entalhe previsto, perfil baixo (%) | Bacia prevista, perfil baixo (%) |
|---|---|---|
| 0,25 | entre 0,4 e 18,8 (≈ 5) | entre 43,6 e 49,2 (≈ 47) |
| 0,75 | entre 18,8 e 64,6 (≈ 40) | entre 41,4 e 43,6 (≈ 42) |
| 1,5 | entre 64,6 e 85,9 (≈ 78) | entre 32,7 e 41,4 (≈ 37) |
| 3 | 85,9 ± 1 (saturado) | abaixo de 32,7, acima de 12,5 (≈ 27) |
| 4 | 85,9 ± 1 (saturado) | abaixo da de D = 3 (≈ 22) |

- **Teto geométrico:** 85,9 ± 3 p.p. no perfil baixo. No perfil terreno, próximo do entalhe de "nunca" (37,7%).
- **Critério:** nenhuma condição nova passa. A previsão é que a bacia fique abaixo da referência (52,8%) em todas.
- **Hipótese confirmada se:** D = 3 e D = 4 ficarem a até 1 p.p. de 85,9% **e** o teto calculado ficar a até 3 p.p. de 85,9%.
- **Hipótese refutada se:** o entalhe passar de 87% com D maior que 2, ou se o teto ficar longe do valor saturado.

### Resultados

(preenchido depois de rodar)

## Experimento 2: canal com margem semeada

(a definir depois do experimento 1)
