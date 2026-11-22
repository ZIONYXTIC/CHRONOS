# CHRONOS 023 — Duas fronteiras características (2026-11-22)

**Classificação:** cálculo numérico clássico de restrições unidimensionais; não é solução Einstein–Maxwell–escalar acoplada nem evidência experimental.

## Modelo e condições
Métrica formal ds²=-Ω² du dv+r²dΩ₂², com Ω constante em cada fronteira (gauge afim). Campo real sem massa normalizado φ=√(4π)φ_físico. Em cada fronteira, r''=-r(φ')². Dados comuns no canto r(0,0)=3, φ(0,0)=0, ∂_v r(0,0)=0.5, ∂_u r(0,0)=-0.2. Na fronteira u=0: φ=A v; na fronteira v=0: φ=B u. A,B∈{0,0.1,0.3,0.6}, u,v∈[0,1], N∈{20,40,80,160}. RK4 de passo uniforme. Solução de controle para gradiente constante C: r(λ)=3cos(Cλ)+d sin(Cλ)/C, limite C=0: 3+dλ. A normalização de energia adotada implica T_{λλ}=(φ')²/(4π)≥0.

## Resultados
16 pares (A,B); 32 integrações de fronteira distintas no nível N=160, além das malhas de convergência. Erro absoluto máximo contra solução analítica (raio e derivada): **1.93800531e-12**; menor raio final **2.287792687**. Verificações: canto comum, raio positivo, NEC e controle analítico: **4/4**.

| A=B | r(v=1,u=0) | ∂v r | r(u=1,v=0) | ∂u r |
|---:|---:|---:|---:|---:|
| 0 | 3.500000000 | 0.500000000 | 2.800000000 | -0.200000000 |
| 0.1 | 3.484179579 | 0.467552058 | 2.785345663 | -0.228950858 |
| 0.3 | 3.358543145 | 0.211700059 | 2.668995996 | -0.457035484 |
| 0.6 | 2.946542239 | -0.603688645 | 2.287792687 | -1.181423575 |

Convergência no controle A=B=0.6 (erro absoluto em r ao fim):
- N=20: fronteira v 3.775285e-9, fronteira u 7.740432e-9
- N=40: fronteira v 2.453375e-10, fronteira u 4.911329e-10
- N=80: fronteira v 1.562706e-11, fronteira u 3.092149e-11
- N=160: fronteira v 9.836576e-13, fronteira u 1.938005e-12

## Interpretação e limites
O sinal de ∂u r no canto é negativo por condição inicial; não constitui formação dinâmica de superfície aprisionada. Mesmo se as expansões nas fronteiras tivessem sinais específicos, uma superfície aprisionada exige ambas as expansões no mesmo ponto do interior, o que **não** foi calculado. NEC clássica satisfeita; a fonte Maxwell radial não altera as restrições uu/vv, mas suas equações mistas e a carga não foram evoluídas. As condições de canto r,φ coincidem, mas compatibilidade das equações mistas, conservação, massa de Misner–Sharp, regularidade global, estabilidade, junções Morris–Thorne e limites quânticos continuam pendentes. Nenhuma curva temporal fechada demonstrada.

Comparação: 022 integrou apenas uma fronteira com pulso; 023 acrescenta uma segunda fronteira e verifica dados de canto para gradientes constantes, sem repetir o pulso anterior. Próxima hipótese: evolução 2D acoplada com restrições e convergência; principal barreira: estabilidade global e retroação quântica.

## Referências
Dafermos https://arxiv.org/abs/gr-qc/0307013 ; Hawking https://doi.org/10.1103/PhysRevD.46.603 ; Kay–Radzikowski–Wald https://doi.org/10.1007/s002200050042 .

Software: JavaScript ECMAScript (V8), RK4 explícito, precisão IEEE-754 double; data 2026-11-22. Dados brutos e entradas no JSON adjacente.
