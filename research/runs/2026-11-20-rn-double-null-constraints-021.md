# CHRONOS 021 — Reissner–Nordström externo em duplo nulo
**Data:** 2026-11-20. **Classe:** cálculo numérico de solução exata estática, não evolução gravitacional ou experimento.

## Objetivo
Validar sinais, restrições e massa em um fundo Einstein–Maxwell conhecido antes de tentar o acoplamento Einstein–Maxwell–escalar. Não repete o teste de EDP de onda da rodada 020.

## Modelo e condições
Unidades G=c=M=1, q=Q/M em {0,0.3,0.6,0.9,0.99}; r/r+ em {1.05,1.2,1.5,2,4,10}, r+=1+sqrt(1-q²), exterior r>r+. Métrica ds²=-Omega² du dv+r²dOmega_sphere², Omega²=f=1-2/r+q²/r², u=t-r*, v=t+r*, dr*/dr=1/f. Assim r_u=-f/2, r_v=f/2, sigma=ln(f)/2.
Restrições: r_uu-2sigma_u r_u=0, r_vv-2sigma_v r_v=0. Equação mista: r_uv=-f/(4r)-r_u r_v/r+f q²/(4r³). Massa carregada: m=r/2(1+4r_u r_v/f)+q²/(2r)=1.
Não há dados de contorno dinâmicos: somente valores do fundo exato exterior.

## Cálculos
Python 3.13.5, biblioteca padrão; rechecagem independente em ECMAScript. 30 avaliações. Resíduos máximos absolutos:
- Restrição u: 0.000e+0
- Restrição v: 0.000e+0
- Equação mista: 6.939e-18
- Massa: 1.110e-15
Seis verificações aprovadas. Script e dados integrais versionados.

## Limites
No exterior g_phi_phi=r²sin²theta>0: círculos azimutais não são temporais; isto não demonstra causalidade global. Maxwell clássico satisfaz NEC, saturada em direções radiais principais. Não foram calculadas perturbações, inflação de massa, estabilidade, condições de junção Morris–Thorne, energia exótica, tensor quântico renormalizado nem desigualdades quânticas. Nenhuma CTC física ou retorno ao passado foi demonstrado.

## Comparação e próxima hipótese
020: convergência de esquema de onda escalar em potencial prescrito. 021: identidades geométricas e restrições de Einstein–Maxwell em fundo exato, sem evolução. **Próxima:** construir dados característicos de um pulso escalar com restrições satisfeitas, integrar Einstein–Maxwell–escalar e testar convergência e massa de Misner–Sharp. **Barreira:** estabilidade do horizonte de Cauchy e retroação quântica.

## Fontes
- Dafermos, https://arxiv.org/abs/gr-qc/0307013 — sistema Einstein–Maxwell–escalar (não resolvido aqui).
- Poisson & Israel (1989), https://doi.org/10.1103/PhysRevLett.63.1663 — inflação de massa (não reproduzida).
- Hawking (1992), https://doi.org/10.1103/PhysRevD.46.603 — proteção cronológica.
- Kay, Radzikowski & Wald (1997), https://doi.org/10.1007/s002200050042 — limites semiclássicos.
