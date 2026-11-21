function run(A,N,kind){let r=3,w=.5,h=1/N;const f=x=>kind==="constant"?A:A*Math.sin(Math.PI*x);const F=(x,r,w)=>[w,-r*f(x)**2];let min=r;for(let i=0;i<N;i++){let x=i*h;let a=F(x,r,w),b=F(x+h/2,r+h*a[0]/2,w+h*a[1]/2),c=F(x+h/2,r+h*b[0]/2,w+h*b[1]/2),d=F(x+h,r+h*c[0],w+h*c[1]);r+=h*(a[0]+2*b[0]+2*c[0]+d[0])/6;w+=h*(a[1]+2*b[1]+2*c[1]+d[1])/6;min=Math.min(min,r)}return {A,N,kind,r,w,min}}
const rows=[];for(const A of [0,.1,.3,.6])for(const N of [20,40,80,160])for(const k of ["constant","pulse"])rows.push(run(A,N,k));
const maxExact=Math.max(...rows.filter(x=>x.kind==="constant").map(x=>Math.abs(x.r-(x.A===0?3.5:3*Math.cos(x.A)+.5*Math.sin(x.A)/x.A))));
const ratios=[.1,.3,.6].map(A=>{let a=rows.filter(x=>x.A===A&&x.kind==="pulse");return {A,ratio:Math.abs((a[0].w-a[1].w)/(a[1].w-a[2].w))}});
const tests={exact:maxExact<1e-8,convergence:ratios.every(x=>x.ratio>15&&x.ratio<17),positiveRadius:rows.every(x=>x.min>0),focusing:rows.every(x=>x.w<=.5+1e-12)};
if(!Object.values(tests).every(Boolean))throw Error("test failure");
const result={date:"2026-11-21",software:"JavaScript V8, IEEE 754 double, RK4",classification:"numerical characteristic boundary only",parameters:{r0:3,w0:.5,interval:[0,1],units:"geometrized",scalarNormalization:"phi=sqrt(4*pi)*physical scalar"},rows,maxExact,ratios,tests};

console.log(JSON.stringify(result,null,2));
