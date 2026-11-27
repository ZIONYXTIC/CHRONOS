# CHRONOS 028 — 2026-11-27
Escopo, README, hipóteses e lista de runs consultados; último registro remoto 026. A proposta 027 da conversa não consta no remoto. Esta rodada incorpora sua família e amplia 025–026, sem repetir suas geometrias (a=1 é controle).
## Modelo
G=c=r0=1; ds²=-dt²+dl²+r(l)²dΩ², r=1+sqrt(l²+a²)-a, a>0. r'=l/sqrt(l²+a²), r''=a²/(l²+a²)^(3/2). NEC radial = -r''/(4πr), negativa em todo l finito. ANEC radial com energia de Killing unitária = -1/(4π) integral (r'/r)² dl, por integração por partes com termo de fronteira nulo. Substituição l=a tan(t), simetria, Simpson 4096/8192. K na garganta =4+8/a². Comprimento entre r=2 nos dois lados =2 sqrt(1+2a). Tempo nulo interno igual ao comprimento. Para identificação temporal hipotética e caminho exterior plano de comprimento D, condição cinemática estrita Δt>D+comprimento; não é junção implementada nem CTC demonstrada.
## Resultados
{"a":0.1,"nec":-0.7957747154594768,"anec":-0.15231737909972418,"error":3.1139812950442547e-12,"length_to_r2":2.1908902300206643,"Kthroat":803.9999999999999}

{"a":0.5,"nec":-0.15915494309189535,"anec":-0.13661977236758122,"error":5.828670879282072e-16,"length_to_r2":2.8284271247461903,"Kthroat":36}

{"a":1,"nec":-0.07957747154594767,"anec":-0.12499999999999988,"error":1.249000902703301e-16,"length_to_r2":3.4641016151377544,"Kthroat":12}

{"a":2,"nec":-0.039788735772973836,"anec":-0.11064541582760538,"error":1.942890293094024e-16,"length_to_r2":4.47213595499958,"Kthroat":6}

{"a":5,"nec":-0.015915494309189534,"anec":-0.08916106508662669,"error":1.5265566588595902e-16,"length_to_r2":6.6332495807108,"Kthroat":4.32}

{"a":10,"nec":-0.007957747154594767,"anec":-0.07273548001038421,"error":0,"length_to_r2":9.16515138991168,"Kthroat":4.08}
Controle a=1: ANEC=-1/8; diferença máxima entre malhas ~3.12e-12. Reduzir NEC local reduz ANEC nesta grade, mas aumenta comprimento. K é apenas na garganta, não máximo global. Métrica suave, assintoticamente plana, t global temporal; sem CTC. Fonte efetiva G_ab/8π, não matéria realizável. Estabilidade, junção a exterior comum, tensor renormalizado e desigualdades quânticas não calculados. Geometrias rotativas não reavaliadas. Nenhuma evidência experimental.
## Reprodução
JavaScript V8, precisão dupla, versão exata indisponível.
```js
const rows=[];for(const a of [0.1,0.5,1,2,5,10]){const r0=1;const f=t=>{const s=Math.sin(t),c=Math.cos(t);return a*s*s/(r0*c+a*(1-c))**2};const sim=n=>{const h=Math.PI/2/n;let z=f(0)+f(Math.PI/2);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(i*h);return -z*h/3/(2*Math.PI)};const I=sim(4096),J=sim(8192);rows.push({a,nec:-1/(4*Math.PI*a),anec:J,error:Math.abs(I-J),length_to_r2:2*Math.sqrt(1+2*a),Kthroat:4+8/a**2})}console.log(JSON.stringify(rows,null,2));
```
## Referências
https://doi.org/10.1119/1.15620 ; https://doi.org/10.1103/PhysRevD.53.5496 ; https://doi.org/10.1103/PhysRevD.46.603
Próximo: especificar fonte dinâmica e testar estabilidade radial e QI com escala de curvatura controlada.