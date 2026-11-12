# CHRONOS — Rodada 012: recalibração Einstein–Maxwell
**Data:** 2026-11-11  
**Classificação:** cálculo numérico teórico (não experimental)  
**Motivação:** avaliar uma nova linha de estudo em campos eletromagnéticos, sem tratar o suposto Projeto Arco-Íris como evidência.

## Objetivo
Quantificar a densidade de energia de um campo magnético clássico, o equivalente energético de massa e a escala do termo-fonte na equação gravitacional, para separar fenômenos reais de hipóteses de causalidade temporal.

## Método e resultados
Constantes SI: `G=6.67430e-11`, `c=299792458`, `mu0=1.25663706127e-6`. Modelagem de campo magnético estático uniforme no vácuo:
- `u_B=B²/(2*mu0)` J/m³
- `rho_eq=u_B/c²` kg/m³ (apenas equivalente massa-energia, não massa gravitacional ativa completa)
- `S=8πG*u_B/c⁴` m⁻² (escala do acoplamento de Einstein, não escalar de curvatura medido)

| Campo B | u_B (J/m³) | S (m⁻²) |
|---|---:|---:|
| 0.001 T | 3.978874e-1 | 8.262718e-44 |
| 0.01 T | 3.978874e+1 | 8.262718e-42 |
| 0.1 T | 3.978874e+3 | 8.262718e-40 |
| 1 T | 3.978874e+5 | 8.262718e-38 |
| 10 T | 3.978874e+7 | 8.262718e-36 |

**Quatro testes numéricos aprovados**: positividade, monotonicidade, escala quadrática e referência de 10 T. Dados `2026-11-11-em-gravity-recalibration-012.json` e script `research/scripts/round012_em_gravity_baseline.py`.

## Implicações e limitações
- Para 10 T: u ≈ 3,98×10⁷ J/m³; ainda é uma fonte gravitacional extremamente pequena. 10 T é valor somente teórico e não deve ser usado no protótipo.
- Maxwell clássico satisfaz a condição de energia nula (NEC). Um campo magnético usual não substitui a fonte exótica necessária em modelos de Morris–Thorne.
- Este cálculo não resolveu a geometria Einstein–Maxwell, nem calculou geodésicas, condições de junção, estabilidade, tensor quântico renormalizado ou CTCs.
- A comparação de densidades com a NEC das rodadas antigas é apenas contextual, pois não são a mesma componente tensorial.
- Não houve experimento físico. A história do Projeto Arco-Íris não é evidência de teletransporte.

## Próxima hipótese
Testar uma solução clássica Einstein–Maxwell conhecida (Reissner–Nordström ou solução magnetizada), identificando horizontes, singularidades e estrutura causal; depois confrontar a NEC e o domínio de validade. Paralelamente usar a maquete CHRONOS LAB-01 para **analogia óptica** e **medições de campo**, nunca como prova de alterar o espaço-tempo.

## Referências
- OpenStax, *University Physics Vol. 2*, sec. 14.3: https://openstax.org/books/university-physics-volume-2/pages/14-3-energy-in-a-magnetic-field
- Naval History and Heritage Command, *Philadelphia Experiment*: https://www.history.navy.mil/research/library/online-reading-room/title-list-alphabetically/p/philadelphia-experiment.html
- Harvard Natural Sciences Lecture Demonstrations, *Gravitational Lens*: https://sciencedemonstrations.fas.harvard.edu/presentations/gravitational-lens
- Morris & Thorne (1988): https://doi.org/10.1119/1.15620
