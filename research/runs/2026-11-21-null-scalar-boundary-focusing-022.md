# CHRONOS 022 — Focalização em dados característicos (2026-11-21)
Em unidades G=c=1, métrica ds²=-Ω² du dv+r²dΩ₂², gauge afim Ω constante na fronteira nula, campo escalar real sem massa normalizado φ=√(4π) φ_físico: a restrição vv é r''=-r(φ')². Maxwell radial não contribui a T_vv. Integramos somente uma fronteira v∈[0,1], r(0)=3, r'(0)=0,5; φ'=A ou A sin(πv), A=0,0.1,0.3,0.6; N=20,40,80,160. RK4 em JavaScript V8. Controle exato para gradiente constante: r=3 cos(Av)+0,5 sin(Av)/A (limite linear A=0).
32 integrações; erro máximo de r final no controle 3.7752845294392046e-9; razões de diferenças de r' final para pulso nas malhas 20/40/80: 15.865623237450649, 15.873050443954575, 15.900136724933864. Quatro verificações aprovadas: {"exact":true,"convergence":true,"positiveRadius":true,"focusing":true}.
| A (pulso), N=160 | r final | r' final |
|---|---|---|
| 0 | 3.4999999999999716 | 0.5 |
| 0.1 | 3.491959472746577 | 0.48375819086184496 |
| 0.3 | 3.427835951766074 | 0.35441256375309904 |
| 0.6 | 3.2140402725869888 | -0.0744472240914725 |
NEC escalar satisfeita: T_vv=(φ')²/(4π)≥0. A=0.6 inverte o sinal da expansão de uma congruência nula; isso não prova superfície aprisionada (falta expansão oposta), horizonte ou CTC. Sem segunda fronteira, equações mistas, massa dinâmica, estabilidade global, junções Morris–Thorne ou tensor quântico renormalizado. Cálculo numérico de restrição clássica, não experimento. Comparação: 020 validou integrador de ondas; 021 avaliou identidades RN estáticas; 022 integra uma restrição com matéria não nula. Próximo: segunda fronteira consistente e evolução acoplada com convergência e massa; barreira: estabilidade causal e retroação quântica.
Referências de contexto: Dafermos https://arxiv.org/abs/gr-qc/0307013 ; Hawking https://doi.org/10.1103/PhysRevD.46.603 ; Kay et al. https://doi.org/10.1007/s002200050042 .
