# CHRONOS — Rodada 009: desigualdade quântica plana como teste substituto

**Data:** 2026-11-09. **Evidência:** cálculo numérico reprodutível sob hipótese artificial de densidade constante. **Não é uma solução semiclássica nem um cálculo de tensor renormalizado em espaço curvo.**

## Objetivo e novidade
Após comparar NEC radial com Casimir na rodada 008, comparar a densidade de energia negativa da garganta Morris–Thorne com uma desigualdade quântica de energia média em espaço plano (Ford–Roman), amostrando em intervalos inferiores à escala geométrica.

## Modelo
Métrica ultrastática: Φ=0, b(r)=r0²/r. Na garganta: rho=−c⁴/(8πGr0²) J/m³. A garganta satisfaz b(r0)=r0, b'(r0)=−1<1, b/r→0, Φ finita. O tempo t é global: esta métrica isolada não contém CTC.

Para campo escalar livre sem massa, observador inercial em Minkowski e função de amostragem lorentziana: <rho>_tau >= −3ℏ/(32π²c³tau⁴). **Hipótese não derivada:** <rho>_tau=rho_throat constante e tau=epsilon*r0/c. Calcula-se R=|rho_throat|/|limite_QI|. R>1 viola **apenas este surrogate**.

## Grade e resultados
r0=[1e-30,1e-25,1e-20,1e-15,1e-9,1e-3,1,1e3] m; epsilon=[0.1,0.01,0.001,0.0001]. Total: **32 configurações**, **30/32** com R>1; as outras duas são r0=1e-30 m, epsilon≤0.001, sem demonstração de fonte física.
Exemplo r0=1 m, epsilon=0.01: tau=3.33564095198152e-11 s; rho=−4.815453886722423e42 J/m³; R≈1.603499517635699e62.
Exemplo r0=1e-30 m, epsilon=0.001: R≈0.016034995176357; não exceder o surrogate **não** prova realizabilidade.

## Verificação e validade
Reproduzido com Python 3.13.5 e ECMAScript binary64; 32 casos e 30 excedências em ambos. Script Python e JSON preservados. A QI citada é rigorosa para a classe de campo/observador/espaço plano especificada; aplicá-la diretamente à garganta curva é **inválido sem controle adicional**. epsilon=0.1 é marginal para aproximação de amostragem curta. O valor local da densidade na garganta não é uma média real ao longo de uma geodésica, e NEC radial não é igual à densidade medida por observador timelike. Não foi construído estado Hadamard, tensor <T_ab>_ren, solução semiclassica autoconsistente, junção temporal de bocas, geometria rotativa, CTC nem estabilidade dinâmica.

## Comparação e próxima hipótese
008: comparação dimensional Casimir versus rho+p_r em 30 pares. 009: teste substituto de desigualdade quântica usando rho em 32 pares; as contagens não são diretamente comparáveis. Próximo: amostrar um tensor conservado <T_ab>_ren ao longo de trajetórias timelike curvas e delimitar QIs válidas em espaço curvo.

**Barreira física principal:** fonte negativa quântica autoconsistente, estável e suficiente para sustentar garganta macroscópica.

Fontes: Morris & Thorne https://doi.org/10.1119/1.15620 ; Ford & Roman https://doi.org/10.1103/PhysRevD.53.5496 ; Hawking https://doi.org/10.1103/PhysRevD.46.603 .
