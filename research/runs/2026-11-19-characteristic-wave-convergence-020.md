# CHRONOS 020 — Teste de convergência de integrador característico
**Data:** 2026-11-19. **Classificação:** cálculo numérico de validação de método; não é solução gravitacional, experimento ou teste de viagem temporal.

## Escopo e comparação
Rodadas 015–019 estudaram horizontes internos e correntes nulas, mas não resolveram Einstein–Maxwell–campo escalar em duplo nulo. Esta rodada valida apenas o núcleo de diferenças finitas para uma EDP escalar linear em coordenadas nulas, evitando apresentar um surrogate como inflação de massa.

## Equação e dados de contorno
Resolver em 0<=u,v<=1:
`∂u∂v ψ + V(u,v)ψ = 0`,
`V=A exp(-((u-0.5)^2+(v-0.5)^2)/0.10)`, com A=0,0.2,1.
Dados característicos: `ψ(u,0)=exp(-((u-0.30)/0.09)^2)` e `ψ(0,v)=exp(-((v-0.65)/0.11)^2)+ψ(0,0)-exp(-((0-0.65)/0.11)^2)`; compatibilidade na origem.
Esquema diamond com termo de potencial pela média dos quatro vértices. Malhas N=40,80,160,320, h=1/N. Não há fontes gravitacionais ou tensor de energia-momento resolvidos.

## Resultados executados
Python 3.13.5, NumPy 2.3.5, Linux. Diferenças máximas entre malhas consecutivas, restringindo malha fina aos nós da grossa:
| Amplitude | 40→80 | 80→160 | 160→320 | Razões consecutivas |
|---|---:|---:|---:|---|
| 0 | 5.33e-15 | 2.31e-14 | 1.05e-13 | controle V=0, erro de arredondamento |
| 0.2 | 4.9494e-5 | 1.2408e-5 | 3.1120e-6 | 3.9888; 3.9873 |
| 1 | 2.46696e-4 | 6.16455e-5 | 1.54858e-5 | 4.0019; 3.9808 |

Os fatores ≈4 sob duplicação de N são compatíveis com **segunda ordem** para esta EDP de teste. Quatro classes de verificações passaram: controle V=0, convergência para A=0.2, convergência para A=1, finitude das saídas. Dados JSON e script Python versionados.

## Limites de inferência
Não foram resolvidas as equações de Einstein, restrições gravitacionais, NEC, tensor quântico renormalizado, desigualdades quânticas, condições de junção de Morris–Thorne ou estabilidade de horizontes. A EDP testada não possui geometria de espaço-tempo dinâmica; não define CTCs. Convergência de malha não equivale a validação física. Não existe evidência experimental de retorno ao passado.

## Próxima hipótese
Acoplar variáveis geométricas esfericamente simétricas r(u,v), Ω(u,v) e φ(u,v) com carga Q constante; construir dados iniciais característicos consistentes, verificar as restrições em ambas as direções, calcular massa de Misner–Sharp e executar teste de convergência. **Barreira:** obter solução autoconsistente e estável diante de inflação de massa e retroação quântica.

## Fontes para motivação (não validação desta EDP)
- Dafermos, *The interior of charged black holes and the problem of uniqueness in general relativity*, https://arxiv.org/abs/gr-qc/0307013
- Poisson & Israel (1989), https://doi.org/10.1103/PhysRevLett.63.1663
- Hawking (1992), https://doi.org/10.1103/PhysRevD.46.603
- Kay, Radzikowski & Wald (1997), https://doi.org/10.1007/s002200050042
