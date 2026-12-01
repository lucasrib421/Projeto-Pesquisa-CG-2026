# Checkpoint 2: dificuldades e plano de conclusão

Situação em 11/11/2026. Resultados: [página de resultados](https://lucasrib421.github.io/Projeto-Pesquisa-CG-2026/) e [README](../README.md).

## Onde estamos

| Entrega do Checkpoint 2 | Situação |
|---|---|
| Repositório GitHub atualizado | Feito: código, scripts, resultados e histórico em camadas (`git diff original` mostra tudo o que a equipe mudou) |
| Baseline executável ou reproduzida | Feito: `bash scripts/baseline-fig11.sh` reproduz a Figura 11 do artigo, de forma idêntica a cada execução |
| Implementação da proposta | Em andamento: rio com altura do leito explícita, em cinco variantes (`reserve`, `passive`, `channel`, `channel` com atraso, mais `control`) |
| Experimento executado | Feito: 135 execuções (3 perfis de leito, 5 sementes aleatórias por configuração) |
| Resultados preliminares | Feito: o canal com atraso D = 2 entalha o leito abaixo das duas margens em 86% dos pontos, dentro de um corredor rebaixado, sem criar poças |
| Esqueleto do artigo em LaTeX | Em andamento: [definir] |

## Principais dificuldades

### 1. Fazer o código original rodar

| Dificuldade | Status |
|---|---|
| O código foi feito para Windows (MSVC): 3 erros de compilação no Linux (GCC 15 / Qt 6.10) | Resolvida: ~10 linhas de correção |
| O programa caía ao abrir: procurava as pastas `Data/` e `Images/` ao lado do executável, e o CMake só cria esse atalho no Windows | Resolvida pelo `scripts/setup.sh` |
| `GLEW Error` no WSL (Wayland) e renderização na CPU em vez da GPU | Contornada com variáveis de ambiente no `scripts/run.sh` |
| 26 caminhos com `images/` minúsculo: no Linux a imagem carregava vazia, **sem mensagem de erro** | Resolvida |
| Não havia como gerar uma figura só (o botão gera ~20 figuras, inclusive a Tabela 1 com até 500 mil pontos) | Resolvida: modo em lote `--figure 11` |
| Modos de erosão e render PBR com caminhos de shader quebrados no código original | Em aberto (fora do escopo; não afeta o experimento) |

### 2. Reprodutibilidade

A mesma entrada, com a mesma semente aleatória, gerava terrenos diferentes a cada execução. Causa: o Qt 6 embaralha a ordem dos conjuntos (`QSet`) a cada execução, e o algoritmo sorteia percorrendo um deles. Resolvida com `QT_HASH_SEED=0`: execuções repetidas geram arquivos idênticos byte a byte, o que permite registrar as sementes, como pede a disciplina.

### 3. Entender o algoritmo por dentro

- As alturas são **normalizadas entre 0 e 1** (e não metros), e o terreno tem só **12 alturas possíveis**. Isso define um erro mínimo inevitável para o leito (≈ 0,023) e mudou o formato da entrada do rio.
- A tradução do traçado do rio (pixels da imagem do artigo) para coordenadas do terreno precisou de validação: o mapa P médio nos pontos do rio ficou em 0,80, contra 0,15 no terreno todo.

### 4. Métricas que enganaram

A dificuldade que mais custou tempo. Três métricas iniciais indicavam sucesso enquanto as imagens não mostravam o rio:

| Erro | Correção |
|---|---|
| Comparava a **ordem** de chegada dos pontos, mas o terreno mostra **alturas**, e ordens diferentes podem cair na mesma altura ("rio em vale" 75% → 0% por altura) | Métricas por altura |
| Olhava só os vizinhos imediatos do rio; o efeito acontece numa faixa de 60 a 100 m | Perfil transversal (altura por distância ao rio) |
| Comparava com o método original, que já tem o vale do mapa P | Novo modo `control` (sem rio) como referência |
| Usava a média das duas margens: um lado muito alto escondia o degrau | Exige o entalhe nos dois lados e mede o degrau |

Lição aplicada: toda métrica passou a ser conferida contra as imagens antes de ser reportada.

### 5. O rio não formava vale

- Quando o rio espalha o crescimento, ele "puxa" as margens junto: forma um corredor largo e raso, sem leito entalhado. O método original do artigo faz o mesmo.
- Quando o rio nunca espalha, o leito fica entalhado, mas o rio vira uma parede e um lado fica mais alto (degrau).
- Resolvida com o **atraso de espalhamento**: com D = 2 níveis, entalhe de 86%, corredor rebaixado e sem degrau.

## Plano até a entrega (29/11)

| Período | Tarefa | Entregável | Responsável |
|---|---|---|---|
| 13–16/11 | Robustez: 10 sementes aleatórias e um segundo traçado de rio (braço direito da Figura 11) | Tabela de robustez | [definir] |
| 13–16/11 | Reduzir o tamanho dos resultados no repositório (não versionar dados que se regeneram de forma idêntica) | Repositório menor, reprodução documentada | [definir] |
| 16–21/11 | Métricas do plano original: área de drenagem e ordem de Strahler, no terreno interpolado | Script e tabela | [definir] |
| 13–24/11 | Artigo em LaTeX: introdução, trabalhos relacionados, método, experimentos, resultados, limitações | Rascunho completo | [definir] |
| 18–22/11 | (Se houver tempo) Largura do rio: semear uma faixa em volta do traçado | Variante e comparação | [definir] |
| 22–25/11 | Figuras e tabelas finais a partir dos scripts; teste de reprodução numa máquina limpa | Figuras do artigo; README revisado | [definir] |
| 26–28/11 | Revisão final do artigo e do repositório por toda a equipe | Versão final | Todos |
| 29/11 | Entrega do artigo (PDF e fontes LaTeX no GitHub) | Artigo | Todos |
| 30/11–03/12 | Slides e ensaio da apresentação final | Apresentação | Todos |

## Riscos

| Risco | Plano B |
|---|---|
| Drenagem e Strahler tomarem mais tempo que o previsto | Reportar só a área de drenagem (cálculo mais simples) e deixar Strahler como trabalho futuro |
| O segundo traçado não reproduzir o resultado de D = 2 | Reportar como limitação, com os números; resultado negativo é válido pelas regras do projeto |
| Largura do rio não caber no prazo | Fica como trabalho futuro no artigo (já está nas limitações) |
| Reprodução falhar em outra máquina | Corrigir os scripts antes de 25/11; o teste de máquina limpa está no plano para isso |
