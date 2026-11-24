---
title: "Controle explícito de leitos fluviais na síntese de terrenos por iso-contornos: avaliação no grafo e na superfície reconstruída"
author:
  - Lucas Santos
  - João Victor
  - Luis Fhilipe
date: "24 de novembro de 2026 — versão para revisão da equipe"
bibliography: referencias.bib
abstract: |
  A síntese de terrenos por iso-contornos oferece controle artístico por curvas, histograma de elevações e mapas de probabilidade, mas não impõe diretamente o perfil longitudinal de um rio. Investigamos uma extensão do AppIso que projeta um percurso com cotas prescritas no grafo e atrasa a propagação do crescimento a partir do leito. Avaliamos separadamente as alturas nodais e o campo reconstruído, usando erro de cota, entalhe bilateral, variação transversal e conexão à saída. Foram executados 60 casos comparativos em cinco sementes, dois perfis exploratórios e um segundo traçado congelado antes da confirmação. Nesse segundo traçado, o erro nodal médio caiu de 0,04605 na referência para 0,02405 no canal D2; entretanto, o erro no campo foi 0,03213 e 0,03525, respectivamente. Aumentar o atraso de D1 para D2 ampliou o entalhe, acompanhado de maior variação transversal. Nenhum percurso reconstruído satisfez a verificação estrita de não ascensão. Um piloto de suavização reduziu variações locais, mas introduziu células sem conexão não ascendente à costa e foi recusado. Os resultados mostram benefícios de controle nodal e limites da transferência dessas propriedades à superfície final, sem demonstrar superioridade geral ou validade hidráulica.
---

# Introdução

Na modelagem de ambientes virtuais, controlar onde um vale aparece e como seu leito se distribui em altura é uma tarefa de autoria geométrica. O objetivo não precisa ser reconstruir fielmente uma região geográfica existente: pode ser sintetizar um terreno compatível com a intenção de um artista. Entretanto, um canal visualmente reconhecível, uma linha com cotas prescritas e um percurso pelo qual a água poderia descer são propriedades distintas. A avaliação deve esclarecer qual delas o sistema efetivamente entrega.

Huftier et al. [-@huftier2026] propõem a geração e edição de terrenos baseadas em iso-contornos. Seu método combina crescimento estocástico sobre um grafo, distribuição desejada de elevações e controles espaciais. Um mapa de probabilidade pode favorecer a formação de um vale, mas não especifica diretamente a altura de cada ponto de seu leito. Na seção 6.6, os autores identificam como direção futura a incorporação de rios desenhados com elevações explícitas. Essa observação motiva a extensão investigada neste trabalho.

A implementação inicial da equipe acrescenta ao AppIso um percurso em CSV com cotas-alvo e uma política de propagação atrasada. Continuamos essa implementação preservando o método de síntese e investigando sua saída. A questão é: **como a prescrição do leito e o atraso de propagação afetam a fidelidade das cotas e a forma do canal, e quanto desse controle se conserva na superfície reconstruída?**

Nossa contribuição compreende a avaliação dessa extensão em condições pareadas, a instrumentação que permite medir o mesmo campo numérico usado na imagem e a análise de uma intervenção local nas margens. A intervenção foi recusada pelos critérios adotados; esse resultado delimita a dificuldade do problema. O escopo é um curso prescrito em um domínio de síntese. Não desenvolvemos uma rede de afluentes, uma delimitação completa de bacia hidrográfica ou um simulador de escoamento.

# Trabalho de referência e oportunidade de extensão

No método-base, um crescimento do tipo Open Eden Growth ordena os nós de uma discretização do domínio. A ordem de chegada, denominada rank, é convertida em elevações segundo um histograma. O terreno é representado por curvas de nível extraídas dessa estrutura. A representação contínua pode ser obtida por interpolação entre iso-contornos. Grafo, curvas e campo de alturas participam, portanto, de uma mesma cadeia de geração, mas não armazenam a mesma informação.

