# CHRONOS — Rodada 005: junções de Israel em garganta Schwarzschild de casca fina

**Data:** 2026-11-05. **Classe:** cálculo matemático e numérico em relatividade geral clássica. **Não é evidência experimental, CTC nem viagem ao passado.**

## Novidade e hipótese
As rodadas 001/004 impuseram defasagens temporais; 002/003 investigaram gargantas ultrastáticas. Esta rodada constrói uma **junção explícita de duas regiões exteriores Schwarzschild** de massa igual, com simetria esférica, raio de casca `a>r_s=2GM/c²`, tempo próprio contínuo na casca e normais orientadas para fora em cada cópia. A junção induz uma casca com tensor energia-momento superficial de Israel, em vez de supor uma garganta sem calcular sua fonte. Não há defasagem temporal entre as bocas.

## Equações, hipóteses e unidades
Defina `x=a/r_s>1`, `f=1-1/x`; `S=(G r_s/c^4) σ_E`, `P=(G r_s/c^4) p_E`, com `σ_E` energia superficial (J/m²) e `p_E` pressão tangencial (J/m²). As condições de junção estáticas simétricas dão:

- `S=-sqrt(f)/(2πx)`
- `P=(1-1/(2x))/(4πx sqrt(f))`
- `S+P=(-1+3/(2x))/(4πx sqrt(f))`
- `V''(a) r_s²=-2/x³-8π²[(S+2P)²+2S(S+P)(1+2η)]`, onde `η=dp_E/dσ_E` na configuração de equilíbrio.

A expressão de estabilidade pressupõe conservação superficial, uma equação de estado diferenciável, perturbações esfericamente simétricas e potencial radial `\dot a²+V(a)=0`. Critério local `V''>0` é apenas **estabilidade radial linear condicional**, não estabilidade geral. Não se impõe que η tenha interpretação de velocidade de som causal em uma casca de energia negativa.

## Varredura reproduzível
`M=1.98847×10³⁰ kg`, `G=6.67430×10⁻¹¹ SI`, `c=299792458 m/s`, `r_s=2953.339382 m`. `x=[1.01,1.1,1.25,1.49,1.5,1.51,2,3,5,10]`; `η=[-1,0,0.5,1,2]`. **50** configurações calculadas com aritmética IEEE-754 dupla (JavaScript); script independente em Python 3 incluso.

- Casca com densidade superficial negativa: **50/50** (violação da condição de energia fraca).
- NEC tangencial superficial `σ_E+p_E≥0`: **25/50** (para `1<x≤1,5`); violada em 25/50. O valor em `x=1,5` é zero à precisão numérica.
- Estabilidade radial linear `V''>0` na grade η prescrita: **3/50**, todos com `η=-1` em `x=3,5,10`; esses três casos têm NEC tangencial negativa. **Nenhuma solução física estável com matéria quântica real foi demonstrada.**
- CTCs integradas ou demonstradas: **0**; a identificação não possui defasagem temporal.

| x=a/r_s | S+P (adimensional) | η com V''>0 |
|---:|---:|---|
| 1.01 | 3.841529e-1 | nenhum |
| 1.1 | 8.724913e-2 | nenhum |
| 1.25 | 2.847050e-2 | nenhum |
| 1.49 | 6.250470e-4 | nenhum |
| 1.5 | -6.938894e-18 | nenhum |
| 1.51 | -6.005368e-4 | nenhum |
| 2 | -1.406744e-2 | nenhum |
| 3 | -1.624368e-2 | -1 |
| 5 | -1.245584e-2 | -1 |
| 10 | -7.129972e-3 | -1 |

**Achado importante:** a NEC **superficial tangencial** pode ser não negativa perto do horizonte, apesar de `σ_E<0` em todos os casos. Não confundir isso com satisfação de todas as condições de energia, NEC radial distribucional ou existência de matéria exótica realizável. A casca é uma idealização singular (delta de Dirac), e a divergência da pressão quando `x→1⁺` impede extrapolação inocente ao horizonte.

## Verificações, limitações e próximos testes
- Condição de contorno: métrica induzida contínua nas duas faces; salto da curvatura extrínseca fornece a fonte de Israel. Não foi resolvida a formação dinâmica da casca.
- Causalidade: ambas as cópias são exteriores Schwarzschild com tempo global coerente; não foi imposta identificação temporal; portanto nenhum mecanismo de retorno ao passado foi construído.
- Estabilidade: somente radial linear para `η` assumido; não testadas perturbações não esféricas, backreaction, formação ou estabilidade quântica.
- Limites semiclássicos: **não calculados**; as desigualdades quânticas de Ford–Roman e a proteção cronológica permanecem obstáculos.
- Reprodutibilidade: `python3 research/scripts/round005_thin_shell.py`; comparar `research/runs/2026-11-05-schwarzschild-thin-shell-005.json`.

## Comparação com 001–004
001 e 004: critérios de retorno condicionais com identificação temporal imposta; 002: NEC volumétrica em gargantas ultrastáticas; 003: geodésicas nulas sem CTC. **005 acrescenta uma fonte de junção explícita**, mas não demonstra uma geometria com CTC, matéria realizável ou estabilidade física completa.

## Próxima hipótese
Investigar geometrias de casca fina **não simétricas** e as condições de junção dinâmicas, impondo conservação superficial, orientação temporal e restrições sobre `η`; em seguida testar backreaction semiclássica. **Barreira principal:** densidade superficial negativa e ausência de fonte física estável que realize a junção sem violar limites quânticos.

## Fontes teóricas
- Poisson & Visser (1995), *Thin-shell wormholes: Linearization stability*, DOI: https://doi.org/10.1103/PhysRevD.52.7318
- Morris & Thorne (1988), DOI: https://doi.org/10.1119/1.15620
- Ford & Roman (1996), DOI: https://doi.org/10.1103/PhysRevD.53.5496
- Hawking (1992), DOI: https://doi.org/10.1103/PhysRevD.46.603
