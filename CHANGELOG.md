# Changelog

## 1.0.0 — 2026-12-13

- Coleta inicial: 9 UFs com calendário IPVA 2027 confirmado em ato
  oficial (SP, PR, GO, DF, RS, BA, ES, MS, SE), 222 linhas de calendário
  por final de placa e fonte com data por estado.
- 18 UFs sem calendário oficial localizado registradas em
  `data/raw/a_verificar.csv` (fora da vitrine e da simulação).
- Simulação à vista vs parcelado com TIR mensal e custo efetivo
  anualizado por cenário representativo.
- Demo GitHub Pages (preto-editorial + amarelo-mostarda + branco),
  relatório estático sem JS e notebook executável.
- 38 testes, incluindo fuzzing do parser de CSV.