O controle por probabilidade modifica a distribuição espacial do crescimento. Ele permite favorecer determinadas configurações, incluindo vales, sem estabelecer uma função explícita de altura ao longo de uma linha. Os autores também oferecem controle por regiões e curvas desenhadas. A extensão da equipe atua em outro ponto: fornece posições e cotas para o leito antes do crescimento, permitindo investigar a prescrição de um perfil longitudinal.

O problema integra a tradição de autoria de terrenos por restrições. A geração por equação de difusão de Hnaidi et al. [-@hnaidi2010], a construção procedural de ambientes fluviais de Peytavie et al. [-@peytavie2019] e a autoria por gradientes de Guérin et al. [-@guerin2022] são referências de contexto. Não implementamos esses métodos como baselines e não realizamos uma comparação experimental entre eles. A referência quantitativa deste estudo é o fluxo do AppIso com o guia de probabilidade.

Uma distinção necessária é o alcance das garantias. Uma relação entre ranks no grafo não constitui, isoladamente, um certificado de que a interpolação produzirá uma trajetória contínua sempre descendente. A cadeia de reconstrução precisa ser verificada. Também não basta uma imagem escura ou um vale aparente para estabelecer a existência de escoamento. Esse cuidado orientou a separação das métricas do estudo.

# Extensão de autoria do canal

## Entradas e projeção no grafo

A entrada do canal é uma polilinha com colunas `x,y,elevation`, ordenada da foz para a nascente. As cotas-alvo são normalizadas no intervalo de zero a um. O domínio usado nos experimentos tem caixa XY de -500 a 500 nos dois eixos; suas unidades horizontais correspondem a metros na configuração da Figura 11. Não usamos um modelo digital de elevação geográfico como entrada fixa: o sistema sintetiza o relevo sob as restrições fornecidas.

A extensão do colega amostra o traçado em função do raio da discretização e associa as amostras a nós próximos do grafo. As cotas indicadas determinam ranks-alvo para as sementes do leito. A conversão por histograma é discreta; consequentemente, uma cota de entrada não implica um valor real arbitrário no nó resultante. Essa quantização já limita a precisão possível antes de qualquer reconstrução.

Na versão instrumentada, a entrada é verificada quanto a cabeçalho, valores finitos, faixa de coordenadas, cotas e monotonicidade da foz para a nascente. A projeção deve produzir pelo menos dois nós distintos, sem lacunas entre nós consecutivos e com distância de projeção limitada a três raios. Uma correção de perfil só é permitida quando explicitamente solicitada e registrada. Essas verificações não alteram o percurso para produzir aprovação.

## Atraso da propagação

Reservar as sementes do rio e permitir sua influência imediata não produz necessariamente o canal desejado. Por outro lado, impedir permanentemente sua propagação pode separar a evolução das margens. O colega introduziu um atraso finito para controlar quando o leito passa a influenciar o crescimento de sua vizinhança. Comparamos as configurações D1 e D2, que correspondem aos atrasos de uma e duas classes de elevação na configuração utilizada.

Esse parâmetro modifica a relação entre a formação do leito e das regiões próximas, sem procurar um caminho alternativo em um terreno pronto. A estratégia continua sendo uma síntese condicionada: as restrições do rio participam da geração do relevo. Não se trata de executar busca de caminho para descobrir um curso natural existente, nem de desenhar apenas uma linha sobre uma imagem final.

![Cadeia de geração e medição. O canal participa do crescimento; o protótipo opcional foi aplicado entre cotagem e extração de isolinhas.](figures/pipeline.pdf){width=98%}

## Reconstrução e instrumentação

Depois de converter ranks em cotas, o programa extrai as isolinhas e reconstrói o campo de alturas. Acrescentamos a exportação numérica do mesmo objeto `HeightField` utilizado para produzir o PNG. Os metadados registram dimensões, caixa, ordem de índices, escala e orientação. Uma rampa analítica variando nos dois eixos validou o vínculo entre coordenadas, valores e pixels. Isso evita estimar cotas somente pelo brilho de imagens normalizadas separadamente.

