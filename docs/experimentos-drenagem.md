# Experimentos para melhorar a drenagem

Branch `experimentos-drenagem`, criada a partir de `integracao-artigo` em 29/11/2026. Protocolo: prever → rodar → comparar. As previsões de cada experimento são registradas e commitadas **antes** de rodar. O critério de bom resultado é o mesmo do artigo: caminho sobre o traçado, leito na rede de canais e bacia do rio maiores ou iguais aos da referência (média das sementes 239–243), com as travas de zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da referência e entalhe maior ou igual ao da referência. A partir do experimento 5 vale também o [critério revisado](#critério-revisado-decidido-em-29112026-antes-do-experimento-5).

## Resumo dos experimentos

| # | Pergunta | O que mudou | Execuções | Resultado principal | Previsões (commit) | Resultados (commit) |
|---|---|---|---|---|---|---|
| 1 | Por que o entalhe satura em D = 2? | Atrasos D = 0,25; 0,75; 1,5; 3; 4 | 50 | A **medida** satura (limiar de 1 nível), não o vale. D = 2 é o menor atraso com o entalhe máximo. | `5c71c42` | `bc44f95` |
| 2 | Semear uma faixa de margem aumenta a bacia? | `--seed-band` A (20–40 m, +1) e B (60–100 m, +0) | 20 | **Não.** As faixas soltas criam poças (13 a 48 por execução) e a bacia cai. | `e31aa97` | `d43b4b8` |
| 3 | E com corredores ligando a faixa ao leito? | Pente: corredores a cada 50 m, alvo crescente do leito para fora | 20 | Zero poças. Pente A: 30,9% de entalhe e 47,0% de bacia. Pente B: 3,6% e 62,3% (passa no critério original, sem entalhe). | `969e212` | `4574acb` |
| 4 | A captação do pente B se repete em outro rio? | Segundo traçado do colega, com o mapa P próprio | 20 | Sim, no nível da referência: 63,2% contra 60,6%; D = 2 reproduz o entalhe de 85,0% do colega. | `24cf09d` | `64f39dc` |
| 5 | Faixa 2 níveis acima recupera o entalhe? | Pente A com faixa +2 caixas | 10 | Entalhe 99,6% e bacia 39,8%: **melhor que D = 2 nas duas medidas**. Não passa (bacia abaixo da referência). | `48d14d4` | `5dcc26d` |
| 6 | Os resultados valem em outros rios? | 5 rios gerados por regra (`scripts/make_rivers.py`) | 125 | Pente +2 domina D = 2 em 5 de 5 rios, quase todo pelo entalhe (bacia +1 a +4 p.p.). O pente B capta no nível da referência (2 de 5 acima). Nenhuma condição passa no critério revisado. | `a81840d` (rios corrigidos em `456e190`) | `a7fa20d` |
| 7 | Duas faixas juntas captam e entalham? | Pente duplo: 20–40 m +2 e 60–100 m +0, com corredores | 10 | **Primeira variante a passar no critério revisado** (perfil baixo): entalhe 80,0% e bacia 53,9% (+1,1 p.p.), sem poças. Folga pequena; não passa no perfil terreno. | `4e3f27f` | `846120e` |
| 8 | A aprovação do pente duplo se repete? | Pente duplo nos 5 rios e no segundo traçado | 30 | **Não.** Passa em 0 de 6. A bacia fica de 1,0 a 4,8 p.p. abaixo da referência; todo o resto passa. Fica perto da referência com entalhe de 60 a 70%. | `6b6df17` | `c79ca01` |
| 9 | Fechar a faixa externa na foz e pôr corredores a cada 25 m melhora? | Barragem na ponta da foz e corredores a cada 25 m, nos 7 traçados | 40 | **Não melhorou.** Passa em 2 de 7. A bacia sobe onde havia perda pela foz (+2,4 p.p. na média), mas o entalhe cai para 34–53%. | `5368b28` | `b643752` |
| 10 | As conclusões valem no terreno interpolado? | Drenagem no campo 512 × 512, com depressões preenchidas (como em SIG), em 240 execuções | — | **Sim para referência, D = 2 e pente +2** (correlação 0,99 com o grafo). **Não para as variantes com faixa baixa:** a captação do pente B cai cerca de 42 p.p. e a do pente duplo cerca de 13. Os corredores com 1 nó de largura não sobrevivem à interpolação. | `9dbea0e` | `8b7f420` |
| 11 | Com o critério no terreno, alguma variante passa? | Critério no terreno (bacia e caminho no campo; entalhe, poças e erro nos nós) aplicado a todas as variantes do perfil baixo | 50 campos exportados | Só o pente duplo fechado, e só no segundo traçado (1 de 7). A curva do atraso fica a até 2 p.p. do grafo. | `f6a42e6` | `50331ae` |
| 12 | Corredores largos salvam os pentes no terreno? | Corredores de 40 m a cada 100 m: pente largo B e duplo largo, nos 7 traçados | 70 | **Não.** O duplo largo passa em 0 de 7: o entalhe cai para 15–28% e a bacia no campo fica abaixo da referência. O pente largo B segue perdendo cerca de 34 p.p. no campo. | `f6a42e6` | `dbc8f6e` |

Código das opções novas do AppIso: `d108a89` (faixa) e `7a91df0` (corredores).

## Síntese dos experimentos 1 a 6

![Troca entre entalhe e captação, perfil baixo, traçado original](../results/summary/troca-experimentos.svg)

*Figura: perfil baixo, traçado original, média de 5 sementes; barras de desvio padrão. A linha azul é a curva do atraso (experimento 1). O retângulo verde é a região que passaria no critério revisado. Só o pente duplo (experimento 7) chega a ela, na borda. Gerada por `scripts/experiments_figure.py`.*

![Traçados testados](../results/summary/tracados.svg)

*Figura: os 7 traçados testados sobre o terreno do controle (semente 239): o original, o segundo do colega e os 5 gerados por regra.*

**O que aprendemos:**

1. **Entalhe e captação estão em troca em todo o método.** O leito só entalha se o relevo ao redor nascer depois dele. A água só chega ao rio se o relevo ao redor estiver ligado a ele. Atrasar o leito (experimento 1) compra entalhe pagando em captação. Depois de D = 2, mais atraso só custa captação, e o entalhe "satura" por causa da própria medida (limiar de 1 nível), não do vale.
2. **Semente solta quebra a garantia do artigo-base** (experimento 2). Um nó ativado só pelo contador, sem vizinho já definido, vira poça. A garantia de não haver bacias endorreicas só vale se toda semente estiver ligada a algo mais baixo, como o leito, que é uma corrente que começa na costa.
3. **Ligar o relevo ao leito resolve a captação** (experimentos 3 e 4). Corredores com alvos crescentes do leito para fora levam a água até o rio, sem poças. O pente B capta no nível da referência: 62,3% no traçado original, 63,2% contra 60,6% no segundo traçado e, nos 5 rios, de −3,2 a +6,8 p.p. Mas ele não entalha.
4. **Margens impostas resolvem o entalhe** (experimentos 5 e 6). Com a faixa 2 níveis acima do leito, o pente +2 entalha de 89 a 100% nos 6 traçados em que foi testado (o original e os 5 rios, perfil baixo; não foi rodado no segundo traçado), independentemente do terreno natural. Ele capta mais que D = 2 em todos eles, mas pouco: de +1 a +7 p.p. No perfil terreno do traçado original, o entalhe foi de 74,9%.
5. **A troca diminui, mas não desaparece.** O **pente duplo** (experimentos 7 e 8) junta as duas soluções: faixa alta perto do leito para o entalhe e faixa baixa longe para a captação.
   - Passou no critério revisado só no traçado original, com +1,1 p.p. de folga.
   - Nos outros 6 traçados, a bacia fica de 1,0 a 4,8 p.p. abaixo da referência, enquanto todo o resto passa.
   - É a variante que chega mais perto das duas coisas ao mesmo tempo: entalhe de 60 a 80% com captação perto da referência. Mas **não há uma variante que passe de forma robusta**.

**Limites (valem para todos os experimentos):**
- Nos experimentos 1 a 9, a drenagem é medida no grafo (12 níveis). O experimento 10 mede no terreno interpolado e mostra que isso só é seguro para variantes sem faixa baixa.
- Os rios novos são sintéticos: todos terminam no mesmo ponto do interior e usam o mesmo perfil. Os comprimentos variam de 365 a 699 m, contra 613 m do original.
- Parâmetros fixados por escolha nossa, sem estudo de sensibilidade:
  - largura das faixas (20–40 e 60–100 m);
  - espaçamento dos corredores (50 m);
  - limiar da rede de canais (30 nós).
- Uma máscara, um histograma e 5 sementes. A bacia de uma variante pode variar de 2 a 8 p.p. entre sementes.
- O critério revisado foi decidido depois do experimento 4, quando a fraqueza da trava original apareceu. Ele vale só do experimento 5 em diante.

6. **Fechar a faixa na foz recupera água, e mais corredores custam entalhe** (experimento 9). A troca reaparece dentro do próprio pente: cada corredor que leva água ao rio é também um corte na parede que faz o entalhe.
7. **No terreno interpolado, só as conclusões sem faixa baixa se mantêm** (experimento 10).
   - Referência, controle, D = 2 e pente +2 dão quase os mesmos números no grafo e no campo (correlação 0,99).
   - A captação do pente B e parte da do pente duplo eram um efeito do grafo. Os corredores com 1 nó de largura somem na interpolação, e a faixa baixa vira o vale. A medida no campo precisa entrar no critério antes de aceitar uma variante.
8. **Com o critério no terreno, a troca é a mesma** (experimentos 11 e 12).
   - Nenhuma variante passa de forma robusta: só o duplo fechado passa, e só no segundo traçado.
   - Corredores largos não resolvem: o que leva a água ao rio (corredores) é o que corta as paredes que fazem o entalhe.
   - Nesta família de métodos (sementes em faixas no crescimento), entalhe e captação no terreno continuam em troca.

**Em aberto:**
- Fechar a faixa na foz mantendo os corredores a cada 50 m: separa os dois efeitos do experimento 9.
- O anel elevado que a faixa interna forma em volta da nascente (visto no experimento 7).
- Sensibilidade do pente +2 ao espaçamento dos corredores e à altura da faixa.
- Corredores e faixas largos o bastante para sobreviver à interpolação, avaliados também no campo (experimento 10).
- Tratamento de áreas planas no campo diferente do priority-flood com ε (por exemplo, Garbrecht e Martz, 1997).

## Como reproduzir

Todos os comandos a partir da raiz do repositório, no WSL/Ubuntu (ver README: dependências e compilação). As análises usam só Python 3 com a biblioteca padrão.

0. **Partindo de um clone novo:**
   ```bash
   git clone https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026.git && cd Projeto-Pesquisa-CG-2026
   git switch experimentos-drenagem      # branch destes experimentos
   ```
   Dependências de compilação: as mesmas do README, em "Dependências" (`scripts/setup.sh` confere e indica o que falta).
1. **Compilar o código atual** (com a opção `--seed-band`) em uma pasta separada, para não tocar no `build/` usado nas execuções publicadas:
   ```bash
   APPISO_BUILD_SUBDIR=build-experimentos bash scripts/setup.sh
   ```
   Todos os scripts dos experimentos usam `build-experimentos/` por padrão (outra pasta: defina `APPISO_BUILD_SUBDIR`). Com o `mise`, cada passo abaixo também é uma tarefa (`mise run setup-experimentos`, `repro-check`, `verify-runs`, `field-drainage`…; ver `mise.toml`).
2. **Testes rápidos** (cerca de 20 s, sem Qt e sem compilar): `python3 -m unittest discover -s tests`. São 52 testes; 12 conferem os experimentos (drenagem no terreno em campos sintéticos, regra sem poças nas execuções gravadas, gerador dos rios). Ver a tabela no README, seção "Experimentos para melhorar a drenagem".
3. **Conferir a reprodução.** Há duas formas; nenhuma altera `results/`.
   - **Rápida** (cerca de 1 min): gera de novo a semente 239 de uma variante de cada experimento e compara `nodes.csv`, nó a nó, com `results/`.
     ```bash
     bash scripts/repro-experimentos.sh verificar
     ```
     Resultado esperado: `idêntico` nas 15 linhas (8 dos experimentos 1 a 5, 3 do 6 e 1 de cada um dos experimentos 7, 8, 9 e 12) e "Reprodução conferida". Conferido em 29/11/2026, depois de padronizar a pasta `build-experimentos/` nos scripts: 15 de 15.
   - **Completa** (de 10 a 20 min, com 4 execuções em paralelo): gera de novo **todas** as execuções dos experimentos de drenagem, com os argumentos reconstruídos do `run_info.txt` de cada uma, e compara todas. São 325 execuções com o experimento 9.
     ```bash
     python3 scripts/verify_runs.py -j 4
     ```
     Resultado esperado: todas idênticas. **Conferido em 29/11/2026:**
     - 285 de 285 (experimentos 1 a 8);
     - 325 de 325 depois do experimento 9;
     - 395 de 395 depois do experimento 12.
   - Conferidas em 29/11/2026, no Ryzen 7 5700X com WSL2/Ubuntu 26.04. As execuções do experimento 1 tinham sido geradas com o executável anterior (`build/`), e o executável novo as reproduz idênticas.
4. **Refazer tudo** (opcional; sobrescreve as execuções em `results/` e refaz a análise). São 395 execuções; com cerca de 8 s por execução, medidos na verificação, o total deve ficar em torno de 55 min, mais a drenagem no terreno. ❓ O tempo total não foi medido de uma vez.
   ```bash
   bash scripts/repro-experimentos.sh completo
   ```
5. **Refazer só a análise** a partir dos resultados existentes (cerca de 30 s; não muda nenhum arquivo se os resultados forem os mesmos, conferido em 29/11/2026):
   ```bash
   bash scripts/analysis.sh
   ```
6. **Ler os resultados:**
   - tabelas com o critério: `results/summary/perfil-baixo.md`, `perfil-terreno.md`, `perfil-baixo-experiment-confirm.md` (segundo traçado) e `perfil-rio-<k>-experiment-rivers.md` (rios do experimento 6);
   - visão geral dos 5 rios: `results/summary/rios.md` (`python3 scripts/rivers_summary.py`);
   - mecanismo da saturação (exp. 1): `python3 scripts/incision_depth.py results/experiment-delay/perfil-baixo` e `python3 scripts/incision_ceiling.py results/experiment-delay/perfil-baixo channel-dnever channel-d2`;
   - mapas de drenagem: `results/<experimento>/perfil-<perfil>/<variante>/seed-<n>/drainage.svg` (abrir no navegador, junto do `terrain.png` da mesma pasta);
   - figuras de síntese: `results/summary/troca-experimentos.svg` e `results/summary/tracados.svg` (`python3 scripts/experiments_figure.py`; o `analysis.sh` já as gera).
7. **Conferir o gerador dos rios do experimento 6.** O `make_rivers.py` recusa sobrescrever `experiments/rivers/`, mas aceita uma pasta de saída. Gere numa pasta temporária e compare os hashes dos CSV e dos mapas P com `experiments/rivers/manifest.json`:
   ```bash
   python3 scripts/make_rivers.py /tmp/rios-conferir
   ```
   Conferido em 29/11/2026: 10 de 10 arquivos iguais aos congelados.

**Onde fica cada coisa:**

| Experimento | Script | Pasta de resultados | Variantes |
|---|---|---|---|
| 1 | `scripts/experiment-delay.sh` (`DELAYS='0.25 0.75 1.5 3 4' SKIP_CONTROL=1`) | `results/experiment-delay/perfil-<baixo,terreno>/` | `channel-d0.25` … `channel-d4` |
| 2 | `scripts/experiment-band.sh` (padrão) | `results/experiment-band/perfil-<baixo,terreno>/` | `faixa-20-40-n1`, `faixa-60-100-n0` |
| 3 | `scripts/experiment-band.sh` (`VARIANTS='pente-20-40-n1:20,40,1,50 pente-60-100-n0:60,100,0,50'`) | idem | `pente-20-40-n1`, `pente-60-100-n0` |
| 4 | `scripts/experiment-confirm.sh` (confere os hashes de `experiments/confirm/`) | `results/experiment-confirm/perfil-baixo/` | `control`, `baseline`, `channel-d2`, `pente-60-100-n0` |
| 5 | `scripts/experiment-band.sh` (`VARIANTS='pente-20-40-n2:20,40,2,50'`) | `results/experiment-band/perfil-<baixo,terreno>/` | `pente-20-40-n2` |
| 6 | `scripts/experiment-rivers.sh` (confere os hashes de `experiments/rivers/`). Os rios vêm de `scripts/make_rivers.py`, que recusa sobrescrever rios já congelados. | `results/experiment-rivers/perfil-rio-<1..5>/` | `control`, `baseline`, `channel-d2`, `pente-60-100-n0`, `pente-20-40-n2` |
| 7 | `scripts/experiment-band.sh` (`VARIANTS='pente-duplo:20,40,2,50+60,100,0,50'`) | `results/experiment-band/perfil-<baixo,terreno>/` | `pente-duplo` |
| 8 | `CONDITIONS=pente-duplo bash scripts/experiment-rivers.sh` e `CONDITIONS=pente-duplo bash scripts/experiment-confirm.sh` | `results/experiment-rivers/perfil-rio-<1..5>/` e `results/experiment-confirm/perfil-baixo/` | `pente-duplo` |
| 11 | `python3 scripts/export_fields.py -j 4`, depois `python3 scripts/field_drainage.py` e `python3 scripts/criterion_field.py` | `results/summary/criterio-campo.md` | todas as variantes do perfil baixo |
| 12 | `PROFILES=baixo VARIANTS='pente-largo-B:60,100,0,100,0,0,20 pente-duplo-largo:20,40,2+60,100,0,100,60,2,20' bash scripts/experiment-band.sh`, `CONDITIONS='pente-largo-B pente-duplo-largo'` nos dois scripts de traçados e, depois, os passos do experimento 11 | as pastas dos experimentos 7 e 8; `criterio-campo.md` | `pente-largo-B`, `pente-duplo-largo` |
| 10 | `python3 scripts/export_fields.py -j 4` exporta o campo que faltar, nas 240 execuções medidas. Num clone novo são todas, porque `field.bin` não vai para o git; antes de copiar o campo, ele confere que os nós saem idênticos. Depois, `python3 scripts/field_drainage.py`. Mapa de uma execução: `python3 scripts/field_drainage.py <pasta> --svg`, que gera `drainage-field.svg`. | `results/summary/drenagem-campo.{csv,md}` | — |
| 9 | `VARIANTS='pente-duplo-fechado:20,40,2,25+60,100,0,25,60,2' bash scripts/experiment-band.sh`, mais `CONDITIONS=pente-duplo-fechado` nos dois scripts de traçados | as pastas dos experimentos 7 e 8 | `pente-duplo-fechado` |

**Opção do AppIso usada nos experimentos 2 a 8:** `--seed-band interno,externo,deslocamento[,espaçamento]`, só no modo `channel`.
- Os três primeiros valores definem uma faixa de nós entre `interno` e `externo` metros do traçado, com alvo igual à caixa do leito mais `deslocamento` caixas.
- Com `espaçamento > 0`, entram também os corredores a cada `espaçamento` metros, e os alvos passam a ser crescentes a partir do leito (sem poças).
- A opção pode ser **repetida**: várias faixas ao mesmo tempo, como no experimento 7. O corredor vence a faixa, e entre corredores sobrepostos vale o menor alvo. Com uma faixa só, o comportamento é o mesmo de antes.
- Sem a opção, o programa é idêntico ao das execuções publicadas.
- O `run_info.txt` grava todas as faixas em `seed_bands=`. É isso que o `verify_runs.py` usa para refazer cada execução.
- Cada execução registra no `run_info.txt`: `band_nodes`, `corridor_nodes`, `band_unreached` e `band_max_target_shift`. O `nodes.csv` ganha a coluna `band`, com 1 para faixa e 2 para corredor.

**Arquivos que não vão para o git** (regeneráveis): `field.bin` e `domain.bin` de cada execução, além das pastas `build*/`.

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

### Resultados (29/11/2026)

Rodada: 50 execuções (5 atrasos × 2 perfis × 5 sementes) com `DELAYS='0.25 0.75 1.5 3 4' SKIP_CONTROL=1 bash scripts/experiment-delay.sh`. Nenhuma ativação forçada. Tabelas completas em `results/summary/perfil-<baixo|terreno>.md`; análise do mecanismo com `python3 scripts/incision_depth.py` e `python3 scripts/incision_ceiling.py`.

**Previsão × resultado, perfil baixo:**

| D | Entalhe previsto (%) | Entalhe real (%) | Bacia prevista (%) | Bacia real (%) |
|---|---|---|---|---|
| 0,25 | 0,4–18,8 (≈ 5) | 8,0 ✅ | 43,6–49,2 (≈ 47) | 45,3 ✅ |
| 0,75 | 18,8–64,6 (≈ 40) | 47,5 ✅ | 41,4–43,6 (≈ 42) | 42,2 ✅ |
| 1,5 | 64,6–85,9 (≈ 78) | 78,4 ✅ | 32,7–41,4 (≈ 37) | 35,6 ✅ |
| 3 | 85,9 ± 1 | 85,9 ✅ | 12,5–32,7 (≈ 27) | 28,9 ✅ |
| 4 | 85,9 ± 1 | 85,5 ✅ | abaixo de D = 3 (≈ 22) | 26,5 ✅ |

- **Saturação a partir de D = 2:** confirmada. D = 2, 3, 4 e "nunca" dão 85,9 / 85,9 / 85,5 / 85,9%.
- **Teto pelas margens do controle:** ❌ refutado. No perfil baixo ficou em 82,5%, 3,4 p.p. abaixo de 85,9; a tolerância era 3. No perfil terreno ficou em 24,4%, contra 37,7%. O rio atrasado deixa as margens **mais altas** que as do terreno natural: o lado em que o crescimento contorna o rio recebe senhas mais tarde. Por isso, as margens do controle não dão o teto.
- **Critério:** nenhuma condição nova passa, todas pela bacia, como previsto.

**O mecanismo (análise feita depois de rodar, exploratória):**

| D | Entalhe (%) | Profundidade, margem mais baixa − leito (níveis) | Margens iguais às de "nunca" (%) | Nós que não entalham: foz / meio / nascente |
|---|---|---|---|---|
| 0,5 | 18,8 | 0,73 | 20,5 | 51 / 74 / 69 |
| 1 | 64,6 | 1,03 | 26,9 | 44 / 17 / 24 |
| 1,5 | 78,4 | 1,30 | 31,3 | 36 / 5 / 11 |
| 2 | 85,9 | 1,61 | 42,2 | 34 / 0 / 0 |
| 3 | 85,9 | 1,97 | 50,9 | 34 / 0 / 0 |
| 4 | 85,5 | 2,11 | 61,8 | 34 / 0 / 1 |
| nunca | 85,9 | 2,16 | 100 | 34 / 0 / 0 |

(perfil baixo; contagens somadas nas 5 sementes)

1. **Quem satura é a medida, não o vale.** O entalhe conta os nós com o leito pelo menos 1 nível abaixo das duas margens. A profundidade continua crescendo depois de D = 2 (de 1,6 para 2,2 níveis), e as margens continuam mudando: só 42% delas já estão como em "nunca". O vale fica mais fundo, mas os nós que já passavam de 1 nível continuam contando 1.
2. **Os 14% que nunca entalham são sempre os mesmos.** A partir de D = 2 são 34 nós nas 5 sementes, todos no terço da foz e todos com o leito nos dois níveis mais baixos do histograma. Perto da costa, as margens também estão nos níveis mais baixos e não há como ficarem um nível inteiro acima do leito. Com este traçado, este perfil e esta medida, 85,9% é o máximo possível.
3. **Depois de D = 2, mais atraso só custa bacia.** D = 3 e D = 4 não ganham entalhe e perdem 3,8 e 6,2 p.p. de bacia. **D = 2 é o menor atraso que atinge o entalhe máximo**, ou seja, o ponto eficiente da troca.
4. **Perfil terreno:** o entalhe satura em cerca de 37% e a profundidade em cerca de 0,6 nível. Ali o leito pedido fica só cerca de 0,1 (≈ 1 nível) abaixo do terreno natural, então o limite é o próprio perfil: as falhas se espalham pelo rio inteiro, com mais casos na nascente.

**Conferência nas imagens** (semente 239, perfil baixo, `terrain.png`):
- D = 1: vale escuro e difuso, sem canal nítido.
- D = 2: canal dentro de um corredor escuro.
- D = 4 e "nunca": canal cada vez mais marcado, com o entorno mais claro (corredor menor, vale mais fundo).
- Junto à foz, no alto da imagem ao lado do mar, tudo é escuro e o canal não se destaca, o que bate com as falhas concentradas ali.

**Consequência para o experimento 2:** acima de D = 2 o entalhe não melhora mais nesta medida. Para passar no critério, o que precisa subir é a **bacia**, de 32,7% para pelo menos 52,8%, sem perder o entalhe já obtido.

## Experimento 2: canal com margem semeada

### Desenho (fixado antes de rodar; sem ajuste depois de ver os resultados)

O leito continua como no canal D = 2 (reservado, cota pedida, liberado 2 níveis depois). Acrescenta-se uma **faixa de margem**: os nós fora da costa e fora do leito cuja distância ao traçado está em um intervalo fixo.
- Os nós da faixa são reservados como o leito.
- Cada um recebe como alvo a caixa do histograma do ponto mais próximo do traçado, mais um deslocamento de caixas.
- Quando o crescimento atinge o alvo, o nó **entra na frente na hora**, sem atraso. A ideia é que o terreno passe a crescer da faixa para fora, com as encostas inclinadas para o rio.

| Variante | Faixa (distância ao traçado) | Alvo da faixa | Ideia |
|---|---|---|---|
| A (`faixa-20-40-n1`) | 20 a 40 m | caixa do leito + 1 | "Segundo rio" um degrau acima do leito, colado às margens medidas |
| B (`faixa-60-100-n0`) | 60 a 100 m | caixa do leito | Vale largo fora da zona medida, como o mapa P da referência |

Opção na linha de comando: `--seed-band interno,externo,deslocamento` (ex.: `20,40,1`), só no modo `channel`. Sem a opção, o programa se comporta como antes. Isso é conferido comparando nó a nó com as execuções publicadas antes de rodar a bancada.

Rodada: A e B, com D = 2, perfis baixo e terreno, sementes 239–243 (20 execuções). A comparação direta é com o canal D = 2 das mesmas sementes. O critério de drenagem é o mesmo do artigo.

### Previsões (registradas antes de implementar e rodar)

**Variante A (20–40 m, +1 caixa):**
- **Entalhe:** a faixa fica exatamente 1 nível acima do leito, e a parte de 40–60 m nasce da faixa, então tem altura maior ou igual. A média das margens deve ficar a pelo menos 1 nível do leito na maior parte do rio. Previsão: **70 a 90%**, perfil baixo. O risco é o limiar: com exatamente 1 nível de diferença, qualquer margem abaixo derruba o nó.
- **Bacia:** sobe em relação a D = 2 (32,7%), porque as encostas além da faixa passam a nascer dela. Risco principal: a água pode chegar à faixa e correr **ao longo dela**, em paralelo ao leito, até a costa perto da foz, sem passar pelo leito. Isso acontece se a faixa de 0–20 m entre a faixa e o leito tiver senhas maiores que as da faixa. Previsão: **entre 32,7 e 52,8%**, sem alcançar a referência.
- **Critério:** **não passa** (bacia abaixo da referência).

**Variante B (60–100 m, mesma caixa do leito):**
- **Entalhe:** cai em relação a D = 2. A faixa externa, na altura do leito, faz parte da zona de 40–60 m nascer dela com cotas baixas e rebaixa a média das margens. Previsão: **40 a 80%**.
- **Bacia:** pode subir pouco ou até cair. A faixa forma duas linhas baixas paralelas ao rio, a cerca de 80 m de cada lado, que tendem a drenar sozinhas até a costa. Previsão: **25 a 45%**.
- **Critério:** **não passa**.

**Perfil terreno:** as mesmas direções, com efeitos menores, porque o leito pedido fica só cerca de 1 nível abaixo do terreno natural.

**Hipótese de mecanismo testada:** a bacia de D = 2 é pequena porque nada faz o terreno ao redor crescer **a partir do rio** depois do entalhe. Se A aumentar a bacia mantendo o entalhe, a hipótese ganha força. Se a bacia não subir, a água está escapando por outro caminho (por exemplo, pela própria faixa), e os mapas de drenagem devem mostrar onde.

### Resultados (29/11/2026)

Rodada: 20 execuções com `APPISO_BUILD_SUBDIR=build-experimentos bash scripts/experiment-band.sh`, código do commit `d108a89`. Antes da rodada, uma regressão confirmou que, sem a opção, D = 2 semente 239 sai idêntico ao publicado, nó a nó. Nenhuma ativação forçada. A faixa tem cerca de 110 nós em A e cerca de 245 em B.

**Resultado não previsto: as faixas criaram poças.**

| Variante | Poças por execução (sementes 239–243) | Todas na faixa? | Terreno que drena para poças (perfil baixo) |
|---|---|---|---|
| A (20–40 m, +1) | 17, 13, 22, 17, 19 | sim | 24,1% |
| B (60–100 m, +0) | 43, 42, 42, 44, 48 | sim | 68,1% |

Isso quebra a garantia do artigo-base: todo nó com um vizinho mais baixo, sem bacias endorreicas. Com isso, falha uma das travas do critério. O `drainage.py` passou a registrar as poças (a água para nelas) em vez de interromper a análise. Nas execuções sem poças, os valores não mudaram (conferido: 0 diferenças nas colunas existentes).

**Previsão × resultado:**

| Medida (perfil baixo) | D = 2 | A previsto | A real | B previsto | B real |
|---|---|---|---|---|---|
| Entalhe (%) | 85,9 | 70–90 | **26,3** ❌ | 40–80 | 40,3 ✅ (no limite) |
| Bacia do rio (%) | 32,7 | 32,7–52,8 | **21,8** ❌ | 25–45 | **4,6** ❌ |
| Passa no critério? | não | não | não ✅ (bacia e trava de poças) | não | não ✅ (bacia e trava de poças) |

Perfil terreno:
- **A:** entalhe 31,9% (D = 2: 36,7%), bacia 23,1% (D = 2: 23,3%), 15,3% do terreno drenando para poças.
- **B:** entalhe 0,4%, bacia 4,6%, 59,5% do terreno drenando para poças.

A hipótese de mecanismo não pôde ser testada como planejado: a faixa piorou a bacia em vez de melhorar, porque a água para nas poças antes de chegar ao rio.

**Conferência nas imagens** (semente 239, perfil baixo; terreno + escoamento, faixa em laranja, poças em vermelho):
- **A:** os afluentes do leste terminam nas poças da faixa, ao lado do rio, sem entrar nele.
- **B:** a faixa em U, a 60–100 m, é uma fileira de poças que recolhe as encostas dos dois lados; quase nenhuma água chega ao rio.
- **D = 2:** os afluentes chegam ao rio na parte de baixo.

**Por que as poças aparecem (análise feita depois de rodar):** um nó da faixa recebe a senha quando o contador atinge o alvo dele. Se nesse momento nenhum vizinho tem senha ainda, ele fica com a senha **menor que a de todos os vizinhos**, ou seja, vira uma poça. O leito não tem esse problema por construção: é uma corrente que começa na costa e tem alvos crescentes da foz para a nascente, então o vizinho a jusante de cada nó do leito já tem senha menor. A faixa não está ligada a nada mais baixo. A garantia do artigo vale para um crescimento que **sempre parte de nós já definidos**. Qualquer semente isolada, ativada só pelo contador, pode quebrá-la.

**Por que o entalhe de A caiu:** a faixa fixa as margens (20–40 m) exatamente 1 nível acima do leito, e a parte de 40–60 m nasce dela com senhas logo em seguida, ou seja, no mesmo nível. A média das margens fica em torno de 1 nível acima do leito, bem no limiar da medida. Basta um nó um pouco mais baixo para o leito deixar de contar como entalhado. Esse risco tinha sido apontado na previsão, mas o tamanho do efeito não.

**Lição para o próximo desenho:** qualquer semente nova precisa estar **ligada a algo mais baixo** quando for ativada, como acontece com o leito. Caminhos possíveis, que ainda dependem de decisão:
- ativar um nó da faixa só quando ele já tiver um vizinho com senha (sementes "ancoradas");
- ligar a faixa ao leito por corredores transversais com alvos crescentes, do leito para a faixa.

## Experimento 3: faixa ligada ao leito por corredores ("pente")

### Desenho (fixado antes de implementar e rodar)

Mesmas faixas do experimento 2 (A: 20–40 m, +1 caixa; B: 60–100 m, +0 caixa), mais **corredores transversais** que ligam o leito à faixa, como os dentes de um pente.

1. **Corredores:** nós a menos de `interno` metros do traçado cuja posição ao longo do rio (comprimento de arco da projeção no traçado) fica a até 1 raio da discretização (≈ 6 m) de um múltiplo de **50 m**. São faixas estreitas, perpendiculares ao rio, a cada 50 m.
2. **Alvo desejado:**
   - faixa: caixa do leito no ponto mais próximo + deslocamento, como no experimento 2;
   - corredor: interpolado entre a caixa do leito e a da faixa, proporcional à distância ao traçado (arredondado para baixo).
3. **Regra que impede poças:** uma busca em largura parte dos nós do leito e percorre só os nós de corredor e de faixa vizinhos no grafo. Cada nó alcançado recebe como alvo o **maior** entre o alvo desejado e o alvo de quem o alcançou + 1 senha. Assim, todo nó semeado tem um vizinho com alvo estritamente menor, que é ativado antes e recebe senha menor. Nós de corredor ou de faixa **não alcançados** pela busca não são semeados e são contados.
4. Corredor e faixa são reservados e entram na frente na hora, como no experimento 2. O leito continua com D = 2.

Opção: `--seed-band interno,externo,deslocamento,espaçamento` (quarto valor = espaçamento dos corredores, em metros). Com `espaçamento = 0` ou sem o quarto valor, o comportamento é o do experimento 2. Antes de rodar, conferir que:
- sem a opção, D = 2 continua idêntico ao publicado;
- com `20,40,1` (sem corredores), a semente 239 reproduz a execução do experimento 2.

Variantes: `pente-20-40-n1` (A + corredores) e `pente-60-100-n0` (B + corredores), D = 2, perfis baixo e terreno, sementes 239–243 (20 execuções).

### Previsões (registradas antes de implementar e rodar)

- **Poças: zero** nas duas variantes, por construção. Qualquer poça indica erro de implementação, não resultado.
- **A + corredores (`pente-20-40-n1`):**
  - Entalhe: continua baixo, **20 a 40%**. A faixa é a mesma do experimento 2 (margens a cerca de 1 nível, no limiar), e os corredores ficam a menos de 20 m do traçado, fora da zona usada pela medida.
  - Bacia: sobe em relação a A sem corredores (21,8%) e a D = 2 (32,7%). A água que chega à faixa passa a escoar por ela até o corredor mais próximo e por ele até o leito. Previsão: **35 a 55%**.
  - Critério: **provavelmente não passa** (bacia abaixo de 52,8%), mas é a primeira variante com chance.
- **B + corredores (`pente-60-100-n0`):**
  - Entalhe: **0 a 30%**. A região entre o leito e a faixa nasce da faixa e dos corredores, na caixa do leito.
  - Bacia: sobe muito em relação a B (4,6%). O terreno fora da faixa nasce dela, como o vale do mapa P na referência, e a faixa drena pelos corredores até o leito. Previsão: **40 a 65%**.
  - Critério: **pode passar.** A trava de entalhe exige só "maior ou igual ao da referência", que é 0%. Se passar, a leitura correta é que o critério aceita uma variante que capta como a referência mas sem entalhe: isso aponta uma fraqueza do critério, não uma solução para a troca.
- **Perfil terreno:** as mesmas direções, com efeitos menores no entalhe.

### Resultados (29/11/2026)

Rodada: 20 execuções, com `APPISO_BUILD_SUBDIR=build-experimentos VARIANTS='pente-20-40-n1:20,40,1,50 pente-60-100-n0:60,100,0,50' bash scripts/experiment-band.sh`, código do commit `7a91df0`.

Conferido antes de rodar:
- sem a opção, D = 2 sai idêntico ao publicado;
- com `20,40,1`, a semente 239 sai idêntica ao experimento 2.

Na rodada, nenhuma ativação forçada. Corredores:
- A: cerca de 16 nós;
- B: cerca de 60 nós, com 0 a 2 nós não alcançados por execução.

Em B, a cadeia ao longo da faixa empurrou alguns alvos até cerca de 600 senhas acima do desejado, ou seja, até cerca de 2 níveis; os valores ficam registrados em `run_info.txt`, no campo `band_max_target_shift`. Isso decorre da regra fixada antes de rodar, não de um ajuste.

**Previsão × resultado:**

| Medida | D = 2 | A + pente previsto | A + pente real | B + pente previsto | B + pente real |
|---|---|---|---|---|---|
| Poças | 0 | 0 | **0** ✅ | 0 | **0** ✅ |
| Entalhe, perfil baixo (%) | 85,9 | 20–40 | 30,9 ✅ | 0–30 | 3,6 ✅ |
| Bacia, perfil baixo (%) | 32,7 | 35–55 | 47,0 ✅ | 40–65 | 62,3 ✅ |
| Critério, perfil baixo | não | provavelmente não | **não** ✅ (bacia −5,8 p.p.) | pode passar | **passa** ✅ (bacia +9,5 p.p.; acima da referência em 4 de 5 sementes) |
| Entalhe, perfil terreno (%) | 36,7 | menor | 24,9 ✅ | menor | 0,4 ✅ |
| Bacia, perfil terreno (%) | 23,3 | maior | 39,6 ✅ | maior | 50,3 ✅ |
| Critério, perfil terreno | não | — | não (−13,2 p.p.) | — | não (−2,6 p.p.; 3 de 5 sementes abaixo) |

Todas as previsões se confirmaram.

**`pente-60-100-n0` é a primeira variante a passar no critério (perfil baixo).** Ela passa com entalhe de 3,6%, como a previsão antecipava. A trava de entalhe ("maior ou igual ao da referência") vale 0% e não impede uma variante que capta como a referência sem entalhar. Leitura correta: os corredores **resolvem a captação**, mas não a troca. O critério precisa de uma trava de entalhe mais forte, a ser fixada antes de novos experimentos e nunca aplicada retroativamente a este.

**O pente desloca a fronteira da troca.** Comparando com a curva do atraso (experimento 1) no mesmo entalhe:
- **A + pente** (entalhe 30,9%) capta 47,0%. Na curva do atraso, esse entalhe fica entre D = 0,5 (18,8% / 43,6%) e D = 0,75 (47,5% / 42,2%), com bacia de cerca de 43%. Ganho: cerca de **+4 p.p.**
- **B + pente** (entalhe 3,6%) capta 62,3%. Perto de D = 0 (0,4% / 49,2%) a curva dá cerca de 48%. Ganho: cerca de **+14 p.p.**, e acima da própria referência.

**Conferência nas imagens** (semente 239, perfil baixo; faixa em laranja, corredores em verde):
- **A + pente:** os afluentes do leste agora atravessam a faixa e chegam ao rio. Sem corredores, eles terminavam nas poças.
- **B + pente:** a faixa em U recolhe as encostas, e a água desce pelos corredores até o leito. Os "dentes" do pente aparecem como linhas de escoamento. O interior da faixa fica baixo e plano, por isso não há entalhe.

**Leitura do mecanismo (exp. 3):** a hipótese do experimento 2 ganha força. A bacia de D = 2 é pequena porque nada liga o relevo ao redor ao leito. Ligações com alvos crescentes do leito para fora fazem a água chegar ao rio. O entalhe, porém, depende de as margens ficarem bem acima do leito, e nas duas variantes as margens ficam perto do nível do leito: no limiar (A) ou na mesma caixa (B).

## Experimento 4: confirmação do pente B no segundo traçado

### Desenho (fixado antes de rodar)

Pergunta: a captação do `pente-60-100-n0` acima da referência se repete em outro rio?

- **Entradas:** o segundo traçado do estudo do colega (`experiments/confirm/perfil-baixo.csv`, o mesmo rio deslocado lateralmente em até 40 m) e o mapa P dele (`experiments/confirm/proba.png`). Os dois arquivos foram conferidos contra os hashes do `manifest.json` antes de rodar: iguais.
- **Condições:**
  - controle (P uniforme);
  - referência (`baseline` com `--probability-map experiments/confirm/proba.png`);
  - canal D = 2;
  - `pente-60-100-n0` (`--seed-band 60,100,0,50`, D = 2).
  - Perfil baixo, sementes 239–243: 20 execuções.
- **Mesmo código e mesmos parâmetros do experimento 3**, sem nenhum ajuste.
- **Saída:** `results/experiment-confirm/perfil-baixo/`. Tabela com `python3 scripts/summary.py baixo experiment-confirm`, que usa a referência do próprio segundo traçado.

### Previsões e definição de "resultado bom" (antes de rodar)

- **Poças:** zero no pente, por construção.
- **Bacia:** o pente fica acima da referência, como no traçado original (62,3 contra 52,8). Previsão: diferença média **positiva**, com o pente acima da referência em **pelo menos 3 das 5 sementes**.
- **Entalhe do pente:** baixo, **0 a 15%**. D = 2 entalha bem (70 a 90%), como no estudo do colega para este traçado (85,0% nos nós).
- **Bacia de D = 2:** bem abaixo da referência, de novo.
- **Resultado bom (decide se seguimos para o experimento 5, pente com faixa 2 níveis acima):** zero poças **e** bacia média do pente maior ou igual à da referência do segundo traçado. Se a bacia ficar abaixo, a captação do experimento 3 não se confirmou e o próximo passo é discutido antes de qualquer variante nova.

### Resultados (29/11/2026)

Rodada: 20 execuções com `APPISO_BUILD_SUBDIR=build-experimentos bash scripts/experiment-confirm.sh`. O script confere os hashes dos insumos antes de rodar. Nenhuma ativação forçada. No pente, de 1 a 4 nós da faixa por execução não foram alcançados pela busca (registrados). Tabela completa: `results/summary/perfil-baixo-experiment-confirm.md`.

| Condição (segundo traçado) | Entalhe (%) | Bacia (%) | Caminho (%) | Rede (%) | Poças |
|---|---|---|---|---|---|
| Controle | 0,4 | 31,1 | 39,6 | 22,0 | 0 |
| Referência (mapa P próprio) | 0,0 | 60,6 | 91,0 | 63,4 | 0 |
| Canal D = 2 | 85,0 | 37,0 | 100,0 | 84,0 | 0 |
| Pente B | 7,3 | 63,2 | 100,0 | 75,4 | 0 |

Bacia por semente (239 → 243):

| Condição | 239 | 240 | 241 | 242 | 243 |
|---|---|---|---|---|---|
| Referência | 61,4 | 54,6 | 73,2 | 56,5 | 57,3 |
| Pente B | 59,5 | 73,9 | 61,1 | 62,3 | 59,3 |

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças | 0 ✅ |
| Bacia do pente acima da referência na média | +2,6 p.p. (63,2 contra 60,6) ✅ |
| Pente acima da referência em ≥ 3 de 5 sementes | 3 de 5 ✅ (abaixo em 239 e 241) |
| Entalhe do pente entre 0 e 15% | 7,3% ✅ |
| D = 2 entalha de 70 a 90% | 85,0% ✅. É igual ao valor do estudo do colega para este traçado (85,0%): reprodução independente, em outra máquina. |
| Bacia de D = 2 bem abaixo da referência | 37,0% contra 60,6% ✅ |

- **Resultado bom: sim.** Zero poças e bacia média do pente acima da referência. Pelo critério de drenagem do artigo, o pente B também **passa** no segundo traçado (+9,0 / +12,0 / +2,6 p.p.).
- **Ressalva:** a vantagem diminuiu, de +9,5 p.p. no traçado original para +2,6 p.p., e em 2 das 5 sementes o pente ficou abaixo. A captação do pente fica **no nível da referência**, não claramente acima dela.
- O entalhe continua praticamente ausente. Passar no critério vem de novo da trava fraca de entalhe.

**Conferência nas imagens** (semente 239, `drainage.svg`):
- Referência: um vale guiado pelo mapa P recolhe os afluentes ao longo do traçado.
- Pente B: um vale baixo e mais largo em volta do rio, com afluentes dos dois lados chegando ao leito.

## Critério revisado (decidido em 29/11/2026, antes do experimento 5)

A trava de entalhe do critério original ("maior ou igual ao da referência") vale 0%, porque o rio da referência não entalha. Com isso, uma variante sem entalhe passa, como o pente B nos experimentos 3 e 4. **A partir do experimento 5**, vale uma trava a mais:

- **entalhe nos nós ≥ metade do entalhe do canal D = 2 no mesmo perfil e nas mesmas sementes** (perfil baixo: ≥ 43,0%, com D = 2 = 85,9%; perfil terreno: ≥ 18,4%, com D = 2 = 36,7%).

As outras exigências não mudam: as três medidas de drenagem maiores ou iguais às da referência, zero poças e erro no leito menor ou igual ao da referência. A trava nova **não é aplicada de volta** aos experimentos 1 a 4. Nas tabelas ela aparece numa coluna separada ("critério revisado"), só para comparação.

## Experimento 5: pente A com a faixa 2 níveis acima do leito

### Desenho (fixado antes de rodar)

`pente-20-40-n2`: o mesmo pente A do experimento 3 (faixa a 20–40 m, corredores a cada 50 m, D = 2), mas com a faixa **2 caixas** acima do leito (`--seed-band 20,40,2,50`). Os corredores ficam interpolados: +0 caixa até 10 m e +1 caixa de 10 a 20 m. A regra de alvo crescente (sem poças) é a mesma. Perfis baixo e terreno, traçado original, sementes 239–243: 10 execuções. Mesmo código do experimento 3; não há mudança em C++.

Ideia: tirar as margens de 20–40 m do limiar (no pente A elas ficavam 1 nível acima do leito) para recuperar o entalhe, mantendo a ligação com o leito que faz a água chegar ao rio.

### Previsões e definição de "resultado bom" (antes de rodar)

- **Poças:** zero, por construção.
- **Entalhe, perfil baixo:** sobe muito em relação ao pente A (30,9%). Previsão: **60 a 85%**, acima da trava revisada (43%).
- **Bacia, perfil baixo:** um pouco abaixo da do pente A (47,0%), porque a faixa é ativada mais tarde (2 níveis) e mais terreno já terá crescido a partir da costa. Previsão: **38 a 47%**.
- **Critério revisado:** **não passa** (bacia abaixo da referência, 52,8%).
- **Comparação com a curva do atraso:** no entalhe alcançado, a bacia fica **pelo menos 3 p.p. acima** da curva do experimento 1 (interpolação linear entre os atrasos vizinhos; por exemplo, cerca de 41% no entalhe de 65% e cerca de 36% no de 78%).
- **Perfil terreno:** entalhe acima da trava (18,4%) e bacia acima da de D = 2 (23,3%).
- **Resultado bom:** zero poças, entalhe acima da trava revisada **e** bacia pelo menos 3 p.p. acima da curva do atraso no mesmo entalhe, no perfil baixo. Seria a primeira variante a melhorar a troca mantendo um entalhe relevante, mesmo sem passar no critério.

### Resultados (29/11/2026)

Rodada: 10 execuções com `APPISO_BUILD_SUBDIR=build-experimentos VARIANTS='pente-20-40-n2:20,40,2,50' bash scripts/experiment-band.sh`. Mesmo código do experimento 3. Nenhuma ativação forçada e nenhum nó não alcançado.

| Condição | Entalhe baixo (%) | Bacia baixo (%) | Entalhe terreno (%) | Bacia terreno (%) | Poças |
|---|---|---|---|---|---|
| Referência | 0,0 | 52,8 | 0,0 | 52,8 | 0 |
| Canal D = 2 | 85,9 | 32,7 | 36,7 | 23,3 | 0 |
| Pente A (+1, exp. 3) | 30,9 | 47,0 | 24,9 | 39,6 | 0 |
| **Pente A +2** | **99,6** | **39,8** | **74,9** | **26,1** | **0** |

Por semente, perfil baixo: entalhe 100 / 100 / 100 / 97,8 / 100 e bacia 40,7 / 33,3 / 40,5 / 43,6 / 40,7.

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças | 0 ✅ |
| Entalhe (baixo) de 60 a 85% | **99,6%** ❌, acima da faixa prevista: o entalhe subiu mais do que eu esperava |
| Bacia (baixo) de 38 a 47% | 39,8% ✅ |
| Critério revisado: não passa | não passa ✅ (bacia −13,1 p.p.) |
| Bacia ≥ 3 p.p. acima da curva do atraso no mesmo entalhe | A curva do atraso não chega a 99,6% de entalhe: o máximo dela é 85,9%, em D = 2, com bacia de 32,7%. Comparação conservadora com esse ponto: o pente +2 tem **mais entalhe (+13,7 p.p.) e mais bacia (+7,1 p.p.)**. Ele supera D = 2 nas duas medidas, e nenhum ponto da curva com bacia maior chega perto desse entalhe. ✅ |
| Terreno: entalhe acima de 18,4% e bacia acima de 23,3% | 74,9% e 26,1% ✅ (a bacia por pouco) |

- **Resultado bom: sim.** Zero poças e entalhe muito acima da trava revisada. É a primeira variante que **domina o canal D = 2**: tem mais entalhe e mais captação ao mesmo tempo, nos dois perfis. Ainda não passa no critério, porque a bacia fica abaixo da referência (39,8 contra 52,8 no perfil baixo).

**Por que o entalhe passou de 85,9% (análise feita depois de rodar):** no experimento 1, os 14% que nunca entalhavam eram nós perto da foz, onde as margens naturais ficam nos níveis mais baixos. A faixa reservada a 20–40 m, 2 caixas acima do leito, **impõe** margens altas também ali. O limite deixa de ser o terreno natural e passa a ser o desenho da faixa.

**Conferência nas imagens** (semente 239, perfil baixo, `drainage.svg`):
- **D = 2:** vários afluentes do leste correm para o norte, paralelos ao rio, até a costa.
- **Pente +2:** canal estreito e nítido, com paredes dos dois lados. Os afluentes do leste descem direto para o rio ao longo de todo o percurso.

**Onde estamos na troca (perfil baixo):**

| Variante | Entalhe | Bacia | Comentário |
|---|---|---|---|
| Referência | 0,0 | 52,8 | capta, não entalha |
| Pente B | 3,6 | 62,3 | capta mais que a referência, não entalha |
| Pente A +1 | 30,9 | 47,0 | meio-termo, acima da curva do atraso |
| Pente A +2 | 99,6 | 39,8 | entalha tudo, capta mais que D = 2 |
| D = 2 | 85,9 | 32,7 | ponto eficiente da curva do atraso |

## Experimento 6: outros rios (5 traçados gerados por regra)

### Os rios (gerados e congelados antes de rodar qualquer terreno)

Gerador: `scripts/make_rivers.py`. A regra completa está no cabeçalho do script e no `experiments/rivers/manifest.json`. Em resumo:
1. Terra e costa vêm do grafo de uma execução de controle já publicada.
2. As 5 fozes ficam em pontos espaçados ao longo da costa do mar.
3. Todos os rios sobem até o mesmo ponto: o nó mais distante da costa e da borda do domínio.
4. O traçado é o caminho de menor custo no grafo, com um ruído suave sorteado com semente fixa (para serpentear) e um custo maior perto da costa.
5. O perfil de cotas é o do perfil baixo original (0 na foz, 0,15 na nascente).
6. O mapa P de cada rio segue a mesma receita do segundo traçado do colega.

A regra foi corrigida duas vezes **antes de congelar**, sem nenhum terreno gerado; os detalhes estão no commit dos rios:
- A versão "seguir o gradiente da distância à costa" falhou: a borda da caixa não é costa, e o ponto mais interior fica a cerca de 324 m da costa, contra 613 m do traçado original. Com isso, os rios andavam em círculos.
- A versão "ir direto à nascente com meandros" também falhou: a reta da foz 1 atravessa a baía de mar.

O caminho no grafo resolve os dois problemas, porque fica sempre sobre a terra. Consequência: **os comprimentos variam** de rio para rio (365 a 699 m).

**Terceira correção (depois da primeira rodada, sem nenhum resultado analisado):** a primeira rodada parou na semente 240 do rio 1. O AppIso recusou a projeção ("gaps 1": dois nós consecutivos do rio não eram vizinhos no grafo daquela semente). Os rios tinham sido conferidos só contra o grafo da semente 239, e cada semente gera um grafo diferente.
- **Regra estendida:** cada rio precisa ser admissível nos grafos das **5 sementes**, com a mesma projeção do AppIso, reimplementada em `make_rivers.py`. A reimplementação foi conferida: reproduz a falha (rio 1 antigo inválido só na semente 240) e aceita o traçado original e o segundo traçado nas 5 sementes.
- **Um gerador aleatório por rio:** semente 2026 + índice da foz, para que tentativas a mais em um rio não alterem os outros.
- **Regeneração:** os 5 rios foram gerados de novo, e o rio 1 precisou de 3 tentativas. As 6 execuções já feitas foram apagadas **sem ser analisadas**: nenhuma métrica ou drenagem tinha sido calculada.
- As previsões abaixo **não mudaram**.

| Rio | Foz (x, y) | Comprimento (m) | Observação vista no desenho, antes de rodar |
|---|---|---|---|
| rio-1 | (−387, −85) | 699 | Contorna a baía pelo sul |
| rio-2 | (−196, −172) | 373 | De oeste para leste, paralelo à costa da baía |
| rio-3 | (−155, 63) | 405 | De noroeste para sudeste |
| rio-4 | (37, 154) | 365 | De norte para sul, perto do traçado original |
| rio-5 | (14, 354) | 645 | Desce pelo leste, o mais longo depois do rio 1 |

### Desenho do experimento (fixado antes de rodar)

- **Condições, para cada rio:**
  - controle;
  - referência (`baseline` com o mapa P do rio);
  - canal D = 2;
  - pente B (`--seed-band 60,100,0,50`);
  - pente +2 (`--seed-band 20,40,2,50`).
- **Sementes e total:** 239–243, ou seja, 5 rios × 5 condições × 5 sementes = 125 execuções. Mesmo código e mesmos parâmetros dos experimentos 3 a 5.
- **Saída e tabela:** saída em `results/experiment-rivers/perfil-rio-<k>/`. Tabela de cada rio, com a referência do próprio rio: `python3 scripts/summary.py rio-<k> experiment-rivers`. Visão geral: `python3 scripts/rivers_summary.py`.

### Previsões e definição de "resultado bom" (antes de rodar)

- **Poças:** zero nos dois pentes, em todos os rios.
- **Canal D = 2:** entalhe de pelo menos 60% e bacia abaixo da referência, em todos os 5 rios.
- **Pente +2:** **domina D = 2** em pelo menos 4 dos 5 rios. Dominar quer dizer entalhe maior ou igual ao de D = 2 menos 2 p.p., **e** bacia maior que a de D = 2.
- **Pente B:** bacia maior ou igual à da referência em pelo menos 3 dos 5 rios, e entalhe abaixo de 20% em todos.
- **Critério revisado:** nenhuma condição passa em pelo menos 4 dos 5 rios.
- **Resultado bom (generalização):** zero poças **e** pente +2 dominando D = 2 em pelo menos 4 dos 5 rios.
- **Incerteza declarada:** o rio 2 corre paralelo e perto da costa, onde o terreno natural é baixo, e pode se comportar de forma diferente. Os rios 1 e 5 são bem mais longos que os outros: o mesmo perfil, espalhado por um comprimento maior, dá um leito mais suave.
- (Previsões registradas no commit `a81840d`, antes da primeira rodada; mantidas sem alteração após a correção dos rios.)

### Resultados (29/11/2026)

Rodada: 125 execuções com `APPISO_BUILD_SUBDIR=build-experimentos bash scripts/experiment-rivers.sh`, com os rios do commit `456e190`. Nenhum erro e nenhuma ativação forçada. Nos pentes, de 0 a 7 nós da faixa por execução não foram alcançados pela busca (registrados). Tabelas: `results/summary/rios.md` (visão geral) e `results/summary/perfil-rio-<k>-experiment-rivers.md` (cada rio).

| Rio | Ref.: bacia | D = 2: entalhe / bacia | Pente +2: entalhe / bacia | Pente +2 domina D = 2? | Pente B: entalhe / bacia | Pente B ≥ ref.? | Poças |
|---|---|---|---|---|---|---|---|
| rio-1 | 67,4 | 28,0 / 47,3 | 89,4 / 48,3 | sim | 0,8 / 67,3 | não (−0,1) | 0 |
| rio-2 | 52,1 | 64,4 / 30,0 | 97,4 / 31,9 | sim | 0,0 / 57,5 | sim (+5,4) | 0 |
| rio-3 | 53,5 | 52,6 / 25,1 | 90,0 / 28,5 | sim | 2,9 / 50,3 | não (−3,2) | 0 |
| rio-4 | 54,1 | 62,3 / 28,5 | 97,0 / 30,3 | sim | 0,0 / 60,9 | sim (+6,8) | 0 |
| rio-5 | 71,7 | 41,1 / 47,7 | 90,3 / 51,6 | sim | 0,9 / 70,4 | não (−1,3) | 0 |

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças nos dois pentes, em todos os rios | 0 ✅ |
| D = 2: entalhe ≥ 60% em todos os rios | ❌ só em 2 de 5 (rio-1: 28,0%; rio-3: 52,6%; rio-5: 41,1%) |
| D = 2: bacia abaixo da referência em todos os rios | 5 de 5 ✅ |
| Pente +2 domina D = 2 em ≥ 4 de 5 rios | **5 de 5** ✅ |
| Pente B: bacia ≥ referência em ≥ 3 de 5 rios | ❌ 2 de 5 (nos outros, de −3,2 a −0,1 p.p.) |
| Pente B: entalhe < 20% em todos | ✅ (0,0 a 2,9%) |
| Critério revisado: nenhuma condição passa em ≥ 4 de 5 rios | ✅ (nenhuma passa em nenhum rio) |

- **Resultado bom (generalização): sim.** Zero poças e o pente +2 dominando D = 2 em 5 de 5 rios.
- **Ressalva importante:** a dominância vem quase toda do **entalhe** (+33 a +61 p.p.). O ganho de bacia sobre D = 2 é pequeno, de +1,0 a +3,9 p.p.; no traçado original era +7,1. Semente a semente, o pente +2 capta mais que D = 2 em 3 ou 4 das 5 sementes, não em todas.

**O que os rios novos mostram:**
1. **O entalhe de D = 2 depende do rio; o do pente +2 não.**
   - D = 2 vai de 28% a 64%. Ele é mais baixo nos rios longos (1 e 5), onde o mesmo perfil fica espalhado e o leito pedido não fica um nível inteiro abaixo das margens naturais em boa parte do percurso.
   - O pente +2 fica entre 89% e 97% em todos os rios, porque **impõe** as margens 2 níveis acima do leito em vez de depender do terreno natural, como no experimento 5.
2. **A captação do pente B fica no nível da referência**, sem ser superior: de −3,2 a +6,8 p.p., em média +1,5 p.p. É o mesmo quadro do segundo traçado (+2,6). O +9,5 do traçado original foi o caso mais favorável.
3. **A troca continua.** Nenhuma condição tem entalhe relevante e bacia no nível da referência ao mesmo tempo, em nenhum dos 7 traçados testados (original, segundo e os 5 novos).

**Conferência nas imagens** (rio-1, semente 239, `drainage.svg`):
- **D = 2:** o leito quase não aparece. A água do sul desce para o rio, e a faixa entre o rio e a baía escoa direto para o mar.
- **Pente +2:** canal escuro e nítido, com paredes claras dos dois lados ao longo de todo o rio; os afluentes do sul descem para ele.

## Experimento 7: pente duplo (margens altas perto do leito + faixa baixa longe)

### Desenho (fixado antes de implementar e rodar)

`pente-duplo`: duas faixas ao mesmo tempo, com corredores a cada 50 m; o leito continua com D = 2.
- **Faixa interna:** 20 a 40 m do traçado, 2 caixas acima do leito, como no pente +2. Faz as margens altas, para o entalhe.
- **Faixa externa:** 60 a 100 m do traçado, na caixa do leito, como no pente B. Recolhe as encostas, para a captação.
- **Corredores:** a cada 50 m ao longo do rio, de 0 até 60 m do traçado, na caixa do leito. A faixa externa fica a 60 m, então o corredor dela vai de 0 a 60 m. Onde um corredor cruza a faixa interna, **o corredor tem precedência**: a parede é cortada a cada 50 m, como um afluente atravessando a margem. Sem isso, a busca de alvos crescentes empurraria a faixa externa para cima da interna (+2), e a água da faixa externa não teria por onde descer até o leito.
- **Sem poças:** a mesma regra do experimento 3 (busca em largura a partir do leito, alvo = maior entre o desejado e o de quem o alcançou + 1).
- **Linha de comando:** `--seed-band` pode ser repetida: `--seed-band 20,40,2,50 --seed-band 60,100,0,50`. Regras de combinação:
  - corredor vence faixa;
  - onde corredores de faixas diferentes se sobrepõem, vale o menor alvo desejado;
  - com uma faixa só, o comportamento é exatamente o dos experimentos 2, 3 e 5. Isso será conferido com `repro-experimentos.sh verificar` antes de rodar.
- **Rodada:** traçado original, perfis baixo e terreno, sementes 239–243 (10 execuções). Se o resultado for bom, o próximo passo é repetir nos 5 rios.

### Previsões e definição de "resultado bom" (antes de implementar e rodar)

- **Poças:** zero.
- **Entalhe, perfil baixo:** **60 a 95%**. Fica abaixo dos 99,6% do pente +2 porque:
  - os corredores cortam a parede interna a cada 50 m;
  - a zona de 40–60 m nasce em parte da faixa externa e dos corredores, mais baixos.
- **Bacia, perfil baixo:** **45 a 60%**. A faixa externa recolhe as encostas, como no pente B (62,3%), mas parte da água de 40–60 m pode correr pela faixa interna até um corredor.
- **Critério revisado:** **pode passar** (exige entalhe ≥ 43,0% e bacia ≥ 52,8%). A previsão central é a bacia perto de 52%, ou seja, na fronteira: passar ou não é incerto.
- **Perfil terreno:** entalhe ≥ 18,4% (trava revisada) e bacia acima da de D = 2 (23,3%).
- **Resultado bom:** passar no critério revisado no perfil baixo, com zero poças. Se passar, repetir nos 5 rios. Se não passar, registrar onde ficou: em que lado da fronteira e por quanto.

### Resultados (29/11/2026)

Rodada: 10 execuções com `APPISO_BUILD_SUBDIR=build-experimentos VARIANTS='pente-duplo:20,40,2,50+60,100,0,50' bash scripts/experiment-band.sh`, código do commit `bcc9e80`.
- Antes de rodar, a regressão confirmou que, com uma faixa só, tudo fica idêntico aos experimentos anteriores (11 de 11).
- Nenhuma ativação forçada e nenhum nó não alcançado.
- A faixa externa empurrou alguns alvos até cerca de 690 senhas (cerca de 2,8 níveis) acima do desejado (`band_max_target_shift`), pela regra de alvo crescente.

| Condição | Entalhe baixo (%) | Bacia baixo (%) | Entalhe terreno (%) | Bacia terreno (%) | Poças |
|---|---|---|---|---|---|
| Referência | 0,0 | 52,8 | 0,0 | 52,8 | 0 |
| Canal D = 2 | 85,9 | 32,7 | 36,7 | 23,3 | 0 |
| Pente B | 3,6 | 62,3 | 0,4 | 50,3 | 0 |
| Pente +2 | 99,6 | 39,8 | 74,9 | 26,1 | 0 |
| **Pente duplo** | **80,0** | **53,9** | **64,9** | **43,5** | **0** |

Por semente, perfil baixo:
- entalhe: 61,7 / 76,0 / 86,0 / 82,6 / 93,5;
- bacia: 53,4 / 50,8 / 54,7 / 55,1 / 55,8, contra a referência 51,4 / 45,2 / 54,5 / 57,4 / 55,5.

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças | 0 ✅ |
| Entalhe (baixo) de 60 a 95% | 80,0% ✅ |
| Bacia (baixo) de 45 a 60% | 53,9% ✅ |
| Critério revisado: pode passar, na fronteira | **passa** ✅: caminho +14,8, rede +28,8 e bacia **+1,1 p.p.** |
| Terreno: entalhe ≥ 18,4% e bacia acima de D = 2 (23,3%) | 64,9% e 43,5% ✅. Não passa no critério (bacia −9,4 p.p.). |

- **Resultado bom: sim.** É a **primeira variante que passa no critério revisado**: entalhe relevante (80,0%, contra a trava de 43,0%) **e** bacia no nível da referência, sem poças.
- **Ressalvas:**
  1. A folga na bacia é pequena: +1,1 p.p. na média, com desvio padrão de 2,0 (pente) e 4,8 (referência). Em 1 das 5 sementes (242) o pente fica abaixo da referência (55,1 contra 57,4).
  2. No perfil terreno, não passa.
  3. Foi testado só no traçado original; os 5 rios são o próximo passo previsto no desenho.
  4. O entalhe varia bastante entre sementes (61,7 a 93,5%), porque os corredores cortam as paredes e a zona de 40–60 m mistura alturas.

**Conferência nas imagens** (semente 239, perfil baixo, `drainage.svg`):
- **Pente duplo:** um vale largo e escuro (a faixa externa) com o canal dentro, margens mais claras junto ao leito (a faixa interna) e afluentes do leste entrando no vale até o rio.
- **Artefato visível:** perto da nascente, a faixa interna forma um **anel elevado** em volta da ponta do rio, e a água contorna esse anel. É um efeito da faixa fechar em volta da extremidade do traçado.
- **Referência:** vale guiado pelo mapa P, sem paredes.

## Experimento 8: pente duplo nos outros traçados

### Desenho (fixado antes de rodar)

Mesmo pente duplo do experimento 7 (`--seed-band 20,40,2,50 --seed-band 60,100,0,50`, D = 2), sem nenhum ajuste, rodado nos traçados já congelados:
- os 5 rios do experimento 6 (`experiments/rivers`);
- o segundo traçado do experimento 4 (`experiments/confirm`).

São 6 traçados × 5 sementes (239–243) = 30 execuções, perfil baixo. As outras condições (controle, referência, D = 2, pentes) já existem nesses traçados e **não são refeitas**. A comparação usa a referência de cada traçado e o critério revisado, com a trava de entalhe igual à metade do entalhe de D = 2 naquele traçado.

### Previsões e definição de "resultado bom" (antes de rodar)

- **Poças:** zero em todos os traçados.
- **Entalhe:** de 60 a 95% em todos, acima da trava revisada de cada traçado (de 14 a 43%).
- **Bacia:** no traçado original, o pente duplo captou cerca de 8 p.p. a menos que o pente B (53,9 contra 62,3). Nos 6 traçados, o pente B ficou de −3,2 a +6,8 p.p. em relação à referência. Se a diferença se repetir, o pente duplo fica **abaixo da referência na maioria dos traçados**. Previsão: bacia maior ou igual à referência em **no máximo 2 dos 6**.
- **Critério revisado:** passa em **0 a 2 dos 6** traçados.
- **Resultado bom (a aprovação do experimento 7 se generaliza):** passar no critério revisado em pelo menos 4 dos 6 traçados. A previsão acima diz que isso **não** deve acontecer. Se não acontecer, a conclusão é que a aprovação no traçado original foi um caso favorável, dentro da variação entre sementes.

### Resultados (29/11/2026)

Rodada: 30 execuções.
- Comandos: `CONDITIONS=pente-duplo bash scripts/experiment-rivers.sh` e `CONDITIONS=pente-duplo bash scripts/experiment-confirm.sh`, com `APPISO_BUILD_SUBDIR=build-experimentos`. As outras condições desses traçados não foram refeitas.
- Nenhum erro e nenhuma ativação forçada. De 0 a 3 nós da faixa por execução não foram alcançados pela busca.
- Tabela: `results/summary/rios.md`, seção "Pente duplo nos traçados".

| Traçado | Ref.: bacia | Trava de entalhe | Pente duplo: entalhe / bacia | Bacia − ref. (p.p.) | Sementes com bacia ≥ ref. | Passa? |
|---|---|---|---|---|---|---|
| original (exp. 7) | 52,8 | 42,9 | 80,0 / 53,9 | +1,1 | 4 de 5 | **sim** |
| segundo traçado | 60,6 | 42,5 | 64,3 / 59,6 | −1,0 | 2 de 5 | não |
| rio-1 | 67,4 | 14,0 | 63,2 / 62,6 | −4,8 | 0 de 5 | não |
| rio-2 | 52,1 | 32,2 | 69,8 / 48,1 | −4,1 | 1 de 5 | não |
| rio-3 | 53,5 | 26,3 | 60,2 / 48,9 | −4,5 | 0 de 5 | não |
| rio-4 | 54,1 | 31,2 | 70,0 / 53,2 | −1,0 | 1 de 5 | não |
| rio-5 | 71,7 | 20,5 | 67,6 / 68,2 | −3,5 | 1 de 5 | não |

Nos 6 traçados novos, as outras exigências do critério passam todas:
- zero poças;
- entalhe acima da trava;
- caminho da água sobre o traçado e leito na rede de canais acima da referência;
- erro no leito menor que o da referência.

**Só a bacia falha**, de 1,0 a 4,8 p.p. abaixo da referência.

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças | 0 ✅ |
| Entalhe de 60 a 95% | 60,2 a 70,0% ✅ (no limite de baixo) |
| Bacia ≥ referência em no máximo 2 de 6 traçados | 0 de 6 ✅ |
| Passa no critério revisado em 0 a 2 de 6 | 0 de 6 ✅ |
| Resultado bom (≥ 4 de 6): não deve acontecer | não aconteceu ✅ |

**Conclusão:** a aprovação do experimento 7 **não se generaliza**. Ela foi um caso favorável do traçado original, com +1,1 p.p. de folga, dentro da variação entre sementes. Ainda assim, o pente duplo fica **perto** da referência em todos os 7 traçados (de −4,8 a +1,1 p.p.) **com** entalhe de 60 a 80%, contra 0% da referência. Nenhuma outra variante chegou tão perto das duas coisas ao mesmo tempo. Em todos os traçados, ele capta de 1,4 a 9,5 p.p. a menos que o pente B, que não entalha.

**Conferência nas imagens** (rio-1, semente 239, `drainage.svg`):
- **Pente duplo:** a faixa externa ao sul vira um **córrego paralelo** ao rio, que recolhe os afluentes e só entra no rio por alguns corredores. A faixa entre o rio e a baía escoa para o mar.
- **Referência:** as encostas dos dois lados descem direto para um único vale ao longo do traçado.

**Por que perde captação (exploratório, observado no mapa):** a água que chega à faixa externa precisa correr ao longo dela até um corredor. No caminho, uma parte sai para a costa pela ponta da faixa ou pelos lados abertos, em vez de entrar no rio.

## Experimento 9: pente duplo fechado na foz, com corredores a cada 25 m

### Diagnóstico que motiva o desenho (exploratório, sobre os resultados do experimento 8)

Para onde vai a água do terreno no pente duplo, em média nas 5 sementes (perfil baixo, % do terreno):

| Traçado | Chega ao rio (bacia) | Passa pela faixa externa e sai na costa a menos de 150 m da foz | Passa pela faixa externa e sai na costa longe da foz | Não passa pela faixa nem pelo rio |
|---|---|---|---|---|
| original | 53,9 | 11,6 | 0,2 | 34,3 |
| segundo | 59,6 | 8,8 | 0,0 | 31,6 |
| rio-1 | 62,6 | 0,2 | 0,5 | 36,7 |
| rio-2 | 48,1 | 7,0 | 0,0 | 44,9 |
| rio-3 | 48,9 | 0,5 | 0,2 | 50,4 |
| rio-4 | 53,2 | 3,2 | 0,0 | 43,7 |
| rio-5 | 68,2 | 0,3 | 0,4 | 31,2 |

(Faixa externa, nesta conta: nós de faixa a 50 m ou mais do leito.)

A água que a faixa externa perde sai **perto da foz**, onde a faixa encosta na costa. Longe da foz, a perda é praticamente nula. Nos rios 1, 3 e 5, quase nada se perde pela faixa: o que falta para a bacia é água que nunca passa por ela.

### Desenho (fixado antes de implementar e rodar)

`pente-duplo-fechado`: o pente duplo do experimento 7 com duas mudanças, as que foram propostas como "opção 1".
1. **Faixa externa fechada na foz:** os nós da faixa externa a menos de 60 m da costa recebem alvo de 2 caixas acima do leito, em vez de na caixa do leito. Isso forma uma **barragem** na ponta da faixa junto ao mar, e a água recolhida pela faixa precisa entrar no rio pelos corredores.
2. **Corredores a cada 25 m**, em vez de 50 m, nas duas faixas.

Linha de comando: a opção ganha dois valores opcionais, `interno,externo,deslocamento,espaçamento,distância-da-costa,deslocamento-perto-da-costa`. A variante fica `--seed-band 20,40,2,25 --seed-band 60,100,0,25,60,2`. Sem os novos valores, o comportamento é o de antes; isso será conferido com `scripts/verify_runs.py` antes de rodar. A distância à costa é a distância ao nó de costa mais próximo.

Rodada: os 7 traçados de uma vez (original, segundo e os 5 rios), perfil baixo, mais o perfil terreno do original, sementes 239–243: 40 execuções.

### Previsões e definição de "melhorou" (antes de implementar e rodar)

- **Poças:** zero.
- **Bacia:** sobe onde a perda pela foz era grande; muda pouco onde não era.
  - Ganho previsto sobre o pente duplo: original +3 a +10 p.p.; segundo +3 a +8; rio-2 +2 a +6; rio-4 +1 a +3.
  - Nos rios 1, 3 e 5: entre −2 e +2 p.p.
- **Entalhe:** cai em relação ao pente duplo, porque com corredores a cada 25 m as paredes são cortadas duas vezes mais. Previsão: **45 a 80%**, acima da trava revisada em todos os traçados.
- **Critério revisado:** passa em **2 a 4 dos 7** traçados (original e segundo prováveis; rio-2 e rio-4 incertos; rios 1, 3 e 5 não).
- **"Melhorou" em relação ao pente duplo:** passar em pelo menos 3 dos 7 traçados (o pente duplo passou em 1), **e** bacia média nos 7 traçados pelo menos 2 p.p. acima da do pente duplo, com zero poças e entalhe acima da trava em todos. Se não melhorar, o próximo passo combinado é a opção 2: medir a drenagem no terreno interpolado.

### Resultados (29/11/2026)

Rodada: 40 execuções, código do commit `a65e096`. Antes de rodar, a regressão completa confirmou que, sem os campos novos, tudo fica idêntico (285 de 285). Nenhum erro, nenhuma ativação forçada e nenhum nó não alcançado. Comandos:
```bash
VARIANTS='pente-duplo-fechado:20,40,2,25+60,100,0,25,60,2' bash scripts/experiment-band.sh
CONDITIONS=pente-duplo-fechado bash scripts/experiment-rivers.sh
CONDITIONS=pente-duplo-fechado bash scripts/experiment-confirm.sh
```

| Traçado | Ref.: bacia | Trava | Pente duplo: entalhe / bacia | **Fechado: entalhe / bacia** | Bacia: fechado − duplo | Passa (fechado)? |
|---|---|---|---|---|---|---|
| original | 52,8 | 42,9 | 80,0 / 53,9 | 36,7 / 60,2 | +6,3 | não (entalhe abaixo da trava) |
| segundo | 60,6 | 42,5 | 64,3 / 59,6 | 48,5 / 63,8 | +4,2 | **sim** |
| rio-1 | 67,4 | 14,0 | 63,2 / 62,6 | 35,5 / 63,4 | +0,9 | não (bacia −3,9) |
| rio-2 | 52,1 | 32,2 | 69,8 / 48,1 | 34,3 / 53,5 | +5,4 | **sim** |
| rio-3 | 53,5 | 26,3 | 60,2 / 48,9 | 34,8 / 48,4 | −0,5 | não (bacia −5,1) |
| rio-4 | 54,1 | 31,2 | 70,0 / 53,2 | 52,8 / 52,8 | −0,4 | não (bacia −1,4) |
| rio-5 | 71,7 | 20,5 | 67,6 / 68,2 | 36,8 / 69,0 | +0,9 | não (bacia −2,7) |

- Passa em **2 de 7** traçados (o pente duplo passava em 1). Bacia média nos 7: **58,7%**, contra 56,3% do pente duplo (+2,4 p.p.). Zero poças em todos.
- Perfil terreno do original: entalhe 42,5% e bacia 57,0%, contra 64,9% e 43,5% do pente duplo e bacia de 52,8% da referência.

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças | ✅ |
| Ganho de bacia onde a perda pela foz era grande: original +3 a +10, segundo +3 a +8, rio-2 +2 a +6, rio-4 +1 a +3 | original +6,3 ✅; segundo +4,2 ✅; rio-2 +5,4 ✅; rio-4 −0,4 ❌ |
| Rios 1, 3 e 5: de −2 a +2 p.p. | +0,9 / −0,5 / +0,9 ✅ |
| Entalhe de 45 a 80%, acima da trava em todos | ❌ de 34 a 53%; abaixo da trava no original (36,7 contra 42,9) |
| Passa em 2 a 4 dos 7 | 2 ✅ (mas não os previstos: o original falhou pelo entalhe; o rio-2 passou) |

- **Melhorou? Não**, pela definição registrada antes de rodar. Passa em 2 traçados (o mínimo era 3), e o entalhe fica abaixo da trava no original. Só a condição da bacia média (+2,4 p.p., mínimo +2) foi cumprida.
- **O que funcionou:** o diagnóstico estava certo. Fechar a faixa junto à costa recuperou a água perdida pela foz exatamente onde ela se perdia (original, segundo e rio-2).
- **O que custou:** os corredores a cada 25 m cortam as paredes da faixa interna duas vezes mais. O entalhe caiu de 60–80% para 34–53%, muito mais do que eu previa. A troca entre entalhe e captação apareceu de novo, agora dentro do próprio pente.
- **Conferência nas imagens** (original, semente 239): o vale largo continua, mas as paredes viram blocos separados pelos corredores. Perto da foz, a água do leste agora entra no rio em vez de seguir para a costa. O anel elevado em volta da nascente continua.

Conforme combinado, como não melhorou, o próximo passo é a **opção 2: medir a drenagem no terreno interpolado**.

## Experimento 10: drenagem no terreno interpolado (depressões preenchidas, como em SIG)

### Pergunta

Até aqui, toda a drenagem foi medida no **grafo**, com 12 alturas e uma garantia de não haver poças. O terreno que se vê, porém, é o **campo interpolado** de 512 × 512 pontos (cerca de 2 m por ponto), exportado pela instrumentação do colega (`field.bin`). As conclusões dos experimentos 1 a 9 valem nesse terreno?

### Desenho (fixado antes de implementar e medir)

Por execução, sobre o `field.bin` e a máscara de terra (`domain.bin`):
1. **Saídas:** os pontos de mar (fora da máscara). A borda da caixa **não** é saída, como no grafo, onde a borda da caixa não é costa.
2. **Preenchimento de depressões** pelo método *priority-flood* com ε (Barnes, Lehman e Mulla, 2014; ❓ referência a conferir antes de citar). A partir do mar, cada ponto de terra é elevado, se preciso, até ficar ε acima do vizinho por onde é alcançado. Assim, todo ponto tem um caminho estritamente descendente até o mar, que atravessa as depressões. ε = 10⁻⁶ da amplitude de alturas do campo.
3. **Direção do escoamento D8** (O'Callaghan e Mark, 1984): cada ponto envia a água para o vizinho, entre os 8, de maior declive (diferença de altura dividida pela distância).
4. **Acumulação:** quantos pontos drenam por cada ponto.
5. **Rio no campo:** os pontos a até 6 m (cerca de 1 raio da discretização) da linha que liga os nós do leito do grafo, em ordem.
6. **As mesmas três medidas** do critério, adaptadas:
   - caminho da água sobre o traçado: fração do percurso, de cada ponto do rio até o mar, a até 20 m do rio;
   - rio na rede de canais: fração dos pontos do rio com acumulação de pelo menos 1% dos pontos de terra, a mesma proporção dos 30 nós no grafo;
   - bacia do rio: fração dos pontos de terra cujo caminho passa por um ponto do rio antes do mar.
7. **Medida descritiva:** fração da terra que estava dentro de depressões, isto é, que precisou ser elevada. Mostra o tamanho do problema das poças, sem entrar nas comparações.
   - **Correção de nome (29/11/2026, achada pelo teste `tests/test_field_drainage.py`):** a medida conta também áreas planas, que o ε eleva para criar a descida. Passou a se chamar "terra elevada pelo preenchimento" (`raised_pct` no CSV, antes `depression_pct`). Os valores não mudaram; nas variantes com faixa, que têm áreas de uma altura só, parte do número vem dos planos.

**Condições** (perfil baixo, sementes 239–243), nos 7 traçados: controle, referência, D = 2, pente B, pente +2 (não existe no segundo traçado), pente duplo e pente duplo fechado.

As execuções do traçado original feitas com o executável antigo (controle, referência e D = 2) não têm `field.bin`. Elas serão **geradas de novo** com o executável atual, só para exportar o campo. Antes de copiar o campo, `nodes.csv` precisa sair idêntico ao publicado; nada mais nessas pastas muda.

Script: `scripts/field_drainage.py`.

### Previsões (registradas antes de implementar e medir)

1. **Depressões:** em todas as condições, uma parte relevante da terra fica em depressões antes do preenchimento: **5 a 30%**. O colega encontrou cerca de 14% de pontos sem descida até o mar numa execução D = 2.
2. **As conclusões do grafo se mantêm no campo preenchido:**
   - (a) a bacia de D = 2 fica abaixo da referência em **pelo menos 6 dos 7** traçados;
   - (b) o pente +2 capta mais que D = 2 em **pelo menos 4 dos 6** traçados em que existe;
   - (c) o pente duplo fica mais perto da referência que D = 2 (menor diferença absoluta de bacia) em **pelo menos 6 dos 7**;
   - (d) a bacia no grafo e no campo tem correlação de Pearson **≥ 0,7** sobre todos os pares (traçado, condição).
3. **Valores absolutos:** a bacia no campo difere da do grafo em **até 15 p.p.** na maioria dos pares. O rio no campo é uma faixa estreita de cerca de 12 m, e o D8 pode correr ao lado dela sem tocá-la, o que tende a reduzir a bacia.
4. **Conclusão:** se (a) a (d) valerem, as conclusões dos experimentos 1 a 9 valem também no terreno que se vê. Se alguma falhar, registrar qual e em que traçados.

### Resultados (29/11/2026)

**Execução:**
- Campos das 15 execuções antigas do traçado original exportados com `python3 scripts/export_fields.py` (controle, referência e D = 2). Os nós saíram idênticos aos publicados em todas, antes de copiar o campo.
- Medição de 240 execuções com `python3 scripts/field_drainage.py`, que gera `results/summary/drenagem-campo.csv` e `.md`.
- **Correção de implementação feita durante o teste, antes da rodada completa:** pontos de terra junto ao mar sem vizinho mais baixo passam a escoar para o mar. O campo interpolado sobre o mar nem sempre é baixo, e esses pontos são as saídas de onde o preenchimento começa. Na execução de teste isso não mudou nenhum valor, e na rodada completa ficaram 0 pontos sem destino.

**Bacia no campo / bacia no grafo** (% do terreno, média das 5 sementes):

| Traçado | Controle | Referência | D = 2 | Pente B | Pente +2 | Pente duplo | Duplo fechado |
|---|---|---|---|---|---|---|---|
| original | 26,1 / 32,7 | 53,9 / 52,8 | 32,5 / 32,7 | 15,1 / 62,3 | 37,8 / 39,8 | 42,0 / 53,9 | 57,2 / 60,2 |
| segundo | 24,6 / 31,1 | 57,3 / 60,6 | 35,7 / 37,0 | 13,6 / 63,2 | — | 48,7 / 59,6 | 59,3 / 63,8 |
| rio-1 | 37,2 / 39,1 | 63,1 / 67,4 | 44,5 / 47,3 | 25,2 / 67,3 | 45,3 / 48,3 | 46,4 / 62,6 | 59,5 / 63,4 |
| rio-2 | 19,3 / 16,2 | 51,7 / 52,1 | 29,8 / 30,0 | 22,8 / 57,5 | 29,4 / 31,9 | 41,4 / 48,1 | 50,6 / 53,5 |
| rio-3 | 6,0 / 6,9 | 51,4 / 53,5 | 23,7 / 25,1 | 16,7 / 50,3 | 26,6 / 28,5 | 28,3 / 48,9 | 34,3 / 48,4 |
| rio-4 | 9,1 / 11,6 | 53,9 / 54,1 | 26,8 / 28,5 | 33,1 / 60,9 | 28,1 / 30,3 | 36,8 / 53,2 | 48,5 / 52,8 |
| rio-5 | 34,9 / 36,1 | 67,5 / 71,7 | 43,2 / 47,7 | 13,5 / 70,4 | 48,8 / 51,6 | 61,3 / 68,2 | 64,7 / 69,0 |

Diferença campo − grafo, média por condição:

| Condição | Média | Faixa |
|---|---|---|
| Controle | −2,4 | −16,2 a +9,1 |
| Referência | −1,9 | −16,1 a +9,8 |
| D = 2 | −1,7 | −9,2 a +6,2 |
| Pente +2 | −2,4 | −6,0 a +1,3 |
| Duplo fechado | −5,3 | −48,6 a +0,2 |
| Pente duplo | −12,8 | −45,5 a +5,8 |
| **Pente B** | **−41,7** | **−67,9 a −3,6** |

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| 1. Terra em depressões antes do preenchimento: 5 a 30% | ❌ de 0,4 a 4,4% de terra elevada pelo preenchimento (inclui áreas planas; ver a correção de nome acima). Menos de 1% em controle, referência, D = 2 e pente +2; de 1 a 4% nas variantes com faixa baixa. |
| 2a. D = 2 abaixo da referência em ≥ 6 de 7 | 7 de 7 ✅ |
| 2b. Pente +2 acima de D = 2 em ≥ 4 de 6 | 5 de 6 ✅ |
| 2c. Pente duplo mais perto da referência que D = 2 em ≥ 6 de 7 | 7 de 7 ✅ |
| 2d. Correlação grafo × campo ≥ 0,70 | ❌ 0,59 sobre os 48 pares |
| 3. Diferença de até 15 p.p. na maioria dos pares | 38 de 48 ✅ |

**Análise exploratória (feita depois de medir):** a correlação baixa vem toda das variantes com faixa baixa.
- Só com controle, referência, D = 2 e pente +2 (27 pares), a correlação é **0,99**.
- Sem o pente B (41 pares), é 0,95.

**Conferência nas imagens** (semente 239, traçado original, `drainage-field.svg` = rede de escoamento no campo):
- **Referência:** padrão natural, com afluentes descendo até o vale ao longo do traçado, como no grafo.
- **Pente B:** a faixa baixa, com 40 m de largura, vira o **vale de verdade** no campo. Dois canais largos, um de cada lado, recolhem toda a água e a levam ao mar junto à foz. O rio no meio quase não recebe nada.
- **Pente duplo:** do lado leste, a faixa externa vira um canal paralelo que leva a água até a costa junto à foz, sem passar pelo rio.
- Nas duas variantes aparecem linhas retas longas. São áreas planas (a faixa tem uma altura só), onde o preenchimento com ε dirige a água em linha reta: é um artefato conhecido do tratamento de áreas planas.

**O que isso mostra:**
1. **Para referência, controle, D = 2 e pente +2, as conclusões do grafo valem no terreno que se vê:** os números ficam a cerca de 2 p.p. e a ordem entre as condições é a mesma.
2. **A captação do pente B e parte da do pente duplo são um efeito do grafo** que não sobrevive à interpolação.
   - No grafo, os corredores com 1 nó de largura (cerca de 12 m) ligam a faixa ao leito. Na interpolação por isolinhas, estruturas tão estreitas quase somem, enquanto a faixa larga vira um vale.
   - O mesmo vale para o leito: um canal com 1 nó de largura é fraco no campo. Por isso a "bacia do rio" depende de o relevo ao redor descer para ele, e não só de o grafo ligá-lo.
3. **O pente duplo fechado resiste melhor:** −5,3 p.p. em média, porque a barragem e os corredores mais densos levam a água ao leito. No campo, ele capta mais que a referência no original (57,2 contra 53,9) e no segundo traçado (59,3 contra 57,3). Mesmo assim, ele não passa no critério revisado por causa do entalhe nos nós.
4. **"Rio na rede de canais" não serve no campo como foi definido:** de 0 a 14%, contra 50 a 90% no grafo. O rio no campo é uma faixa de cerca de 12 m, mas só a linha central acumula água. Fica registrado como limitação da adaptação dessa medida.

**Limitações deste experimento:**
- O resultado das variantes com áreas planas depende do tratamento escolhido para elas: priority-flood com ε, que dirige a água pela ordem de preenchimento. Um tratamento de áreas planas como o de Garbrecht e Martz (1997) poderia mudar esses números.
- O rio no campo foi definido como uma faixa de 6 m em volta da linha do leito. Uma faixa mais larga captaria mais.

**Próximos passos possíveis:**
- Exigir que as estruturas semeadas sejam largas o bastante para sobreviver à interpolação: corredores com mais de um nó, ou medir também no campo antes de aceitar uma variante.
- Usar a drenagem no campo como critério principal.

## Experimento 11: critério no terreno e reavaliação das variantes já rodadas

### Critério no terreno (decidido em 29/11/2026; vale daqui em diante e é aplicado às variantes já rodadas)

Uma condição **passa no critério no terreno** de um traçado se, na média das sementes 239–243:
1. **bacia do rio no campo ≥ a da referência no campo**;
2. **caminho da água sobre o traçado no campo ≥ o da referência no campo**;
3. **entalhe nos nós ≥ metade do de D = 2** no mesmo traçado, e ≥ o da referência (trava revisada);
4. **zero poças no grafo** (garantia do método);
5. **erro no leito (nós) ≤ o da referência**.

A medida "rio na rede de canais" sai do critério no terreno: o experimento 10 mostrou que, adaptada como foi, ela não funciona no campo. O entalhe continua sendo medido nos nós; uma medida de entalhe no campo, em cortes transversais como a do colega, fica para depois.

**Transparência:** este critério foi definido **depois** de ver a bacia no campo das condições principais (experimento 10). Para elas, a reavaliação não é um teste novo, só uma reorganização. Os testes de verdade, com previsão registrada, são as variantes ainda não medidas no campo (abaixo) e o experimento 12.

### Desenho

Reavaliar no terreno **todas as variantes do perfil baixo**, nos traçados em que foram rodadas. São as 7 condições do experimento 10 nos 7 traçados, mais as variantes do traçado original ainda não medidas no campo:
- D = 0 (`reserve`), `passive` e o canal sem liberação (`channel`);
- D = 0,25 / 0,5 / 0,75 / 1 / 1,5 / 3 / 4;
- faixas soltas A e B (experimento 2);
- pente A (experimento 3).

As execuções antigas que não têm campo são exportadas com `export_fields.py`, que confere os nós antes. Script do critério: `scripts/criterion_field.py`, que gera `results/summary/criterio-campo.md`. O perfil terreno fica fora: o critério oficial é avaliado no perfil baixo.

### Previsões para as variantes ainda não medidas no campo (antes de medir)

- **Curva do atraso (D = 0 a 4, "nunca"):** a bacia no campo fica a até 5 p.p. da do grafo em cada atraso. Essas variantes não têm faixa, e o experimento 10 mostrou que D = 2 bate com o grafo.
- **`passive` e D = 0:** idem, a até 5 p.p.
- **Faixas soltas A e B:** no grafo, elas tinham poças. No campo, com as depressões preenchidas, a água que parava nas poças passa a escoar. Mesmo assim, a faixa larga vira vale, como no pente B. Previsão: faixa A de 15 a 40%, faixa B de 5 a 25%, abaixo da referência.
- **Pente A** (corredores de 1 nó): a bacia no campo cai de 5 a 25 p.p. em relação ao grafo (47,0%).
- **Veredito:** nenhuma variante passa no critério no terreno em mais de 2 dos 7 traçados. O pente duplo fechado deve passar no segundo traçado, onde tem bacia 59,3 contra 57,3 e entalhe 48,5 acima da trava de 42,5, e falhar no original pelo entalhe.

### Resultados do experimento 11 (29/11/2026)

**Execução:**
- 50 execuções antigas do traçado original ganharam o campo com `python3 scripts/export_fields.py -j 5`. Todas saíram com nós idênticos aos publicados antes da cópia: D = 0,25 a 4, sem liberação, `reserve` e `passive`.
- Medição: `python3 scripts/field_drainage.py`.
- Critério: `python3 scripts/criterion_field.py`, que gera `results/summary/criterio-campo.md`.

**Traçado original, perfil baixo** (bacia no campo, com a do grafo entre parênteses):

| Condição | Bacia no campo (grafo) | Bacia − ref. | Entalhe nos nós | Falha em |
|---|---|---|---|---|
| Referência | 53,9 (52,8) | — | 0,0 | — |
| D = 0 (reserve) | 47,8 (49,2) | −6,2 | 0,4 | bacia, entalhe |
| Passive | 46,9 (48,7) | −7,1 | 3,0 | bacia, entalhe |
| D = 0,25 | 43,7 (45,3) | −10,3 | 8,0 | bacia, entalhe |
| D = 0,5 | 42,3 (43,6) | −11,6 | 18,8 | bacia, caminho, entalhe |
| D = 0,75 | 40,4 (42,2) | −13,5 | 47,5 | bacia |
| D = 1 | 39,7 (41,4) | −14,2 | 64,6 | bacia, caminho |
| D = 1,5 | 34,5 (35,6) | −19,4 | 78,4 | bacia, caminho |
| D = 2 | 32,5 (32,7) | −21,4 | 85,9 | bacia, caminho |
| D = 3 | 27,8 (28,9) | −26,1 | 85,9 | bacia, caminho |
| D = 4 | 24,5 (26,5) | −29,5 | 85,5 | bacia, caminho |
| Sem liberação | 11,6 (12,5) | −42,4 | 85,9 | bacia, caminho |
| Faixa A (exp. 2) | 45,0 (21,8) | −9,0 | 26,3 | bacia, entalhe, poças |
| Faixa B (exp. 2) | 4,1 (4,6) | −49,8 | 40,3 | bacia, caminho, entalhe, poças |
| Pente A | 44,9 (47,0) | −9,0 | 30,9 | bacia, entalhe |
| Pente B | 15,1 (62,3) | −38,8 | 3,6 | bacia, caminho, entalhe |
| Pente +2 | 37,8 (39,8) | −16,1 | 99,6 | bacia |
| Pente duplo | 42,0 (53,9) | −12,0 | 80,0 | bacia |
| Duplo fechado | 57,2 (60,2) | +3,3 | 36,7 | entalhe |

**Em quantos traçados cada condição passa no critério no terreno** (as tabelas de todos os traçados estão em `criterio-campo.md`): **nenhuma** passa em nenhum traçado, exceto o **pente duplo fechado, que passa no segundo traçado** (1 de 7). Nos outros traçados, ele falha pela bacia (rios 1, 2, 3, 4 e 5) ou pelo entalhe (original).

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Curva do atraso, D = 0 e passive: campo a até 5 p.p. do grafo | ✅ todas de −0,2 a −2,0 p.p. |
| Faixa A no campo de 15 a 40% | ❌ 45,0%. Sem as poças, a água que parava nelas escoa, e parte chega ao rio. |
| Faixa B no campo de 5 a 25% | ❌ por pouco: 4,1% |
| Pente A: campo de 5 a 25 p.p. abaixo do grafo | ❌ só −2,1 p.p. A faixa do pente A fica colada ao leito (20–40 m), um degrau acima dele, e no campo forma a encosta do vale em vez de um vale separado. |
| Nenhuma variante passa em mais de 2 dos 7 traçados | ✅ no máximo 1 |
| Duplo fechado passa no segundo e falha no original pelo entalhe | ✅ |

**Leitura:**
- No terreno, **só as faixas baixas e largas mudam de figura**: pente B, pente duplo e a faixa B. Tudo o que não cria um vale paralelo ao rio dá quase o mesmo número no grafo e no campo.
- Pelo critério no terreno, a troca é a mesma do grafo. As variantes que entalham (D ≥ 0,75, pentes +2 e duplo) captam de 12 a 30 p.p. menos que a referência. As que captam bem (D = 0, passive, duplo fechado no original) quase não entalham.
- O único "passa" é o pente duplo fechado no segundo traçado, com folga de +2,1 p.p. na bacia.

## Experimento 12: pente com corredores largos

### Desenho (fixado antes de implementar e rodar)

O experimento 10 mostrou que corredores de 1 nó (cerca de 12 m) somem na interpolação. Aqui os corredores ficam **largos**: meia-largura de **20 m**, ou seja, cerca de 40 m de largura (3 nós), a cada **100 m** ao longo do rio. O espaçamento maior compensa a largura, para não cortar demais as paredes.

Duas variantes, nos 7 traçados (perfil baixo, sementes 239–243, D = 2): 2 × 7 × 5 = 70 execuções.
- **`pente-largo-B`:** faixa externa a 60–100 m, na caixa do leito, com os corredores largos. Testa se a captação do pente B pode ser real no terreno.
- **`pente-duplo-largo`:**
  - faixa interna a 20–40 m, 2 caixas acima do leito, sem corredores próprios;
  - faixa externa a 60–100 m, na caixa do leito, com os corredores largos e a barragem na foz do experimento 9 (a menos de 60 m da costa, 2 caixas acima).

Linha de comando: a opção ganha um sétimo valor, a meia-largura dos corredores em metros. Sem ele, a meia-largura continua igual a 1 raio da discretização, como antes; isso será conferido com `verify_runs.py`.
- `pente-largo-B`: `--seed-band 60,100,0,100,0,0,20`
- `pente-duplo-largo`: `--seed-band 20,40,2 --seed-band 60,100,0,100,60,2,20`

**Critério principal:** o critério no terreno do experimento 11. O critério no grafo também é registrado.

### Previsões e definição de "resultado bom" (antes de implementar e rodar)

- **Poças:** zero.
- **`pente-largo-B`:**
  - bacia no campo bem acima da do pente B no campo (cerca de 13–33%), entre **35 e 60%**;
  - perda campo − grafo **menor que 20 p.p.** em média (o pente B perdia 42);
  - entalhe abaixo de 20%: **não passa**, pela trava de entalhe.
- **`pente-duplo-largo`:**
  - entalhe de **40 a 80%**, porque os corredores largos cortam a parede interna a cada 100 m;
  - bacia no campo de **45 a 65%**;
  - perda campo − grafo menor que 10 p.p. em média;
  - passa no critério no terreno em **1 a 4 dos 7** traçados.
- **Resultado bom:** `pente-duplo-largo` passar no critério no terreno em **pelo menos 4 dos 7** traçados. Seria a primeira variante a passar de forma robusta, e no terreno que se vê.

### Resultados do experimento 12 (29/11/2026)

**Execução:**
- 70 execuções, código do commit `a82e59d`. Antes de rodar, a regressão completa confirmou que, sem o sétimo valor, tudo fica idêntico (325 de 325). Teste rápido: zero poças.
- Comandos:
  ```bash
  PROFILES=baixo VARIANTS='pente-largo-B:60,100,0,100,0,0,20 pente-duplo-largo:20,40,2+60,100,0,100,60,2,20' bash scripts/experiment-band.sh
  CONDITIONS='pente-largo-B pente-duplo-largo' bash scripts/experiment-rivers.sh
  CONDITIONS='pente-largo-B pente-duplo-largo' bash scripts/experiment-confirm.sh
  python3 scripts/field_drainage.py && python3 scripts/criterion_field.py
  ```
- Nenhum erro e nenhuma ativação forçada. De 0 a 3 nós da faixa por execução não foram alcançados pela busca.

**Bacia no campo (grafo entre parênteses), perfil baixo:**

| Traçado | Referência | Pente B | **Pente largo B** | Pente duplo | **Duplo largo** | Entalhe do duplo largo (trava) |
|---|---|---|---|---|---|---|
| original | 53,9 | 15,1 (62,3) | 24,6 (68,0) | 42,0 | 47,2 (66,4) | 26,3 (42,9) |
| segundo | 57,3 | 13,6 (63,2) | 22,2 (69,3) | 48,7 | 46,2 (66,1) | 25,4 (42,5) |
| rio-1 | 63,1 | 25,2 (67,3) | 42,0 (67,4) | 46,4 | 62,4 (65,3) | 27,8 (14,0) |
| rio-2 | 51,7 | 22,8 (57,5) | 15,2 (55,4) | 41,4 | 26,9 (51,6) | 20,6 (32,2) |
| rio-3 | 51,4 | 16,7 (50,3) | 29,6 (53,1) | 28,3 | 42,5 (49,6) | 17,2 (26,3) |
| rio-4 | 53,9 | 33,1 (60,9) | 22,8 (55,0) | 36,8 | 44,5 (54,3) | 15,3 (31,2) |
| rio-5 | 67,5 | 13,5 (70,4) | 43,6 (70,8) | 61,3 | 60,8 (69,9) | 22,7 (20,5) |

**Previsão × resultado:**

| Previsão | Resultado |
|---|---|
| Zero poças | ✅ |
| Pente largo B: bacia no campo de 35 a 60% | ❌ de 15 a 44% (só os rios 1 e 5 na faixa) |
| Pente largo B: perda campo − grafo menor que 20 p.p. | ❌ −34,1 em média (o pente B perdia −41,7) |
| Pente largo B não passa (entalhe abaixo de 20%) | ✅ (entalhe de 0 a 3%) |
| Duplo largo: entalhe de 40 a 80% | ❌ de 15 a 28%. Corredores de 40 m a cada 100 m tiram cerca de 40% da parede interna. |
| Duplo largo: bacia no campo de 45 a 65% | ❌ parcialmente: 4 de 7 na faixa; de 27 a 62% |
| Duplo largo: perda campo − grafo menor que 10 p.p. | ❌ −13,2 em média (o pente duplo perdia −12,8) |
| Duplo largo passa em 1 a 4 dos 7 | ❌ 0 de 7 |
| **Resultado bom (≥ 4 de 7)** | ❌ **não** |

**Conferência nas imagens** (duplo largo, original, semente 239, `drainage-field.svg`):
- As paredes viram blocos separados pelos corredores largos, que aparecem como manchas escuras largas.
- O canal principal se afasta do traçado: o caminho sobre o traçado no campo cai para 48%.
- Perto da foz, a água do lado oeste sai pela faixa externa até a baía.
- Continuam as linhas retas das áreas planas.

**Leitura:**
- **Alargar os corredores não salva os pentes no terreno.**
  - No pente largo B, a perda no campo diminuiu um pouco (de −42 para −34 p.p.), mas a faixa baixa continua virando um vale à parte.
  - No duplo largo, os corredores largos cortam a parede interna demais e o entalhe some.
- A troca reaparece de novo: o que liga o relevo ao rio (corredores) é o mesmo que destrói a parede que faz o entalhe.
- Pelo critério no terreno, **nenhuma variante das 12 rodadas passa de forma robusta**. O único "passa" continua sendo o pente duplo fechado no segundo traçado.
