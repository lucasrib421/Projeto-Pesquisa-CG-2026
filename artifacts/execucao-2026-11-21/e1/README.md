# E1 — campo numérico e PNG correspondentes

Aprovado em 21/11/2026. A rampa 5x4 h=2x+3y+7 foi conferida em todos os valores, eixos e pixels PNG16, incluindo inversão vertical. Os 21 testes leves passaram. Baseline e D2/baixo/239 foram regenerados em sequência: PNGs byte a byte iguais aos da etapa E0.

A exportação da bancada usa um único HeightField para field.bin e terrain.png. field.json descreve caixa, resolução, ordem j-major/i-fast, float64 little-endian, hash, normalização PNG e transformação entre a escala configurada no editor e a escala das isolinhas. domain.bin registra a máscara de terra amostrada nessa grade, com hash.

O formato binário evita repetir coordenadas em 262.144 linhas de CSV: x=xmin+i*dx, y=ymin+j*dy. O leitor scripts/field_data.py verifica hashes, tamanho e finitude e oferece interpolação bilinear. `mise run field-test pasta` exercita a rampa; `mise run field-check pasta` verifica o produto. Os campos completos ficam locais sob datasets/, regeneráveis pelos comandos registrados em run.log.

Achado: o editor usa escala configurada 0–2500, não cotas geográficas calibradas; source_isoline_range é aproximadamente -0,04405 a 0,94710. A transformação é registrada, sem assumir que tons PNG ou valores do editor sejam as cotas nodais. Não foi alterada a geração científica ou sua imagem nesta etapa.