Preservamos separadamente a cota no grafo e a cota do campo amostrado na mesma posição XY. O campo usa grade de 512 por 512 amostras; seus valores são trazidos à escala normalizada para comparação. A escala vertical do editor não foi calibrada a um terreno real. Assim, a variação transversal é expressa em cota normalizada por metro horizontal, sem interpretá-la como ângulo físico ou limiar universal de naturalidade.

Também fortalecemos o controle da execução: crescimento incompleto não deve seguir para conversão como se fosse válido, e exportações novas precisam ser verificadas. Uma execução íntegra permanece distinta de uma proposta cientificamente aprovada. Os verificadores não transformam falhas de qualidade em sucesso apenas porque o programa gerou arquivos.

# Metodologia experimental

## Referência, controle e condições pareadas

Comparamos quatro condições: referência com o rio sugerido por mapa de probabilidade P, controle com probabilidade uniforme e canal explícito com D1 e D2. O CSV também fornece a linha e o alvo de medição na referência, mas não atua como semente do rio nessa condição. O histograma, a máscara e os parâmetros de discretização são mantidos; cada par usa a mesma semente. Conferimos geometria e arestas antes de interpretar diferenças como efeito do tratamento.

A fase exploratória contém dois perfis, denominados baixo e terreno, quatro condições e cinco sementes, totalizando 40 casos. Os perfis são arquivos de entrada, não duas regiões geográficas. Uma segunda fase usa o perfil baixo em outro traçado, mantendo as quatro condições e as mesmas cinco sementes: mais 20 casos. As sementes são 239 a 243. Elas variam a realização do mesmo cenário e não equivalem a cinco bacias independentes.

O segundo traçado foi congelado antes de sua geração. Ele desloca lateralmente a linha original por uma função senoidal de amplitude 40 m, preservando extremos e cotas. O sinal foi escolhido apenas pela máscara. Um mapa P acompanha esse traçado, com largura nominal efetiva de 50 m após a potência quatro e antes da quantização e do piso de pesos. Os hashes dos dois arquivos ficaram registrados antes dos resultados. A largura do guia probabilístico e a do leito nodal continuam sendo controles distintos; a comparação não os torna mecanismos geometricamente equivalentes.

## Métricas de fidelidade e forma

Para cada execução, o erro absoluto médio do leito é calculado nos nós mapeados e, separadamente, no campo amostrado nesses mesmos XY, em relação às cotas-alvo. Comparar os dois erros permite observar perdas introduzidas depois do controle nodal. As tabelas apresentam médias por execução agregadas nas cinco sementes; os gráficos de erro incluem desvio padrão. Não realizamos teste de superioridade estatística.

Para avaliar a forma, construímos cortes perpendiculares à tangente local do percurso. Eles têm passo de 2 m e alcance de 60 m para cada lado. Uma seção é excluída quando alguma amostra sai da máscara ou quando sua associação ao trecho do rio se torna ambígua. O critério de exclusão é compartilhado entre tratamentos e sua contagem permanece nos dados individuais. A porcentagem de entalhe de uma execução utiliza apenas suas seções elegíveis.

Definimos entalhe bilateral quando a média das alturas entre 20 e 60 m de cada margem fica pelo menos uma classe do histograma acima do centro. É uma medida operacional da configuração do canal. O percentil 95 da variação absoluta entre amostras consecutivas descreve as transições transversais. Uma alta taxa de entalhe não aprova margens suaves; duas margens igualmente íngremes também podem apresentar baixa assimetria entre suas médias.

## Saída e trajetória

O receptor da foz é selecionado geometricamente: o próprio nó de borda ou o vizinho de borda mais próximo, limitado a uma aresta de até três raios. O desempate usa o identificador do nó, sem consultar alturas. A extensão, quando existente, integra explicitamente o percurso verificado. Um receptor não encontrado constitui falha desse contrato, sem ampliar o limite após observar o caso.

