# CHRONOS 037 — 2026-12-06
Controle Ellis simétrico, r²=l²+r0², ultrastático, escalar phantom. Operador mestre regular do setor radial acoplado publicado na literatura (González, Guzmán, Sarbach, https://arxiv.org/abs/0806.0608; referência bibliográfica não relida nesta execução): H=-d²/dx²-3/(1+x²)², x=l/r0, tempo ct/r0. Não derivamos novamente o operador. NEC na garganta=-1/(4πr0²), G=c=1. Tempo global exclui CTC. Sem junção temporal, rotação ou tensor quântico renormalizado.

Teste variacional na reta: u=(1+x²)^(-1/2), norma²=π, integral derivada²=π/8, integral V u²=-9π/8, quociente=-1. Logo existe espectro negativo discreto (V tende a zero). Instabilidade linear, não evolução não linear.

Diferenças centrais, Dirichlet em ±L, contagem de Sturm LDL e bisseção [-3,0], 60 passos, JavaScript V8 precisão dupla. Resultados:

|L|h|lambda|tau|
|---|---|---|---|
|10|0.1|-1.3979598383570675|0.8457707326192119|
|10|0.05|-1.397278824259331|0.8459768159069937|
|10|0.025|-1.3971090027150694|0.846028229477293|
|20|0.1|-1.397959838960773|0.84577073243659|
|20|0.05|-1.3972788248614165|0.8459768157247286|
|20|0.025|-1.3971090033167002|0.8460282292951323|
|40|0.1|-1.397959838960773|0.84577073243659|
|40|0.05|-1.3972788248614165|0.8459768157247286|
|40|0.025|-1.3971090033167002|0.8460282292951323|

Razão de diferenças de malha ~4; domínio 20–40 concorda na precisão exibida. tau ~0.846 r0/c. Comparação: 035 campo de prova estável não implica estabilidade acoplada; 036 propôs controle Ellis. Não extrapolar para garganta logarítmica. Próximo: derivar operador regular acoplado escalar-Maxwell para perfil logarítmico e validar limite Ellis. Barreira: fonte estável e admissível quanticamente. Sem evidência experimental. Escopo, README, hipóteses, índices lidos; listagem direta runs falhou (diretório), índice e commits usados para evitar repetição.

Código reproduzível:
```js
for(const L of [10,20,40])for(const h of [.1,.05,.025]){let n=Math.round(2*L/h)-1,off=1/h**2;let d=Array.from({length:n},(_,i)=>2*off-3/(1+(-L+(i+1)*h)**2)**2);let lo=-3,hi=0;for(let k=0;k<60;k++){let m=(lo+hi)/2,p=d[0]-m,count=p<0?1:0;for(let i=1;i<n;i++){if(Math.abs(p)<1e-14)p=-1e-14;p=d[i]-m-off**2/p;if(p<0)count++}if(count)hi=m;else lo=m}let e=(lo+hi)/2;console.log({L,h,n,e,growth:Math.sqrt(-e),tau:1/Math.sqrt(-e)})}
```
