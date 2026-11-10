# CHRONOS — Rodada 010: rotação de coordenadas não cria CTC

**Data:** 2026-11-10. **Classificação:** resultado analítico e cálculo numérico reproduzível; sem evidência experimental. **Software:** ECMAScript binary64 e Python 3 (verificação independente).

## Pergunta
A mudança de sinal de \(g_{tt}\) numa descrição rotativa é suficiente para concluir que existem curvas temporais fechadas (CTCs)? **Não.** Este é um controle negativo para futuras geometrias rotativas realmente curvas.

## Geometria, hipóteses e condições de contorno
Em unidades \(c=1\), partindo de Minkowski \(ds^2=-dT^2+dr^2+r^2d\Phi^2+dz^2\), defina \(T=t,\ \Phi=\phi+\omega t\). Então

\[
ds^2=-(1-\omega^2r^2)dt^2+2\omega r^2dt\,d\phi+r^2d\phi^2+dr^2+dz^2.
\]

A coordenada \(\phi\) é periódica, \(r>0\), \(\omega\) constante; não há junção de bocas, horizonte físico, matéria exótica ou identificação temporal. \(g^{tt}=-1\), logo \(t=T\) permanece uma função temporal global; \(g_{\phi\phi}=r^2>0\), portanto os círculos fechados \(t,r,z\) constantes são espaciais. O tensor de Riemann é identicamente zero por ser transformação regular de coordenadas do espaço plano.

A região \(g_{tt}>0\), além do cilindro de luz \(\omega r=1\), significa que a trajetória de \(r,\phi,z\) constantes deixou de ser temporal; **não** significa que exista CTC ou ergosfera gravitacional. A coordenada rotativa não descreve observadores estacionários físicos além do cilindro de luz.

## Grade e resultados
\(\omega=[0,0.1,0.5,1,2]\) em unidades inversas de comprimento, \(r=[0.25,0.5,1,2,4,8,16]\). **35** pares; **13** com \(g_{tt}>0\), **3** com \(g_{tt}=0\), **19** com \(g_{tt}<0\); **0** círculos \(\phi\) temporais; **0** CTCs. Para \(dr=dz=0\), os dois ramos nulos satisfazem \(d\phi/dt=-\omega\pm 1/r\); o erro máximo das raízes numéricas contra a expressão fechada foi **0** (nesta grade de números binários exatos).

## Condições físicas
**NEC:** \(T_{ab}=0\) no vácuo plano, logo \(T_{ab}k^ak^b=0\) para qualquer vetor nulo. **Estabilidade:** não houve análise de perturbações de garganta ou matéria, pois não há garganta. **Limites quânticos:** não foi calculado \(\langle T_{ab}\rangle_{ren}\), nem uma desigualdade quântica curva; não se infere viabilidade de viagem temporal. **Causalidade:** existência de tempo global e ausência de CTC em Minkowski são resultados analíticos, mais fortes que testar apenas círculos coordenados.

## Comparação e próxima hipótese
A rodada 009 encontrou 30/32 excedências de um teste substituto de desigualdade quântica para uma garganta hipotética; a 010 testa um erro frequente de causalidade em rotação e demonstra que o sinal de \(g_{tt}\) não basta para provar CTC. As contagens não são probabilidades e não são diretamente comparáveis.

**Próxima hipótese:** analisar uma métrica rotativa genuinamente curva, como Kerr no exterior, verificando \(g_{\phi\phi}\), a estrutura causal, domínio radial, singularidades e estabilidade; em paralelo manter a exigência de uma fonte semiclássica autoconsistente para qualquer garganta temporalmente defasada.

**Barreira principal:** obter uma geometria global regular e estável, com tensor energia-momento fisicamente realizável e compatível com limites quânticos; nenhum retorno físico ao passado foi demonstrado.

Referências de contexto: Hawking (1992), https://doi.org/10.1103/PhysRevD.46.603 ; Morris–Thorne–Yurtsever (1988), https://doi.org/10.1103/PhysRevLett.61.1446 . A dedução desta rodada é uma transformação elementar de coordenadas, não um resultado experimental dessas publicações.
