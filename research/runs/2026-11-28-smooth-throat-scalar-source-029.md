# CHRONOS 029 — 2026-11-28
Escopo, README, hipóteses, índices e relatório 028 consultados. A tentativa de listar research/runs via fetch_file falhou por ser diretório; comparação com índice e 028. 
## Fonte material
G=c=r0=1, métrica ultrastática da rodada 028, r=1+s-a, s=sqrt(l²+a²). Einstein fornece 8πρ=(1-r'²-2rr'')/r², 8πpr=-(1-r'²)/r², 8πpt=r''/r. Um único escalar estático radial minimamente acoplado, canônico ou phantom, com potencial arbitrário, exige ρ+pt=0 (componentes tangenciais iguais a -ρ). Aqui ρ+pt=a²(a-1)/(8πs³r²), portanto somente a=1 pode satisfazer essa condição. Nesse caso o escalar phantom sem potencial reproduz o tensor (normalização L=+1/2(∂φ)², φ=atan(l)/sqrt(4π)); não implica estabilidade. Escalar canônico não pode sustentar NEC radial negativa. Para a>2, ρ na garganta é positiva, mas observador radial com γ²>a/2 mede energia negativa: 8πρ_obs=1-2γ²/a. Curvatura K na garganta=4+8/a², não tende a zero a raio fixo. 
## Cálculo
35 pontos, 30 incompatíveis com identidade escalar, 5 controles a=1. NEC negativa em 35/35. Erro máximo identidade 1.1102230246251565e-16; controle 3.469446951953614e-18. JavaScript V8, precisão dupla, versão exata indisponível. Dados completos no JSON. A primeira avaliação exploratória usou sinal errado na identidade de controle; corrigido antes dos testes finais.
## Limites
Métrica suave, dois extremos assintoticamente planos, t temporal global, sem CTC. Não há junção a exterior comum, nem defasagem implementada. Não há evolução de perturbações, tensor renormalizado ou QI curva calculada; phantom clássico não é fonte quântica admissível demonstrada. Geometrias rotativas não reavaliadas. Nenhuma evidência experimental. H-034: alongar garganta mantendo apenas um escalar radial mínimo — refutada nesta família. Próximo: fonte composta e estabilidade linear com equações de matéria explícitas.
## Reprodução
```js
const rows=[];for(const a of [.1,.5,1,2,5,10,100])for(const l of [0,.5,1,2,5]){const s=Math.hypot(l,a),r=1+s-a,d=l/s,dd=a*a/s**3;const rho=(1-d*d-2*r*dd)/(8*Math.PI*r*r),pr=-(1-d*d)/(8*Math.PI*r*r),pt=dd/(8*Math.PI*r);rows.push({a,l,rho,pr,pt,residual:rho+pt,nec:rho+pr,identity:a*a*(a-1)/(8*Math.PI*s**3*r*r)})}const error=Math.max(...rows.map(z=>Math.abs(z.residual-z.identity)));const control=Math.max(...rows.filter(z=>z.a===1).map(z=>Math.abs(z.residual)));if(error>1e-12||control>1e-12||!rows.every(z=>z.nec<0))throw Error("test");
console.log(JSON.stringify({rows,error,control}));
```
## Referências
https://doi.org/10.1119/1.15620 ; https://doi.org/10.1103/PhysRevD.53.5496 ; https://doi.org/10.1103/PhysRevD.46.603 (contexto já registrado, sem nova consulta editorial).