No grafo, verificamos continuidade e ausência de subida em direção à saída. No campo, amostramos o percurso com passo de no máximo meia célula e tolerância de $10^{-6}$ em cota normalizada. Amostras ausentes e ausência de receptor impedem aprovação. Patamares são registrados separadamente: conexão sem subida não estabelece força motriz para escoamento.

Como diagnóstico complementar do piloto de margens, verificamos conexão não ascendente em grade de oito vizinhos até células terrestres adjacentes à máscara de mar. Esse teste não calcula vazão, direção física do fluxo ou evolução erosiva. Tampouco demonstra uma propriedade contínua para qualquer resolução. Sua função é detectar perda de conectividade na representação efetivamente exportada.

# Resultados

## Controle das cotas e forma do canal

A Tabela 1 reúne o perfil baixo no caso original e no novo traçado. Cada linha resume cinco sementes; os resultados completos incluem o controle e o perfil terreno. Os atrasos D1 e D2 apresentaram o mesmo erro nodal em cada configuração, mas diferiram na geometria reconstruída. Assim, parte do efeito do atraso é a formação da vizinhança, e não uma melhora adicional do alvo de cota dos nós.

| Caso e condição | MAE nós | MAE campo | Entalhe (%) | p95 |
|:--|--:|--:|--:|--:|
| Original, referência | 0,04055 | 0,03938 | 0,00 | 0,002765 |
| Original, D1 | 0,02304 | 0,03144 | 14,37 | 0,005232 |
| Original, D2 | 0,02304 | 0,03423 | 76,60 | 0,009144 |
| Novo, referência | 0,04605 | 0,03213 | 0,00 | 0,001232 |
| Novo, D1 | 0,02405 | 0,03229 | 18,63 | 0,005305 |
| Novo, D2 | 0,02405 | 0,03525 | 80,44 | 0,009122 |

Tabela 1: Médias de cinco execuções por condição. Erros em cota normalizada; p95 em cota normalizada por metro XY. O entalhe é a porcentagem média das seções elegíveis, não a fração de toda a área da máscara.

O maior entalhe com D2 foi acompanhado por maior variação transversal nos dois traçados. No perfil terreno, a tendência também apareceu: D1 teve entalhe médio de 0% e p95 de 0,002849, enquanto D2 atingiu 8,61% e 0,005462. A resposta ao atraso, portanto, depende das cotas impostas; a taxa do perfil baixo não pode ser generalizada a qualquer perfil.

O controle uniforme apresentou entalhe no campo de 0% nos grupos avaliados. Isso ajuda a distinguir o comportamento do canal daquele obtido sem o guia específico. Não significa que o critério operacional de entalhe seja uma avaliação completa da qualidade artística ou hidrográfica de um terreno.

![Compromisso entre entalhe e variação transversal no perfil baixo, para o caso original e o novo traçado. As barras representam médias de cinco sementes.](figures/compromisso.pdf){width=98%}

## Diferença entre nós e campo

No novo traçado, D2 reduziu o erro nodal médio de 0,04605 para 0,02405 em relação à referência. Entretanto, o erro médio no campo foi 0,03525 em D2 e 0,03213 na referência. Essa inversão é central: não podemos usar o ganho no grafo para afirmar vantagem na superfície final. No cenário original, D1 também apresentou menor erro no campo que D2, apesar do mesmo erro nodal.

O resultado é compatível com a existência de duas etapas de representação. As cotas discretas condicionam a extração de curvas e estas condicionam uma interpolação. Os experimentos revelam a perda de conservação das propriedades, mas não isolam causalmente cada componente da reconstrução. Em particular, não demonstram que trocar o interpolador, sozinho, resolveria o problema.

![Erro do leito em duas representações. Barras de erro indicam desvio padrão entre cinco sementes. O ganho nodal não implica menor erro do campo no novo traçado.](figures/erro-nos-campo.pdf){width=98%}

## Conexão ao receptor e não ascensão

Os canais D1 e D2 satisfizeram o contrato nodal de curso em quatro das cinco sementes de cada grupo. A semente 242 não apresentou receptor no alcance declarado. No cenário original, a referência satisfez esse contrato em quatro sementes; no novo traçado, em três. Os casos não aprovados permanecem nos relatórios, sem uma seleção posterior de receptor orientada pelas alturas.

