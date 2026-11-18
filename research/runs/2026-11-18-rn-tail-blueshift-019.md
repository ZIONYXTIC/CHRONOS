# CHRONOS 019 — Decaimento de caudas versus blueshift no horizonte interno
**Data:** 2026-11-18. **Evidência:** cálculo numérico teórico em fundo Reissner–Nordström fixo, não simulação Einstein dinâmica.
## Motivação e diferença de 015–018
015 usou amplificação exponencial sem decaimento de fluxo; 016 estudou a regularidade do fundo exato; 017 usou apenas acreção entrante; 018 calculou invariante local de duas correntes. Esta rodada introduz uma cauda de potência no diagnóstico de blueshift. Não reproduz inflação de massa.
## Equações, domínio e contorno
Em G=c=M=1, q=Q/M com 0<q<1, r_-=1-sqrt(1-q²), kappa_-=sqrt(1-q²)/r_-².
Defina o **surrogate adimensional** A(v)=exp(kappa_- v)/(1+v)^p, v>=0, A(0)=1; ln A=kappa_- v-p ln(1+v). Taxa d(ln A)/dv=kappa_--p/(1+v). A é apenas fator hipotético, **não** massa de Misner–Sharp, fluxo invariante, curvatura ou energia medida.
Variação: q=[0.5,0.7,0.9,0.99], p=[2,4,8], v=[10,20,40,80,160,320]; 72 casos. A condição de taxa crescente é v>p/kappa_--1. O domínio exclui q=0, q=1 e singularidades.
## Resultado reproduzido
Python 3.13.5, biblioteca padrão; arquivo de dados JSON contém 72 linhas. 5/5 verificações automáticas passaram. 60/72 ln(A)>0 e 68/72 taxas instantâneas positivas; essas contagens são dependentes da grade e **não** evidência de inflação de massa ou CTC.
Para p=4, v=20: q=0.5 -> ln(A)=952.796136; q=0.7 -> 162.612055; q=0.9 -> 15.217398; q=0.99 -> -8.353910. Para q=0.99, p=4, v=160 -> ln(A)=10.267822. Usar logaritmos evita overflow.
## Causalidade, NEC, estabilidade e limites quânticos
RN é solução Einstein–Maxwell de fundo; Maxwell clássico satisfaz NEC. Nenhuma geodésica fechada ou identificação temporal foi construída. Não foram resolvidas equações duplo-nulas, condições iniciais características de duas correntes, equações de restrição, estabilidade não linear, tensor <T_ab> renormalizado ou QIs em espaço curvo. Crescimento de A não prova divergência de curvatura; horizonte interno regular do fundo não garante estabilidade perturbativa. A hipótese de cauda em potência é uma condição prescrita, não derivada dos dados.
## Próxima hipótese e barreira
Integrar sistema esfericamente simétrico Einstein–Maxwell–campo escalar em duplo nulo com dois dados característicos e convergência de malha; monitorar restrições e massa de Misner–Sharp. Barreira: estabilidade de horizonte de Cauchy e retroação quântica, antes de qualquer alegação de causalidade física fechada.
## Referências
- Poisson & Israel (1989), https://doi.org/10.1103/PhysRevLett.63.1663 — inflação de massa (não reproduzida).
- Dafermos (2003), https://arxiv.org/abs/gr-qc/0307013 — contexto de horizonte de Cauchy em Einstein–Maxwell–campo escalar.
- Hawking (1992), https://doi.org/10.1103/PhysRevD.46.603 — proteção cronológica.
- Kay, Radzikowski & Wald (1997), https://doi.org/10.1007/s002200050042 — limites semiclássicos.
