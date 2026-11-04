# CHRONOS — Rodada 003: geodésicas nulas radiais

**Data:** 2026-11-03. **Tipo:** integração numérica de solução clássica conhecida; sem experimento físico. **Fonte de dados:** JSON de mesmo ID.

## Novidade em relação às rodadas 001 e 002

A rodada 001 varreu desigualdade cinemática hipotética entre bocas; a rodada 002 calculou NEC em uma família estática. Esta rodada integra **geodésicas nulas radiais** na métrica ultrastática particular `Φ=0`, `b(r)=r0²/r`, sem aplicar qualquer defasagem entre bocas.

## Equações e contorno

Em coordenada própria radial assinada `l`, `r(l)=sqrt(l²+r0²)`, e `ds²=-c²dt²+dl²+(l²+r0²)dΩ²`. Para um raio nulo radial orientado para o futuro: `d(ct)/dl=1`, `dr/dl=l/sqrt(l²+r0²)` e `t(-L)=0`, `r(-L)=sqrt(L²+r0²)`. O tempo de travessia é `Δt=2L/c` e a norma nula é zero. A coordenada areal `r` diminui até `r0` e volta a crescer; `dr/dt=0` na garganta **não** representa paralisação física da luz.

O sistema de ODEs foi integrado por `scipy.integrate.solve_ivp` (RK45, `rtol=1e-11`) em 12 combinações `r0={0.1,1,10,100} m` e `L/r0={1,10,100}`. Valores analíticos serviram como verificação independente das saídas. O cálculo não testa formação, dinâmica, energia quântica, retroação ou causalidade de uma identificação global entre bocas.

## Resultados

- 12/12 integrações concluídas; erro relativo máximo no tempo de travessia: **9.99×10⁻¹⁶**.
- Erro absoluto máximo do raio areal normalizado por `r0`: **4.99×10⁻⁹** (acúmulo de erro numérico na equação radial redundante).
- Exemplo `r0=1 m`, `L=10 m`: `Δt=6.671281903963036×10⁻⁸ s` (aproximadamente 66.71 ns).
- Todas as trajetórias nulas são futuras: `dt/dl=1/c >0`; nenhuma é uma curva temporal fechada. A existência de uma função tempo global exclui CTCs nesta geometria estática.
- A garganta `b'(r0)=-1<1`, com `Φ=0` finito, satisfaz as condições geométricas clássicas de atravessabilidade; continua exigindo violação de NEC radial, já registrada na rodada 002.

## Interpretação e limitações

O teste mostra que uma garganta estática matematicamente atravessável permite trajetórias radiais nulas com tempo finito e sem singularidade de coordenada própria. Não demonstra energia negativa realizável, estabilidade dinâmica, geodésicas globais com duas bocas defasadas ou viagem ao passado. Restrições de Ford–Roman e proteção cronológica permanecem sem avaliação numérica específica nesta rodada.

## Reprodução

```bash
PYTHONPATH=src python -m chronos.null_geodesics --out /tmp/chronos-003-repro.json
PYTHONPATH=src python -m unittest discover -s tests -v
```

Não use como saída um arquivo de rodada já existente: o gravador emprega modo exclusivo para preservar o histórico.

## Próxima hipótese

Modelar uma identificação global explícita entre bocas temporalmente defasadas e integrar curvas causais em espaço-tempo com cartas de coordenadas e condições de junção consistentes. **Barreira física:** fonte de energia-momento que viole a NEC sem violar os limites quânticos, além da estabilidade e formação causal da geometria.

## Referências

- https://doi.org/10.1119/1.15620
- https://doi.org/10.1103/PhysRevLett.61.1446
- https://doi.org/10.1103/PhysRevD.53.5496
- https://doi.org/10.1103/PhysRevD.46.603