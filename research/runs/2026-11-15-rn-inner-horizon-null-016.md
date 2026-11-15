# CHRONOS 016 — Horizonte interno RN: coordenadas nulas e curvatura de fundo
**Data:** 2026-11-15. **Classe:** cálculo numérico de geometria exata de fundo, não evolução perturbativa nem experimento. **Software:** Python 3 (stdlib), verificação independente ECMAScript IEEE-754 binary64.

## Escopo e modelo
Após 015, examinar se o crescimento de tempo avançado perto do horizonte interno é por si só evidência de singularidade física. Usar Reissner–Nordström subextremal com `G=c=M=1`, `f(r)=1-2/r+q²/r²`, `r±=1±sqrt(1-q²)`, `κ-=(r+-r-)/(2r-²)`. Coordenadas nulas `u=t-r*`, `v=t+r*`, onde
`r*=r+[r+²/(r+-r-)]ln|r-r+|-[r-²/(r+-r-)]ln|r-r-|`.
Para `u=0` (raios radiais nulos de saída, como curvas coordenadas na região entre horizontes), `v=2r*`. Avaliar `r=r-(1+ε)`, ε positivo. `v` cresce logaritmicamente ao aproximar `r-`; isso é propriedade coordenada da geometria estacionária, **não** cálculo de inflação de massa.
Curvatura escalar de Kretschmann do fundo:
`K=48/r⁶-96q²/r⁷+56q⁴/r⁸`. Ela é finita no horizonte interno para `0<q<1`, mas diverge em `r=0`.

## Parâmetros e resultados
Cargas `q=[0.3,0.5,0.7,0.9,0.99]`; `ε=[1e-2,1e-3,1e-4,1e-5]`; 20 pontos.
| q | r- | κ- | K(r-) | Δv(1e-2→1e-5) | aproximação ln(1000)/κ- | razão |
|---|---:|---:|---:|---:|---:|---:|
| 0.3 | 0.046061 | 449.632577 | 7.7723e+9 | 0.015408 | 0.015363 | 1.002935 |
| 0.5 | 0.133975 | 48.248711 | 1.1043e+7 | 0.143601 | 0.143170 | 1.003013 |
| 0.7 | 0.285857 | 8.739507 | 8.7947e+4 | 0.792929 | 0.790406 | 1.003192 |
| 0.9 | 0.564110 | 1.369774 | 7.9487e+2 | 5.062393 | 5.042988 | 1.003848 |
| 0.99 | 0.858933 | 0.191209 | 2.8318e+1 | 36.394646 | 36.126727 | 1.007416 |

Cinco famílias de verificações aprovadas: `f<0` entre horizontes, `K` finito em `r-`, monotonicidade de `v`, aproximação logarítmica em 10%, identidade `r-r+=q²`. Dados brutos JSON e script Python reproduzível `research/scripts/round016_rn_inner_horizon_null.py`.

## Causalidade, NEC, contorno, estabilidade, quântica
- **Causalidade:** `u=0` são segmentos nulos radiais, não curvas temporais fechadas; `v→∞` não demonstra retorno ao passado.
- **NEC:** Maxwell clássico satisfaz NEC, mas nenhum tensor de perturbação foi calculado.
- **Contorno:** fundo estacionário assintoticamente plano, `0<q<1`, sem fluxo escalar ou dados iniciais de perturbação; não resolve problema de valor inicial acoplado.
- **Estabilidade:** `K(r-)` finito no fundo exato **não** significa estabilidade do horizonte interno. A inflação de massa exige perturbações e retroação dinâmica (Poisson–Israel).
- **Quântico:** nenhuma QI, `<T_ab>_ren` ou backreaction calculada; proteção cronológica continua sem teste direto.
- **Limite:** não há geometria regular com CTC demonstrada; nem observação experimental.

## Comparação e próxima hipótese
014: CTC azimutal matemática em extensão Kerr–Newman; 015: exponencial de blueshift substituta; **016:** mostra logaritmo coordenado e curvatura finita do fundo RN, separando efeito de coordenadas de divergência física. **H-019:** formular e integrar um sistema Einstein–Maxwell–campo escalar de duplo nulo com dados característicos e monitoramento de restrições e massa de Misner–Sharp; não alegar que foi executado antes da validação. **Barreira:** instabilidade dinâmica e retroação quântica perto de horizontes de Cauchy, sem solução global regular com CTC acessível.

## Fontes
- Poisson & Israel (1989), https://doi.org/10.1103/PhysRevLett.63.1663
- Hawking (1992), https://doi.org/10.1103/PhysRevD.46.603
- Kay, Radzikowski & Wald (1997), https://doi.org/10.1007/s002200050042
