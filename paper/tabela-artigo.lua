-- A única tabela larga do manuscrito é gerada dos JSONs verificados.
local seen = 0
function Table(el)
  seen = seen + 1
  if seen > 1 then error('Nova tabela requer diagramação e geração próprias') end
  return pandoc.RawBlock('latex', '\\input{tabela-principal.tex}')
end
function Para(el)
  if pandoc.utils.stringify(el):match('^Tabela 1:') then return {} end
end
