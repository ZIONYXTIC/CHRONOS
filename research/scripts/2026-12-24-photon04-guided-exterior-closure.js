// CHRONOS: guided null paths, not free geodesics. G=c=R=1.
const rows=[];
for(const a of [0,2,Math.sqrt(2*Math.E),2.5,3,6]) for(const L of [.5,1,2]) for(const re of [2,3,5]) {
 const r=1/Math.sqrt(2), A=a*r*r*Math.exp(-r*r), loop=2*Math.PI*(r-A), radial=2*(re-r);
 const n=loop < -1e-12 ? Math.floor(radial/(-loop))+1 : null;
 const dt=n===null?null:radial+n*loop;
 // Independent midpoint quadrature of dt along radial and angular segments.
 let numeric=null;
 if(n!==null){let s=0;for(let i=0;i<4096;i++)s+=(r-A)*2*Math.PI*n/4096;numeric=radial+s;}
 rows.push({a,L,re,r,A,loop,radial,n,dt,numeric,error:n===null?null:Math.abs(dt-numeric),previous:n===null?null:radial+(n-1)*loop,NEC_witness:-Math.abs(a)*(4+2/L**2)/Math.E});
}
const valid=rows.filter(x=>x.n!==null);
const result={date:"2026-12-24",software:"ECMAScript V8, binary64",rows,summary:{cases:rows.length,negative:valid.length,maxError:Math.max(...valid.map(x=>x.error)),minimal:valid.every(x=>x.previous>=-1e-12&&x.dt<0)}};

console.log(JSON.stringify(result,null,2));
