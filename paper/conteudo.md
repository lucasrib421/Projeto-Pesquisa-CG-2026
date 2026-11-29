# Conteúdo técnico para revisão

**Rascunho de conteúdo: inserir e revisar no modelo oficial da disciplina, ainda não fornecido.**

## Escopo e resultado da execução

Este relatório interno organiza a execução de uma investigação de Computação Gráfica a partir do AppIso de Huftier et al. (2026) e da extensão de rio manual já implementada pela equipe. Não é o artigo final no modelo oficial da disciplina. O modelo não foi localizado e foi solicitado ao usuário.

O trabalho preservou a base dos autores e o percurso/cotas/atraso do colega. Foram acrescentados controle de falhas, exportação numérica, contrato de entrada/saída, medidas no campo reconstruído e um protótipo opcional de transição das margens. A cópia permaneceu local, sem remotos e fora da branch main.

Foram gerados 60 casos de comparação (40 exploratórios e 20 de confirmação), além de testes de integração e dois pilotos de largura. As análises anteriores de 135 casos publicados e de 70 casos reaproveitados não são execuções novas somáveis a esses números.

Conclusão principal: cotas nodais e imagem reconstruída precisam ser verificadas separadamente. O canal controla melhor o alvo nodal e o atraso define um compromisso de forma, mas a trajetória final não foi certificada como não ascendente. O piloto mais suave falhou no critério de conectividade do campo e permanece desligado.

## Método, autoria e representações

A malha e os ranks fazem parte do método original; o projeto não introduziu grafos em um sistema que não os possuía. A extensão do colega projeta uma linha CSV na malha, transforma suas cotas-alvo em ranks de sementes e controla quando o leito passa a propagar o crescimento.

O histograma associa as posições na ordem de crescimento às 12 classes de altura. As isolinhas são extraídas e reescaladas no editor; a reconstrução interpola distâncias a essas curvas. Por isso uma altura no grafo não é automaticamente a altura final no mesmo XY.

O arquivo field.bin preserva float64 little-endian em ordem j-major/i-fast. field.json registra caixa, dimensões, hash e transformação de escala; domain.bin registra a máscara. O mesmo HeightField produz dados e PNG16. Uma rampa h=2x+3y+7 validou eixos, valores e inversão vertical dos pixels.

A interface Qt permite editar isolinhas e explorar o terreno em 3D. O botão Generation utiliza V3 original; o rio CSV usa a extensão derivada de V1. --stay permite inspecionar o resultado, mas editar ou gerar novamente cria outra versão. O mapa rotulado Noise corresponde a P nesse pipeline.

![Figura: Método, autoria e representações](figures/pipeline.png)

## QA do ambiente e da implementação

A execução utilizou Mac arm64 e Docker Linux, Ubuntu 26.04, Qt 6.10.2, Mesa/Xvfb, GCC 15 e CMake 4.2.3. Python 3.12.13 e uv 0.11.24 são fixados pelo mise; dependências de figuras/PDF estão em uv.lock. A compilação usou dois processos e os experimentos foram seriais.

O teste da classe real criou 63 nós, sendo 27 de costa, 19 de um anel reservado e 17 interiores. O canal sem liberação do anel ficou sem frente e devolveu falha. A guarda impede a conversão de ranks incompletos; DBL_MAX é finito, portanto isfinite isoladamente não detecta a sentinela.

Os dois casos normais de integração preservaram ranks, cotas e topologia publicados. Foram testados colisão no caminho de imagem, tentativa fracassada sobre arquivos antigos, CSV malformado, NaN, faixa inválida, perfil não monotônico e reparo explícito. PNG/SVG devem ser novos e legíveis antes de complete.

As 40 regressões leves cobrem também rampa, seções analíticas, depressão fechada e operador C++ de margens. O status complete é integridade de execução, não aprovação científica. O relatório de aceitação do protótipo é separado. Falhas e tentativas preparatórias permanecem registradas nos relatórios E0-E4.

## Experimento original: forma e precisão

A bancada original fixa máscara, histograma e aproximadamente três mil nós. Cada perfil foi comparado em cinco sementes com referência P pintado, controle uniforme, D1 e D2. Os pares mantêm geometria, arestas e linha de medição. As sementes variam a discretização e o crescimento; não são cinco localidades.

No perfil baixo, o entalhe nos cortes do campo foi 14.37% em D1 e 76.60% em D2. Os p95 médios foram 0.005232 e 0.009144 cota normalizada/m. A maior incisão acompanha margens com maior variação local.

Os cortes são perpendiculares à tangente local, com passo 2 m e alcance de 60 m por lado. Cortes fora da máscara ou ambíguos são excluídos, com contagens por caso. O entalhe usa diferença de pelo menos uma classe entre o leito e médias de margens a 20-60 m. Não é um limite físico de naturalidade.

