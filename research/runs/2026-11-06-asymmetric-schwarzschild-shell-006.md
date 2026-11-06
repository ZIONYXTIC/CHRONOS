# CHRONOS — Rodada 006: junção Schwarzschild assimétrica e conservação superficial

**Data:** 2026-11-06. **Classe:** cálculo numérico reproduzível de uma casca fina estática. **Não demonstra viagem ao passado, curvas temporais fechadas ou estabilidade.**

## Objetivo
Estender a rodada 005 (duas massas iguais) a **massas exteriores distintas**. Duas cópias de regiões exteriores Schwarzschild, com raios gravitacionais `r_s1` e `r_s2=q r_s1`, são unidas em uma casca estática de raio areal comum `a=x r_s1`, com `x>max(1,q)`. A primeira forma fundamental é igualada por escolha do tempo próprio na casca; a diferença das curvaturas extrínsecas gera o tensor superficial de Israel. Cada exterior tem seu próprio tempo coordenado: **não se impõe defasagem entre entradas**.

## Equações
Para `f1=1-1/x`, `f2=1-q/x`, `S=G r_s1 σ_E/c⁴`, `P=G r_s1 p_E/c⁴`:
- `S=-(sqrt(f1)+sqrt(f2))/(4πx)`.
- `P=[(1-1/(2x))/sqrt(f1)+(1-q/(2x))/sqrt(f2)]/(8πx)`.
- NEC tangencial superficial: `S+P≥0`. Isto **não implica** satisfação da NEC para todas as direções, pois a densidade superficial `S` é negativa.
- Conservação na casca, na ausência de fluxo de momento através dela: `x dS/dx+2(S+P)=0`. Teste por diferença central com passo `h=10⁻⁵x`.

## Grade e resultados
`q=[0.25,0.5,0.75,1]`; `x=[1.05,1.1,1.25,1.5,2,3,5,10]`. Massa de referência `M1=1.98847×10³⁰ kg`, `G=6.67430×10⁻¹¹ SI`, `c=299792458 m/s`. Cálculo em ponto flutuante de precisão dupla; reprodução independente em Python 3.

- **32/32** configurações têm `S<0` (densidade de energia superficial negativa).
- **11/32** satisfazem NEC tangencial superficial na grade; **21/32** violam.
- Resíduo máximo absoluto de conservação normalizada: **2.243293e-9** (diferença finita, não erro de uma solução dinâmica).
- **0 CTC demonstradas**; nenhuma defasagem temporal entre entradas foi construída.
- Estabilidade dinâmica, perturbações não esféricas, condições de energia quânticas e backreaction: **não avaliadas**.

| q | Valores de x com NEC tangencial não negativa |
|---|---|
| 0.25 | 1.05, 1.10 |
| 0.50 | 1.05, 1.10 |
| 0.75 | 1.05, 1.10, 1.25 |
| 1.00 | 1.05, 1.10, 1.25, 1.50 |

O caso `q=1` recupera as fórmulas simétricas da rodada 005. Para `q<1`, o intervalo amostrado com NEC tangencial não negativa diminui. A divergência de pressão quando `x→1⁺` e a idealização delta da casca exigem cautela. O limite `q=1,x=1.5` é nulo à precisão numérica.

## Verificações e limites
- **Junção:** continuidade da métrica induzida e salto de curvatura extrínseca de Israel, com normais opostas; exterior em ambos os lados e `a>r_s1,r_s2`.
- **Causalidade:** métrica estática, tempos próprios orientados para o futuro; não há identificação temporal deslocada nem demonstração de curva causal fechada.
- **Conservação:** identidade diferencial testada numericamente para a família de equilíbrios estáticos, **não** uma integração de movimento dinâmico.
- **NEC:** a NEC tangencial não negativa não resolve o problema da energia superficial negativa ou a NEC radial distribucional.
- **Estabilidade:** não avaliada; `V''>0` da rodada 005 não pode ser transferido automaticamente a massas assimétricas.
- **Semiclássica:** nenhuma desigualdade quântica foi quantificada. As restrições de Ford–Roman e proteção cronológica permanecem abertas.

## Comparação
005: 50 combinações em casca simétrica e estudo radial linear com parâmetro de equação de estado. 006: 32 configurações **assimétricas/simétricas** com foco em junção e conservação superficial; não repetir ou somar as contagens como probabilidades. As rodadas 001/004 eram apenas cinemáticas; 002/003 eram geometrias estáticas sem CTC.

## Próximo teste
Derivar o potencial radial de casca assimétrica com equação de estado explicitada, verificar `V''`, conservação dinâmica e termos de fluxo. Depois, estudar limites semiclássicos aplicáveis à fonte. **Barreira física:** densidade superficial negativa e falta de fonte estável compatível com restrições quânticas.

## Fontes
- Israel (1966), *Singular hypersurfaces and thin shells in general relativity*, DOI: https://doi.org/10.1007/BF02710419
- Poisson & Visser (1995), *Thin-shell wormholes: Linearization stability*, DOI: https://doi.org/10.1103/PhysRevD.52.7318
- Ford & Roman (1996), DOI: https://doi.org/10.1103/PhysRevD.53.5496
- Hawking (1992), DOI: https://doi.org/10.1103/PhysRevD.46.603