Nenhum grupo apresentou percurso aprovado pelo teste estrito no campo. A falta de receptor em um caso e as subidas detectadas nos demais são diagnósticos distintos e não devem ser fundidos em uma taxa de falha hidráulica. O que não foi demonstrado é a conservação da trajetória prescrita como percurso não ascendente na superfície reconstruída. O resultado não prova que todo o terreno seja uma bacia fechada ou que inexista uma rota alternativa.

![Campos em escala comum e localização do percurso. A linha azul é um guia de autoria e medição, não água simulada. O terceiro painel mostra o piloto recusado.](figures/campos-e-guia.pdf){width=98%}

# Ensaio complementar de adaptação das margens

A observação das transições motivou um piloto delimitado. O operador foi aplicado entre a atribuição de cotas e a extração das isolinhas. Ele mistura o terreno original com a altura interpolada do leito em um corredor de suporte compacto, preservando nós do curso, costa e exterior do corredor. Não desloca a trajetória. Essa alteração pode modificar o histograma e invalidar argumentos de altura baseados apenas no rank original.

Fixamos antes do piloto as larguras de 30 e 60 m, o caso D2/baixo/semente 239 e os critérios de aceitação. Era necessário preservar leito e exterior, reduzir p95, não aumentar o máximo transversal, manter o entalhe acima do maior entre 80% do original e o original menos dez pontos percentuais, não aumentar a barreira longitudinal além da tolerância e não criar novas células inalcançáveis no campo. Assim, aparência mais suave não seria suficiente para aprovação.

Com 30 m, p95 caiu de 0,008683 para 0,006320 e o máximo transversal de 0,014187 para 0,010348. O entalhe mudou de 61,90% para 52,38%, dentro da retenção exigida. Leito e exterior nodais permaneceram inalterados. A distância entre distribuições acumuladas das alturas nodais foi 0,022438, evidenciando que a intervenção não é neutra para a distribuição de elevações.

Entretanto, surgiram 1.622 células novamente sem conexão não ascendente à costa no teste de grade. O total de células sem conexão passou de 37.038 para 38.568; a diferença dos totais é menor porque algumas células anteriormente inalcançáveis se recuperaram. O teste foi conferido em campos sintéticos com pico, patamar e depressão fechada. A conectividade nodal havia passado, demonstrando novamente a necessidade de medir a representação final.

O candidato de 30 m foi recusado. O de 60 m foi considerado incompatível por sete nós associados a sobreposição ambígua de trechos, antes de exportar um campo aceito como completo. Não ampliamos a busca de larguras após os resultados. O operador permaneceu desligado na confirmação e não integra a solução recomendada para uso. Esse piloto é evidência de uma limitação da intervenção estudada, não uma comparação abrangente de técnicas de suavização.

![Um corte identificado do piloto: perfil baixo, semente 239, estação 22. A curva W30 representa um candidato não aprovado. O corte ilustra o mecanismo; não substitui as medidas agregadas.](figures/perfil-transversal.pdf){width=98%}

# Discussão e limitações

A extensão permite expressar uma intenção que o mapa P não fornece diretamente: associar um perfil longitudinal ao traçado. Os resultados sustentam benefícios nodais e tornam explícito um compromisso geométrico. Maior entalhe pode ser útil para autoria, mas não é uma melhoria simultânea em suavidade, fidelidade do campo e conectividade. A seleção de D deve estar ligada à propriedade desejada e acompanhada das perdas observadas.

A avaliação tem limites de generalização. Utilizamos uma máscara, dois perfis de exploração e um novo traçado na mesma máscara. Cinco sementes fornecem repetição das condições, sem uma amostra abrangente de terrenos. D1 e D2 foram selecionados em exploração anterior; o segundo traçado confirma tendências sem transformar essa escolha em ótimo global. Também não avaliamos convergência em múltiplas resoluções.

