# CHRONOS 017 — Fluxo nulo de acreção em Vaidya carregada (Bonnor–Vaidya)
**Data:** 2026-11-16. **Classe:** cálculo numérico em solução clássica exata com massa prescrita; não é integração dinâmica Einstein–Maxwell–campo escalar e não é experimento. **Software:** Python 3 (stdlib) e recomputação independente ECMAScript V8 binary64.

## Escopo e equações
A rodada 016 estudou RN estacionária sem perturbações. Aqui consideramos a métrica esfericamente simétrica avançada
`ds²=−f(v,r)dv²+2dvdr+r²dΩ²`, `f=1−2m(v)/r+q²/r²`, com `G=c=M_inicial=1`. A solução Einstein–Maxwell + poeira nula entrante tem `T_vv^(poeira)=(dm/dv)/(4πr²)` para carga constante; o tensor Maxwell também está presente. Escolhemos `m(v)=1+ε[1−exp(−v/τ)]` e `τ=5`; isso **prescreve** a acreção, não resolve a dinâmica de duas correntes.

## Varredura e verificação
`q=[0.3,0.7,0.9]`, `ε=[0.001,0.01,0.05]`, `v=[0,1,5,10,20]`: **45 pontos**. `r±=m±sqrt(m²−q²)` são raízes instantâneas de `f=0` (horizontes aparentes/marginais nesta folheação, **não** localização de horizonte de eventos). Calculamos `K=48m²/r⁶−96mq²/r⁷+56q⁴/r⁸` no raio fixo `r_probe=[1−sqrt(1−q²)]/2` (dentro do horizonte interno inicial).

| q | r− inicial | r− em v=20, ε=0.05 | K(v=20)/K(v=0) no raio fixo |
|---|---:|---:|---:|
| 0.3 | 0.046061 | 0.043809 | 0.974270 |
| 0.7 | 0.285857 | 0.267690 | 0.969961 |
| 0.9 | 0.564110 | 0.510032 | 0.962825 |

**Sete verificações aprovadas**: finitude dos 45 K; fluxo positivo; ordem dos horizontes; massa crescente; raio interno decrescente; recuperação de m=1 em v=0; recuperação da expressão RN inicial para K. Arquivo JSON com todos os valores e script Python no repositório. A diminuição local de K no raio escolhido não implica estabilidade do horizonte de Cauchy.

## Causalidade, NEC, contorno, estabilidade e quântica
- **Causalidade:** geometria esfericamente simétrica com `gφφ=r²sin²θ≥0`; não há órbitas azimutais temporais fora do eixo. Não foram integradas curvas temporais fechadas globais.
- **NEC:** poeira nula entrante com `dm/dv≥0` e Maxwell clássico satisfazem NEC; isso não fornece matéria exótica de Morris–Thorne.
- **Contorno:** massa inicial 1, carga constante q, fluxo nulo entrante com decaimento exponencial e limite de massa `1+ε`. Não há fluxo de saída, dados característicos duplo-nulos ou condições para garganta de duas bocas.
- **Estabilidade:** não foi demonstrada inflação de massa. A instabilidade do horizonte interno requer perturbações e, em particular, interação de fluxos entrantes e saintes; não se infere do crescimento monotônico de m(v).
- **Semiclássica:** não há `<T_ab>_ren`, desigualdades quânticas em espaço curvo ou retroação. Nenhum teste de proteção cronológica foi realizado.
- **Evidência:** resultado matemático/numérico apenas; nenhuma observação experimental de viagem temporal.

## Comparação e próximo passo
015: amplificação exponencial cinemática sem resolver matéria. 016: RN estacionária com K finito no horizonte interno. **017:** inclui uma fonte clássica de acreção entrante e testa como massa, raízes marginais e curvatura local mudam, mas não simula inflação de massa. **Próxima hipótese H-020:** introduzir uma segunda corrente nula (saínte), com condições iniciais características e integração duplo-nula com controle de restrições e massa de Misner–Sharp; somente então avaliar inflação de massa. **Barreira física principal:** instabilidade do horizonte interno e retroação quântica impedem extrapolar extensões estacionárias para geometrias globais regulares com CTCs acessíveis.

## Fontes
- Bonnor & Vaidya (1970), *Spherically symmetric radiation of charge in Einstein-Maxwell theory*: https://doi.org/10.1007/BF00708627 (verificar metadados bibliográficos antes de citação editorial).
- Poisson & Israel (1989), *Inner-horizon instability and mass inflation in black holes*: https://doi.org/10.1103/PhysRevLett.63.1663
- Hawking (1992), *Chronology protection conjecture*: https://doi.org/10.1103/PhysRevD.46.603
- Kay, Radzikowski & Wald (1997): https://doi.org/10.1007/s002200050042
