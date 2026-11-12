# CHRONOS 013 — Reissner–Nordström: Einstein–Maxwell e causalidade
**Data:** 2026-11-12. **Tipo:** cálculo numérico reproduzível sobre solução matemática exata. **Nenhum experimento físico.**

## Escopo e hipótese
Após a rodada 012 (escala gravitacional do campo magnético) e a 011 (CTCs azimutais na extensão de Kerr), estudar a solução eletrovácuo estática carregada de Reissner–Nordström (RN). Testar horizontes, NEC, curvatura e o sinal de órbitas azimutais; não extrapolar resultados locais para causalidade global.

## Equações e condições
Unidades geométricas G=c=4πε0=M=1, q=Q/M:
`ds²=-f dt²+dr²/f+r²(dθ²+sin²θ dφ²)`, `f=1-2/r+q²/r²`.
`r±=1±sqrt(1-q²)` para |q|≤1; q=1 é extremo, q>1 não possui horizonte real.
`gφφ=r²sin²θ` positivo para r>0 e θ fora do eixo; órbitas circulares em φ com t,r,θ constantes são espaciais, não CTCs.
`K=8(6r²-12q²r+7q⁴)/r⁸` e diverge para r→0.
O campo Maxwell satisfaz NEC: `T_ab k^a k^b≥0` para vetores nulos; o surrogate positivo `q²/r⁴` não é o valor de contração para todas as direções nulas (pode saturar radialmente).
Na região exterior r>r+, t é uma função temporal com gradiente temporal; não se produzem CTCs nessa região. Não se provou causalidade global de toda a extensão por uma grade de órbitas.

## Varredura reproduzida
Python 3.13.5, grade q={0,0.5,0.9,1,1.1}, r={0.1,0.5,1,2,3}; 25 pontos.
- 25/25 `gφφ>0`, portanto nenhuma órbita azimutal fechada timelike nesses pontos.
- 20/25 valores de proxy eletromagnético positivos, 5/25 zero (q=0); NEC clássica não violada.
- 17/25 pontos `f>0` (o vetor Killing ∂t é temporal nesses pontos); **não interpretar essa contagem como prova de CTC**.
- Cinco testes numéricos passaram (sinal gφφ, NEC, K, caso Schwarzschild, caso extremo).
Horizontes:
- q=0: r+=2.000000000, r-=0.000000000
- q=0.5: r+=1.866025404, r-=0.133974596
- q=0.9: r+=1.435889894, r-=0.564110106
- q=1: r+=1.000000000, r-=1.000000000
- q=1.1: r+=não existe, r-=não existe

A solução com q>1 tem singularidade nua; para q≤1 a extensão ideal inclui horizonte interno sujeito a instabilidade de inflação de massa em cenários perturbados. Não foi realizado cálculo dinâmico de estabilidade nesta rodada.

## Classificação
**Achado matemático:** RN resolve Einstein–Maxwell clássico fora da singularidade; gφφ>0 para r>0; NEC Maxwell. **Cálculo numérico:** 25 avaliações de f, K e proxy, com testes. **Evidência experimental de CTC/viagem temporal:** nenhuma. **Especulação:** usar geometrias RN para construir máquina do tempo; não sustentada.

## Comparação e limites
A rodada 011 identificou CTCs matemáticas em extensão r<0 de Kerr; RN não rotativo não apresenta o mesmo mecanismo azimutal. A rodada 012 quantificou escala energética de campos magnéticos, sem resolver a geometria; aqui usamos uma solução Einstein–Maxwell exata, porém idealizada. Não se investigaram duas bocas defasadas, junções, geodésicas globais, evolução perturbativa, backreaction semiclássico nem desigualdades quânticas. Nenhum desses itens pode ser considerado aprovado.

## Próxima hipótese e barreira
Investigar soluções Einstein–Maxwell **rotativas** (Kerr–Newman), incluindo sinal gφφ, domínios regulares, horizontes e NEC; separar extensões analíticas de regiões fisicamente acessíveis. **Barreira principal:** singularidades e instabilidade dos horizontes internos, além de inexistência de fonte regular e autoconsistente para CTC acessível.

## Referências
- Poisson & Israel (1989), *Inner-horizon instability and mass inflation in black holes*: https://doi.org/10.1103/PhysRevLett.63.1663
- Morris & Thorne (1988): https://doi.org/10.1119/1.15620
- Hawking (1992): https://doi.org/10.1103/PhysRevD.46.603
