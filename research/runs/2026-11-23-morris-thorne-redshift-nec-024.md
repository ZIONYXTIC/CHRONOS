# CHRONOS 024 — Redshift e NEC em Morris–Thorne (2026-11-23)

**Tipo:** fórmulas analíticas da relatividade geral estática avaliadas numericamente (ECMAScript V8, IEEE-754 double). **Não** é experimento, evolução gravitacional dinâmica ou prova de viagem temporal.

## Modelo e condições de contorno
Métrica Morris–Thorne: ds²=-exp(2Φ)dt²+dr²/(1-b/r)+r²dΩ²; b(r)=r0²/r; Φ(r)=α(r0/r)², r≥r0, r0=1, G=c=1. Garganta b(r0)=r0, b'(r0)=-1<1; Φ finita na garganta e Φ→0, b/r→0 no infinito (assintoticamente plana). Einstein: ρ=b'/(8πr²); p_r=[-b/r³+2(1-b/r)Φ'/r]/(8π). NEC radial =ρ+p_r. Sem fonte microscópica ou junções de bocas.

## Varredura reproduzível
α∈{-2,-1,0,1,2}, r/r0∈{1,1.1,1.5,2,3,5,10}: **35 avaliações**. Densidade ρ negativa nos 35 pontos; NEC radial negativa em **25/35**. Na garganta, 8πr0²(ρ+p_r)=-2 para todos os α, independentemente da função redshift finita. Em α=-2 e -1 a NEC pode ficar positiva longe da garganta, mas **nunca** na garganta. Os valores completos constam do JSON imutável.

| α | 8πr0² NEC em r/r0=1 | em 1,5 | em 2 |
|---:|---:|---:|---:|
| -2 | -2.000000 | 0.482853 | 0.250000 |
| -1 | -2.000000 | 0.043896 | 0.062500 |
| 0 | -2.000000 | -0.395062 | -0.125000 |
| 1 | -2.000000 | -0.834019 | -0.312500 |
| 2 | -2.000000 | -1.272977 | -0.500000 |

## Causalidade, estabilidade e limites
A métrica é estática, sem identificação temporal entre bocas; nenhuma CTC foi construída. A NEC radial é violada na garganta para todos os parâmetros. A NEC não radial, conservação de uma fonte material realizável, perturbações lineares, estabilidade, condições de junção, desigualdades quânticas em espaço curvo e tensor ⟨T_ab⟩_ren **não foram calculados**. A fórmula é uma exigência geométrica de Einstein, não prova de disponibilidade de matéria exótica. Não confundir defasagem cinemática de bocas com CTC global.

## Comparação e próxima hipótese
002 examinou famílias de forma ultrastáticas; 024 varia explicitamente a função de redshift com a mesma garganta e testa se ela remove NEC negativa: **não remove na garganta**. 023 integrou separadamente duas fronteiras nulas, sem evolução 2D; 024 é uma trilha independente, não substitui a integração acoplada pendente. Próximo: derivar e testar equações de junção e estabilidade linear para duas bocas temporalmente defasadas, com tensor de matéria e causalidade global. Barreira: energia exótica e retroação quântica, além da estabilidade.

## Fontes
Morris & Thorne (1988) https://doi.org/10.1119/1.15620 ; Morris–Thorne–Yurtsever (1988) https://doi.org/10.1103/PhysRevLett.61.1446 ; Ford & Roman (1996) https://doi.org/10.1103/PhysRevD.53.5496 ; Hawking (1992) https://doi.org/10.1103/PhysRevD.46.603 .