A comparabilidade entre mapa P e leito nodal é operacional: os tratamentos usam a mesma geometria, alvo e condições controladas, mas seus mecanismos e larguras de influência diferem. O mapa do novo traçado foi construído antes dos resultados e preservado. Ainda assim, outra parametrização do guia poderia alterar as médias. Por isso a conclusão se refere às condições documentadas e não a todos os mapas possíveis.

Os cortes excluem regiões incompletas ou ambíguas. As taxas são condicionadas às seções elegíveis e podem envolver conjuntos diferentes conforme a discretização. Os extremos e contagens individuais permanecem disponíveis. O p95 resume uma distribuição local; isoladamente, não elimina descontinuidades raras nem determina se uma margem parece natural em uma aplicação.

O estudo tampouco caracteriza eficiência computacional relativa ao artigo. Tempos dependem de etapas adicionais de instrumentação, compilação, contêiner e hardware. Não realizamos um protocolo de desempenho que autorize alegar aceleração. A contribuição avaliada é controle geométrico e sua verificabilidade, acompanhados dos limites constatados.

O principal ponto de continuidade científica é a passagem das restrições nodais à superfície. Investigar esse ponto exigiria uma hipótese própria e critérios de preservação, sem reativar automaticamente o piloto recusado. Roteamento automático, Physarum e redes de drenagem constituem outros problemas e não foram implementados como parte desta contribuição.

# Reprodutibilidade e atribuição

O AppIso e o método por iso-contornos são de Huftier et al.; o canal explícito e o atraso são a extensão inicial da equipe. A instrumentação, os verificadores e os experimentos adicionais foram construídos para avaliar essa extensão. O repositório registra essas camadas separadamente. A base do colega está identificada por `8de54ec`, os insumos da confirmação foram congelados em `d47c7fd` e os relatórios consolidados foram registrados antes desta redação, até `148715a`.

A geração ocorreu em Mac arm64 com Docker/Ubuntu 26.04, Qt 6.10.2, GCC 15, CMake 4.2.3 e Mesa/Xvfb. Python 3.12.13 e uv 0.11.24 são fixados pelo mise, com dependências de figuras em lock. A compilação utilizou dois processos e cada experimento foi executado separadamente. Matplotlib foi usado nas figuras [@hunter2007].

Há 40 regressões leves e ensaios reais de integração, incluindo crescimento bloqueado e falhas de exportação. Esses testes verificam a instrumentação e a execução; não são 40 amostras científicas adicionais. Os 60 casos comparativos novos também não devem ser somados aos 135 casos históricos auditados ou aos estudos que os reaproveitaram.

Uma branch operacional enxuta acrescenta mise ao código do colega sem modificar seus geradores. Ela não contém a instrumentação do campo. Portanto, a reprodução das figuras deste artigo deve usar a branch de investigação, com o adaptador desligado nas comparações. Os arquivos volumosos locais são regeneráveis; as configurações, sementes, insumos congelados e análises possuem procedência registrada.

Ferramentas de IA auxiliaram leitura, implementação, revisão, execução dos experimentos e redação. Resultados foram conferidos por execução e verificadores. A equipe permanece responsável pela revisão final do texto, das referências, da autoria e das interpretações. A assistência de IA não é apresentada como contribuição científica autônoma.

# Conclusão

Investigamos uma extensão de autoria de leito fluvial no AppIso, vinculada à direção futura de rios com cotas explícitas do artigo-base. A prescrição melhora o controle nodal nas condições avaliadas, enquanto o atraso regula um compromisso entre entalhe e transições nas margens. O segundo traçado reproduziu essa tendência e revelou que o ganho nodal não implica menor erro na superfície.

A trajetória reconstruída não satisfez a verificação estrita de não ascensão, e a adaptação local de margens perdeu conectividade no piloto válido. Consequentemente, não afirmamos uma solução hidráulica completa, superioridade geral ou ganho de desempenho. A contribuição é uma extensão implementada e avaliada com evidências reproduzíveis que identificam tanto seu benefício quanto a fronteira de sua validade.

