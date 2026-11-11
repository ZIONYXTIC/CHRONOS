# CHRONOS 011 — Causalidade azimutal na extensão analítica de Kerr
**Data:** 2026-11-11. **Classe:** avaliação numérica de uma solução exata clássica; sem evidência experimental.

## Modelo
Métrica de Kerr em Boyer–Lindquist, unidades geométricas G=c=M=1, plano equatorial θ=π/2:
`Δ=r²−2r+a²`, `g_φφ=r²+a²+2a²/r`, `g_tt=−(1−2/r)`. O sinal `g_φφ<0` torna a órbita azimutal com t,r,θ constantes uma **curva temporal fechada matemática** (φ periódico). Não significa que seja geodésica ou acessível fisicamente.

## Parâmetros e cálculo
`a=[0.2,0.5,0.9,1.1]`; `r=[-2,-1,-0.5,-0.1,0.1,0.5,1,2,3]`; 36 configurações. Cálculos em Python 3 com biblioteca padrão; ver `research/scripts/round011_kerr_azimuthal.py` e JSON. Recomputação independente aritmética em JavaScript confirmou contagens.

**Resultado:** 8/36 configurações com `g_φφ<0`, todas em `r<0`; 0/20 configurações com `r>0`. Para `a=0.9,r=-0.5`, `g_φφ=-2.18`. Para `a=0.9,r=2`, `g_φφ=5.62`. A região `r<0` pertence à extensão analítica de Kerr, não a uma geometria comprovadamente atravessável. Para `a≤1`, horizonte exterior `r_+=1+√(1-a²)`; para `a=1.1`, não há horizonte Kerr clássico.

## Contornos, NEC, estabilidade e quântica
A solução de Kerr é vácuo clássico (`R_ab=0`), logo `T_ab k^a k^b=0` fora da singularidade; NEC saturada, **não** é uma fonte quântica que sustente garganta. No plano equatorial, `K=48/r^6` diverge quando `r→0` (anel singular). Não foram resolvidas condições de junção para duas entradas, perturbações, estabilidade da extensão, tensor renormalizado, desigualdades quânticas nem proteção cronológica. A presença de círculos temporais matemáticos na extensão idealizada **não comprova viagem física ao passado**.

## Comparação
A rodada 010 demonstrou que `g_tt>0` em Minkowski rotativo não implica CTC. Aqui o teste causal correto é `g_φφ<0` em uma métrica genuinamente curva. Diferentemente de 010, aparecem círculos temporais fechados **na extensão matemática de Kerr**; nenhuma evidência de realizabilidade física. As rodadas 005–009 continuam a apontar dificuldades de fonte e limites semiclássicos.

## Próxima hipótese e barreira
Testar se geometrias rotativas **regulares**, com condições de contorno e tensor energia-momento explícitos, conservam regiões `g_φφ<0` fora de singularidades/horizontes, e se passam NEC e testes semiclássicos. **Barreira principal:** singularidade/estrutura global e estabilidade quântica; nenhuma fonte física conhecida garante a realização.

## Referências
Kerr (1963), https://doi.org/10.1103/PhysRevLett.11.237 ; Hawking (1992), https://doi.org/10.1103/PhysRevD.46.603 ; Kay–Radzikowski–Wald (1997), https://doi.org/10.1007/s002200050042 .
