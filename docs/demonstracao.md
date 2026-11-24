# Demonstração curta e reprodução

Objetivo: mostrar o mecanismo do colega e os limites verificados, usando arquivos de uma execução real. Esta demonstração não simula a água.

1. Rodar `mise run doctor` e conferir branch, backend e Python. Para gerar no Mac, `mise run backend start`; para só ler relatórios/figuras, não iniciar Docker.
2. `mise run reproduce --quick --out artifacts/demo-nova`: compila, testa e executa referência/D2 de uma semente, além de falhas controladas. Usar pasta nova.
3. Mostrar os CSVs, o status e a imagem da mesma execução. Explicar que `complete` certifica integridade da tentativa, não qualidade ou drenagem.
4. Mostrar `paper/figures/erro-nos-campo.png` e `compromisso.png`: diferenciar erro nodal/campo e entalhe/declive local. Mencionar cinco sementes e um segundo traçado, sem alegar várias localidades.
5. Mostrar `perfil-transversal.png` e a aceitação negativa do piloto. A redução de desnível não compensou a perda de conectividade de grade.
6. Encerrar com limites: reconstrução altera o perfil; a trajetória não foi certificada como não ascendente. Em 24/11 foi compilado um artigo candidato, ainda sujeito à revisão da equipe; o usuário dispensou modelo específico.

Para GUI interativa em Linux/WSL, usar `mise run gui` ou experimento com `--stay`. O botão Generation usa o V3 original e não reaplica CSV; editar depois invalida a correspondência automática com CSVs antigos. Export PBR aplica erosão; não é apenas outra câmera do caso medido.

O Docker no Mac usa tela virtual e exporta arquivos. Os modos gráficos não foram portados para uma janela nativa do Mac nesta entrega. Não prometer um editor visual de rios, que não existe no formulário atual.
