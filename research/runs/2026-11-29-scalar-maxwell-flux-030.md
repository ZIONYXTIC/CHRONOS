# CHRONOS 030 — 2026-11-29
Escopo, README, hipóteses, índices e relatório 029 consultados; listagem integral do diretório runs não disponível pelo método usado. Continuação da hipótese de fonte composta.
## Modelo
G=c=r0=1; r=1+s-a, s=sqrt(l²+a²), a>0. Métrica ultrastática. Einstein: 8πρ=(1-r'²-2rr'')/r², 8πpr=-(1-r'²)/r², 8πpt=r''/r. Escalar radial mínimo com potencial arbitrário satisfaz ρ+pt=0; Maxwell radial elétrico ou magnético sem correntes, minimamente acoplado, tem ρEM=Q²/(8πr⁴), prEM=-ρEM, ptEM=ρEM, Q²=Qe²+Qm² constante por Gauss. Portanto Q² requerido=4πr⁴(ρ+pt)=a²(a-1)r²/(2s³). Na garganta Q²=(a-1)/(2a); no infinito Q²→0. Para a<1 é negativo; para a>1 é positivo mas não constante. Só a=1, Q=0, passa esta condição necessária, recuperando o phantom da rodada 029. Maxwell não altera NEC radial, que é -r''/(4πr)<0. Não há solução composta com Maxwell livre não trivial nesta família, independentemente do potencial escalar. Correntes, acoplamentos variáveis e eletrodinâmica não linear não foram testados.
## Cálculo
42 pontos, 6 parâmetros e 7 posições. JavaScript V8, precisão dupla, versão exata indisponível. Erro absoluto máximo entre duas expressões algébricas 1.5825783373028852e-12; NEC negativa em todos. Não é integração dinâmica nem validação independente das equações de Einstein. 
```js
const rows=[];for(const a of [.5,1,2,5,10,100])for(const l of [0,.5,1,2,5,10,100]){const s=Math.hypot(l,a),r=1+s-a,d=l/s,dd=a*a/s**3;const rho=(1-d*d-2*r*dd)/(8*Math.PI*r*r),pr=-(1-d*d)/(8*Math.PI*r*r),pt=dd/(8*Math.PI*r);rows.push({a,l,q2:4*Math.PI*r**4*(rho+pt),analytic:a*a*(a-1)*r*r/(2*s**3),nec:rho+pr})}const error=Math.max(...rows.map(x=>Math.abs(x.q2-x.analytic)));if(error>1e-9||!rows.every(x=>x.nec<0))throw Error("test");
console.log(JSON.stringify({rows,error}));
```
## Limites
Dois extremos assintoticamente planos, t temporal global, sem CTC. Sem junção a exterior comum, defasagem, estabilidade ou tensor renormalizado. Geometrias rotativas não reavaliadas. Nenhuma evidência experimental. Próxima hipótese: acoplamento escalar-Maxwell dependente do campo, reconstrução da função de acoplamento e verificação das equações de matéria e regularidade assintótica. Barreira: fonte estável fisicamente admissível e NEC negativa.
## Referências
https://doi.org/10.1119/1.15620 ; https://doi.org/10.1103/PhysRevD.53.5496 ; https://doi.org/10.1103/PhysRevD.46.603 (referências já registradas, sem nova consulta editorial).
