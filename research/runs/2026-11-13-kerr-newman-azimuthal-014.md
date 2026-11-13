# CHRONOS 014 — Kerr–Newman equatorial: diagnóstico de curvas azimutais fechadas
**Data:** 2026-11-13. **Natureza:** cálculo numérico de métrica exata idealizada; não é experimento. **Software:** avaliação JavaScript ECMAScript + script Python 3 stdlib reproduzível.

## Modelo, domínio e condições de contorno
Kerr–Newman assintoticamente plano, em Boyer–Lindquist, G=c=M=1, plano equatorial θ=π/2; a e q são parâmetros geométricos de rotação e carga. Δ=r²−2r+a²+q², Σ=r². gφφ=r²+a²+a²(2r−q²)/r². gtt=−[1−(2r−q²)/r²], gtφ=−a(2r−q²)/r². φ é periódico (0 a 2π); t e r fixos. O vetor tangente ∂φ tem norma gφφ. Se gφφ<0 e a órbita pertence à extensão regular da métrica local, há uma **curva temporal fechada matemática**, não necessariamente geodésica ou acessível. O teste não estabelece orientação temporal global, completude, possibilidade de atravessar horizontes nem evolução física da fonte. Excluído r=0 (singularidade anelar no equador).

## Varredura numérica
a ∈ {0,0.3,0.7,0.95,1.1}; q ∈ {0,0.3,0.7,0.95,1.1}; r ∈ {-2,-1,-0.5,-0.1,0.1,0.5,1,2}; 200 pontos. Dados brutos em JSON. Contagens: **61/200 gφφ<0**, dos quais **49 em r<0** e **12 em r>0**. Nos 12 casos r>0, três são subextremais (a²+q²≤1) e ficam **abaixo do horizonte interno**; nove são superextremais, sem horizonte, com singularidade nua no modelo. Nenhuma solução global regular ou acessível foi demonstrada. Resíduo máximo |gtt*gφφ−gtφ²+Δ| = 6.25766106e-12 em dupla precisão. O resultado depende fortemente da grade e não é prevalência física.

## Energia, estabilidade e limites
Kerr–Newman resolve Einstein–Maxwell clássico fora da singularidade, e o tensor Maxwell satisfaz NEC: T_ab k^a k^b≥0. NEC não foi inferida apenas do sinal de gφφ; é propriedade analítica da fonte Maxwell. A singularidade anelar e a estrutura de horizontes impedem extrapolar o achado para uma máquina do tempo. Horizontes internos estão sujeitos a instabilidades de perturbações (inflação de massa); estabilidade linear/não linear, backreaction, tensor renormalizado e desigualdades quânticas **não foram calculados**. A existência de CTC local na extensão idealizada não demonstra viagem física ao passado. Nenhuma evidência experimental.

## Comparação
011: Kerr não carregado mostrou órbitas matemáticas fechadas em r<0; 013: Reissner–Nordström não rotativo teve gφφ>0 nos pontos r>0. 014 combina rotação e carga: algumas órbitas matemáticas gφφ<0 também aparecem em r>0, mas somente sob horizonte interno ou em soluções superextremais. Não demonstra alternativa regular aos obstáculos anteriores.

## Próxima hipótese
H-017: a região gφφ<0 em Kerr–Newman subextremal permanece acessível após perturbações e retroação semiclássica — **não testada**; investigar a instabilidade do horizonte interno com modelos perturbativos, evitando presumir acesso à extensão analítica.

## Fontes
- Newman et al. (1965), *Metric of a Rotating, Charged Mass*: https://doi.org/10.1063/1.1704351
- Poisson & Israel (1989), *Inner-horizon instability and mass inflation in black holes*: https://doi.org/10.1103/PhysRevLett.63.1663
- Hawking (1992), *Chronology protection conjecture*: https://doi.org/10.1103/PhysRevD.46.603
- Kay, Radzikowski & Wald (1997): https://doi.org/10.1007/s002200050042