# Disponibilidade dos artefatos

O pacote local acompanha fontes, bibliografia, figuras e os registros em `artifacts/execucao-2026-11-21`. O comando `mise run reproduce --quick` executa uma verificação curta; a reprodução completa usa um destino novo e executa os casos em sequência. Os nomes das branches e os comandos detalhados constam dos documentos de operação. A disponibilização remota desta versão e a revisão final da equipe devem ser conferidas antes do envio; nenhuma publicação é pressuposta pelo manuscrito.

```{=latex}
\appendix
```

# Protocolo de reprodução

## Escolha da versão e dos insumos

A reprodução das medidas de superfície deve partir da branch de investigação. A branch enxuta com mise permite executar os algoritmos do colega, mas não exporta os dados numéricos necessários às mesmas figuras. Essa distinção impede interpretar uma configuração operacional equivalente como se ela já incorporasse os verificadores e o protocolo adicional. Em ambos os casos, deve-se registrar o commit efetivamente utilizado, inclusive qualquer alteração local.

Antes de gerar, é necessário conferir a máscara, o histograma, o perfil, a semente e o modo. A troca apenas do CSV de medição na referência não muda automaticamente seu mapa P: a linha indica o alvo de avaliação, enquanto o mapa participa da geração. Na confirmação, os dois insumos foram fornecidos explicitamente. O manifesto em `experiments/confirm` registra seus hashes; o lançador da bancada recusa alterações desses arquivos congelados.

## Execução e separação das saídas

O comando de diagnóstico é `mise run doctor`. No Mac, o backend Docker deve ser ativado explicitamente para compilar ou gerar, e não para consultar tabelas prontas. A receita curta `mise run reproduce --quick` compila, testa e exercita referência e D2 com a semente 239, incluindo falhas controladas. Essa receita verifica a instalação; ela não substitui a matriz de comparação com cinco sementes.

Para repetir o estudo completo, `mise run reproduce --out artifacts/repro-nova` cria uma sequência serial em destino novo. A receita contém a fase original, o piloto com rejeições declaradas e a confirmação. Os pilotos não entram como amostras extras dos grupos comparativos. Uma aprovação técnica da execução não substitui a leitura de `experimental_acceptance` no relatório do piloto. O modo de listagem `--dry-run` permite conferir os comandos antes de iniciar operações custosas.

Cada caso deve conservar seu diretório, configuração e status. Uma falha interrompe sua interpretação como resultado novo; não se deve usar a imagem restante de uma tentativa anterior. Os relatórios de integração incluem casos negativos propositais, que não devem ser agregados como terrenos científicos. As rotinas de estudo também selecionam somente os modos, perfis e sementes solicitados, evitando incluir análises antigas presentes no mesmo armazenamento.

## Reconstrução das medidas e figuras

Os arquivos de nós e arestas permitem verificar posições, ranks, cotas e projeção do curso. O campo e a máscara exportados permitem refazer amostragem longitudinal, seções transversais e conexão de grade. A análise registra hashes desses insumos; uma análise desatualizada deve ser refeita antes de comparar o candidato de margens. Esse controle evita atribuir a uma imagem as medidas calculadas para outro estado numérico.

As médias são agregadas por execução e então por grupo de cinco sementes. Esse procedimento não pondera uma semente pelo maior número de seções elegíveis. Um leitor interessado em regiões excluídas ou casos extremos deve consultar os CSVs das seções e os relatórios por caso, além das médias. As figuras usam a mesma escala normalizada quando comparam campos; o PNG exportado isoladamente utiliza normalização própria e não deve ser comparado somente por seu brilho.

Por fim, `mise run report` reconstrói os gráficos e o relatório técnico histórico a partir da execução documentada, enquanto `mise run artigo` compila este manuscrito. São tarefas distintas de geração de terrenos. O PDF e as fontes precisam corresponder à revisão escolhida pela equipe; ajustes manuais em isolinhas ou aplicação posterior de erosão produzem outro resultado e devem ser identificados como tal.
