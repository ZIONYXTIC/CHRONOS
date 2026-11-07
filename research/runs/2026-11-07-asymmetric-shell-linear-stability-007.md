# CHRONOS — Rodada 007: estabilidade radial de casca assimétrica

**Data:** 2026-11-07. **Evidência:** cálculo numérico de equilíbrio e estabilidade linear radial condicionais. Não é evidência experimental, solução global de viagem temporal ou teste de gravidade semiclássica.

## Objetivo
Expandir a rodada 006, que avaliou junções estáticas assimétricas e conservação, para um potencial dinâmico efetivo com equação de estado linear local. Sem impor defasagem temporal entre bocas.

## Modelo
Unir exteriores Schwarzschild de raios gravitacionais r_s1 e r_s2=q r_s1, com x=a/r_s1>max(1,q). Em unidades G=c=r_s1=1, f1=1-1/x, f2=1-q/x. Densidade e pressão superficiais normalizadas:

S=-(sqrt(f1)+sqrt(f2))/(4πx), P=[(1-1/(2x))/sqrt(f1)+(1-q/(2x))/sqrt(f2)]/(8πx).

Para m=4πxS, fbar=(f1+f2)/2, d=f1-f2, o potencial efetivo de casca é V=fbar-m²/4-d²/(4m²), com equação radial (dx/dτ)²+V(x)=0 (tempo próprio normalizado). Conservação sem fluxo: S'=-2(S+P)/x. Equação de estado local: P-P0=η(S-S0). Consequentemente m'=4π(-S-2P), m''=8π(1+2η)(S+P)/x. A estabilidade linear radial local exige V(x0)=V'(x0)=0 e V''(x0)>0.

## Grade e resultados
q=[0.25,0.5,0.75,1], x=[1.05,1.1,1.25,1.5,2,3,5,10], η=[-2,-1,0,0.5,1,2]; **192 casos**.

- **30/192** com V''>0; **162/192** com V''≤0.
- **192/192** exigem S<0, energia superficial negativa.
- Estáveis por η: −2: 17; −1: 13; 0: 0; 0,5: 0; 1: 0; 2: 0.
- Portanto, **nenhum** dos 96 casos com η∈[0,1] apresentou estabilidade radial linear na grade. η<0 corresponde a derivada de pressão por densidade negativa, não a uma velocidade de som real convencional; resultados estáveis são condicionais e não realizabilidade física.
- Estáveis por q: 0,25: 9; 0,50: 7; 0,75: 7; 1,00: 7.
- Resíduo máximo |V| no equilíbrio: 1,60×10⁻¹⁶; |V'|: 3,40×10⁻¹⁶.
- Validação independente por diferenças finitas centradas de V'' sobre expansão local quadrática de m: desvio máximo absoluto 6,61×10⁻⁶ com passo h=2×10⁻⁴x; precisão dupla.

## Limites e causalidade
As duas regiões externas são estáticas, com casca timelike x>max(1,q). Não se construíram CTC nem identificação temporal; o critério V''>0 é apenas estabilidade contra pequenas perturbações esfericamente simétricas. Não foram testados modos não esféricos, efeitos quânticos, condições de energia distribuídas de fontes reais, backreaction ou formação dinâmica. NEC tangencial pode ser não negativa em parte da grade, mas não elimina energia superficial negativa e a violação radial relevante para atravessabilidade. Condições de contorno são Schwarzschild assintoticamente plano em ambos os lados.

## Comparação e próxima hipótese
Rodada 005 estudou estabilidade de cascas simétricas; 006 introduziu massas assimétricas e conservação estática; 007 calcula V'' com massas assimétricas e equação de estado local, sem repetir o mesmo teste. Próxima: avaliar desigualdades quânticas em fontes regularizadas (casca de espessura finita) e testar robustez frente a perturbações não esféricas. Barreira central: energia negativa e ausência de fonte física causal e quântica estável.

## Fontes
- Israel (1966), https://doi.org/10.1007/BF02710419
- Poisson & Visser (1995), https://doi.org/10.1103/PhysRevD.52.7318
- Ford & Roman (1996), https://doi.org/10.1103/PhysRevD.53.5496
