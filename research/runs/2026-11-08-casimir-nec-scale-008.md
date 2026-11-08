# CHRONOS — Rodada 008: comparação de escalas NEC/Casimir
**Data:** 2026-11-08. **Evidência:** cálculo numérico reprodutível; não é solução de Einstein semiclássica.

## Objetivo
Após rodadas 005–007 de cascas finas, comparar a escala da violação da NEC radial em uma garganta estática Morris–Thorne com a energia de Casimir ideal entre placas. Esta rodada não repete a estabilidade de cascas nem impõe identificação temporal.

## Equações e premissas
Para b(r)=r0²/r e Φ=0, na garganta (r=r0):
`(rho+p_r)=-c^4/(4πGr0²)` J/m³. b(r0)=r0, b'(r0)=-1<1, b/r→0 no infinito, Φ finita.
Para duas placas condutoras paralelas ideais separadas por d: `u_C=-π²ℏc/(720d⁴)` J/m³.
Calcula-se apenas `Q=|u_C|/|rho+p_r|`, **comparação dimensional de magnitudes de componentes distintas**, não um teste de sustentação física. O tensor Casimir depende de direção, fronteiras e tensões das placas; não é uma fonte autoconsistente para essa garganta.

## Grade calculada
- r0=[1e-6,1e-3,1,1e3,1e6] m; d=[1e-9,1e-8,1e-7,1e-6,1e-5,1e-4] m.
- 30 pares; Q mínimo=4.499838101217e-67; máximo=4.499838101217e-23.
- Exemplo r0=1 m, d=1 nm: |rho+p_r|=9.630907773445e+42 J/m³; |u_C|=4.333752574826e+8 J/m³; Q=4.499838101217e-35.
- Constantes SI: c=299792458, G=6.6743e-11, ℏ=1.054571817e-34.

## Resultados e limites
Na grade, a energia de Casimir ideal é muitas ordens de grandeza menor que a magnitude da NEC radial exigida. Não é prova universal de impossibilidade. Placas ideais a d=1 nm já são aproximação fisicamente problemática. A garganta ultrastática isolada tem t global e não contém CTC. Não foram calculados tensor renormalizado em espaço curvo, backreaction, desigualdades quânticas temporais, estabilidade dinâmica, junções entre bocas, nem formação de horizonte cronológico.

## Reprodução
Executar `python3 research/scripts/round008_casimir_scale.py` (biblioteca padrão). Dados da grade em JSON homônimo; cálculos independentes Python 3 e JavaScript IEEE-754 conferidos em ordens de grandeza. A ausência de um solucionador Einstein–semiclássico é uma limitação explícita.

## Comparação e próximo teste
001/004: defasagens idealizadas; 002/003: geometria estática/geodésicas; 005–007: cascas finas e estabilidade. 008: escala de energia quântica candidata. Próxima hipótese: obter componentes completas de T_ab renormalizado e aplicar quantum inequalities em trajetórias amostradas, incluindo domínios de validade. Principal barreira: fonte quântica estável e autoconsistente para garganta atravessável.

## Fontes
Morris & Thorne (1988) https://doi.org/10.1119/1.15620 ; Casimir (1948) https://doi.org/10.1016/S0031-8914(48)80005-8 ; Ford & Roman (1996) https://doi.org/10.1103/PhysRevD.53.5496 ; Hawking (1992) https://doi.org/10.1103/PhysRevD.46.603 .
