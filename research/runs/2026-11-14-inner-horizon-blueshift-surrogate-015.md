# CHRONOS 015 — Horizonte interno de Kerr–Newman: diagnóstico de blueshift
**Data:** 2026-11-14. **Classe:** cálculo numérico de modelo substituto (surrogate), **não** solução perturbativa de Einstein, nem experimento.
**Software:** ECMAScript V8 IEEE-754 binary64; script de reprodução Python 3 stdlib.

## Objetivo
Dar continuidade à rodada 014, que identificou órbitas azimutais temporais matemáticas em regiões internas de Kerr–Newman. Testar quantitativamente a escala cinemática de amplificação exponencial junto ao horizonte de Cauchy, sem afirmar que foi demonstrada inflação de massa.

## Modelo, domínio e condições de contorno
Kerr–Newman estacionário assintoticamente plano, Boyer–Lindquist, `G=c=M=1`. Considerar somente `a²+q²<1`, excluindo a região singular `r=0`. Horizontes `r±=1±sqrt(1−a²−q²)`. Magnitude da gravidade superficial interna `κ−=(r+−r−)/(2(r−²+a²))`. Usar o diagnóstico `A(v)=exp(κ−v)`, com `v/M` tempo avançado adimensional. Isso pressupõe uma amplificação geométrica idealizada em fundo fixo e **não** especifica amplitudes iniciais, condições de contorno de perturbações entrantes/saintes ou energia de campo real. Não é evolução de dados iniciais.

## Varredura reproduzível
Oito pares `(a,q)`: (0,0.5), (0.3,0.5), (0.7,0.5), (0.95,0.2), (0.5,0.85), (0.7,0.7), (0.3,0.9), (0.8,0.55); seis `v/M`: 0, 1, 5, 10, 20, 40. **48 pontos**.
| a | q | r− | r+ | κ− | ln A(v=10) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.5 | 0.133975 | 1.866025 | 48.248711 | 482.487113 |
| 0.3 | 0.5 | 0.187596 | 1.812404 | 6.489247 | 64.892467 |
| 0.7 | 0.5 | 0.490098 | 1.509902 | 0.698308 | 6.983082 |
| 0.95 | 0.2 | 0.760208 | 1.239792 | 0.161976 | 1.619757 |
| 0.5 | 0.85 | 0.834169 | 1.165831 | 0.175327 | 1.753274 |
| 0.7 | 0.7 | 0.858579 | 1.141421 | 0.115243 | 1.152431 |
| 0.3 | 0.9 | 0.683772 | 1.316228 | 0.567179 | 5.671795 |
| 0.8 | 0.55 | 0.760208 | 1.239792 | 0.196887 | 1.968867 |
**Intervalo κ−:** 0.115243 a 48.248711 (em `1/M`). **Verificações numéricas:** 6/6 aprovadas. Dados completos no JSON e código Python em `research/scripts/round015_inner_horizon_blueshift.py`.

## Causalidade, energia, estabilidade, semiclassicidade
- **Causalidade:** nenhum caminho global foi integrado. As CTCs matemáticas da rodada 014 são características da extensão idealizada, não de uma solução perturbada acessível.
- **NEC:** o tensor eletromagnético clássico de Kerr–Newman satisfaz `T_ab k^a k^b ≥ 0` para vetores nulos; não foi calculada matéria perturbadora.
- **Estabilidade:** `A(v)` é somente diagnóstico de blueshift, não cálculo de inflação de massa nem prova de instabilidade não linear. Não há condições de contorno dinâmicas resolvidas.
- **Limites quânticos:** nenhuma desigualdade quântica ou `<T_ab>_ren` foi avaliada; o domínio de validade de teoria semiclássica junto ao horizonte de Cauchy permanece aberto.
- **Interpretação:** o crescimento exponencial formal sugere que extensões estacionárias não devem ser aceitas como fisicamente robustas sem estudo de perturbações. Para alguns casos o parâmetro cresce rapidamente; isso **não** é energia física medida.

## Comparação
011: CTC azimutal matemática em Kerr r<0; 013: nenhuma órbita azimutal temporal em Reissner–Nordström r>0; 014: 61/200 pontos Kerr–Newman com gφφ<0 (12 em r>0, internos/superextremais). 015 não repete a varredura de gφφ: examina o fator de blueshift no horizonte interno subextremal.

## Próxima hipótese e barreira
**H-018:** perturbações entrantes/saintes em um modelo esfericamente simétrico Einstein–Maxwell–campo escalar causam inflação de massa sob condições de contorno explícitas. Próxima etapa: integrar equações acopladas de duplo nulo, monitorar restrições e comparar com Reissner–Nordström. **Barreira:** construir uma geometria global regular, estável e sem divergência de retroação quântica que permita uma CTC acessível.

## Fontes
- Newman et al. (1965), Kerr–Newman: https://doi.org/10.1063/1.1704351
- Poisson & Israel (1989), *Inner-horizon instability and mass inflation in black holes*: https://doi.org/10.1103/PhysRevLett.63.1663
- Hawking (1992), *Chronology protection conjecture*: https://doi.org/10.1103/PhysRevD.46.603
- Kay, Radzikowski & Wald (1997), limites semiclássicos: https://doi.org/10.1007/s002200050042