O receptor é selecionado pela geometria, uma vez por semente. A extensão máxima declarada é uma aresta de 3r; o canal satisfaz esse contrato em quatro de cinco sementes. A semente 242 não tem receptor nesse alcance. A tolerância não foi ampliada para fazer a saída passar.

![Figura: Experimento original: forma e precisão](figures/compromisso.png)

## Confirmação e resultados desfavoráveis

Uma segunda linha foi congelada antes dos resultados: deslocamento lateral de 40*sin(pi*s/L), preservando extremos e cotas. O sinal foi escolhido somente pela máscara. Um mapa P correspondente tem largura nominal efetiva de 50 m após potência quatro, antes da quantização e do piso de pesos. CSV e mapa tiveram hashes registrados no commit d47c7fd.

O novo traçado manteve o compromisso: entalhe no campo de 18.63% em D1 e 80.44% em D2. A média do erro nodal foi 0.04605 na referência e 0.02405 em D2.

Entretanto, o erro médio observado no campo foi 0.03213 na referência e 0.03525 em D2. O ganho nodal não se transfere automaticamente à reconstrução. São cinco sementes, sem inferência de superioridade estatística ou universal.

Nenhum dos percursos reconstruídos passou no teste estrito de não ascensão com amostragem de meia célula e tolerância 1e-6 normalizada. O resultado trata a linha indicada: não equivale a provar que toda a superfície seja uma bacia fechada ou que inexista outra rota de descida.

![Figura: Confirmação e resultados desfavoráveis](figures/erro-nos-campo.png)

## Protótipo local: ganho visual recusado

Foi implementada uma mistura de suporte compacto entre o terreno original e a cota interpolada do leito, com alcance W. O operador recebe o percurso pronto, protege leito/costa/exterior e atua entre cotagem e isolinhas. Altera a distribuição de alturas e não conserva automaticamente o histograma nem a garantia baseada no rank.

As larguras 30 m e 60 m e os critérios de aceitação foram fixados antes do piloto. Com W30, o p95 passou de 0,008683 para 0,006320 e o entalhe de 61,90% para 52,38%. Leito e exterior permaneceram inalterados; a distância entre CDFs nodais foi 0,022438. W60 foi rejeitado por sete pontos de sobreposição ambígua.

Apesar da redução de variação, W30 introduziu 1.622 células adicionais no conjunto sem conexão não ascendente à costa da máscara, no teste discreto de oito vizinhos. O total passou de 37.038 para 38.568, pois algumas células antigas também se recuperaram. O teste foi validado com pico, patamar e depressão sintéticos.

Esse foi o único critério de aceitação que falhou no piloto válido, e não foi dispensado após observar a melhora visual. O protótipo permanece experimental e desligado. O resultado negativo delimita a dificuldade da adaptação; não justifica trocar o gerador ou alegar correção hidráulica.

![Figura: Protótipo local: ganho visual recusado](figures/perfil-transversal.png)

## Imagens, escala e limites da evidência

As imagens abaixo usam a mesma escala normalizada e campos realmente exportados. A linha azul indica o percurso de referência; não é água simulada nem prova de existência de um canal. O PNG original é normalizado por campo, por isso brilho isolado não substitui cotas numéricas.

A escala vertical configurada no editor era 0-2500 e não está calibrada por um terreno real. O arquivo de metadados permite inverter essa transformação. A aparência de um precipício também depende da escala de apresentação, mas a comparação de variações normalizadas permanece necessária.

O teste de conexão do campo usa grade 512x512, oito vizinhos e costa da máscara. Não é prova contínua, hidrodinâmica ou análise de convergência de resolução. Planos conectados não garantem força motriz para a água. O teste do curso também não delimita uma bacia hidrográfica.

Outras limitações: uma máscara, dois perfis exploratórios e apenas um novo traçado; diferença entre largura do guia P e leito nodal; escolha exploratória de D; ausência de estudo com MDE geográfico. A contribuição defensável é controle e avaliação reproduzível do canal, acompanhados dos limites observados.

![Figura: Imagens, escala e limites da evidência](figures/campos-e-guia.png)

## Reprodução, referências e próxima revisão

O pacote inclui código, entradas congeladas, mise.toml, uv.lock, relatórios por etapa, figuras vetoriais e fontes modulares LaTeX. A reprodução rápida compila e executa a integração; a completa regenera os casos de forma serial. Dados volumosos ficam locais em datasets/ e podem ser reconstruídos.

Não foi fornecido o modelo LaTeX específico da disciplina. Este PDF é um relatório interno de revisão, e paper/conteudo.tex é um rascunho modular para inserção no modelo correto. Não substituem a entrega oficial de 8-12 páginas. Nenhum arquivo foi publicado ou enviado ao GitHub.

O uso de IA apoiou leitura, implementação, QA, pesquisa e redação. Resultados foram conferidos por execução e verificadores; a equipe ainda deve revisar autoria, texto, hipóteses e defesa. O professor não foi incluído automaticamente como autor. Publicação e eventual apresentação permanecem sob controle do usuário.
