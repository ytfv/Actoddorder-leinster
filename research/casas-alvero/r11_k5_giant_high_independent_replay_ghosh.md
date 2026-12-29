# Independent giant-field high certificate replay

This is an independent exact replay of the final degree-13809 high-field filters
for masks1824/3680. It does not rely on numerical arithmetic, the other agent's
field arithmetic implementation, or the full CA conjecture.

Input is the authorized repository file `r11_k5_giant_low_tuple_base19.txt`.
Irreducibility/low resultant extraction were separately certified; this replay
checks all low root equations and high filters given that field.

Results:
- All five stored low roots satisfy H, P(1) and H(0) nonzero.
- gcd(H,H') is constant.
- gcd(H0(z), H0(13t+7z)) and gcd(H0(z), H0(15t+5z)) each degree1, evaluate zero at t.
  Pseudo-Euclidean trace (14,14),(14,13),...,(2,1).
- 1824 conic norm degree28; gcd(H0,N) degree0, trace (14,28),(28,14),(14,13),...,(1,0).
- 3680 H0(2t-c) nonzero; E3 nonzero of coefficient length13809, first coefficients
  5,14,18,13,10,17,1,0,16,4,5,6,2,2,2,1.

Reproduction uses base19 coefficient arrays, Kronecker convolution packed into
6-hex-digit blocks (19 coefficient length 13809: 18²*13809 < 16^6, so no carry),
reverse-series Newton quotient, and pseudo-remainders over the extension
(no inversion necessary in high gcds). The following JavaScript is exact;
replace the parse loader with file contents from the repository.

```javascript
const p=19,m=x=>(x%p+p)%p,iv=x=>{for(let i=1;i<p;i++)if(m(i*x)===1)return i;throw Error('zero')},tr=a=>{while(a.length&&!a[a.length-1])a.pop();return a},pa=(a,b)=>tr(Array.from({length:Math.max(a.length,b.length)},(_,i)=>m((a[i]||0)+(b[i]||0)))),ps=(a,b)=>tr(Array.from({length:Math.max(a.length,b.length)},(_,i)=>m((a[i]||0)-(b[i]||0)))),scale=(a,k)=>tr(a.map(x=>m(x*k)));
const width=6,hex=Array.from({length:19},(_,i)=>i.toString(16).padStart(width,'0'));
function pack(a){if(!a.length)return 0n;return BigInt('0x'+a.slice().reverse().map(x=>hex[x]).join(''))}
function unpack(x,n){if(!x)return [];let s=x.toString(16),r=[];for(let i=s.length;i>0&&r.length<n;i-=width)r.push(parseInt(s.slice(Math.max(0,i-width),i),16)%19);return tr(r)}
function conv(a,b,n=a.length+b.length-1){if(!a.length||!b.length||n<=0)return [];return unpack(pack(a)*pack(b),n)}
function field(f){let d=f.length-1,rev=f.slice().reverse(),g=[1];for(let k=2;k<2*d;k*=2){let n=Math.min(k,d),z=conv(rev.slice(0,n),g,n).map(x=>m(-x));z[0]=m((z[0]||0)+2);g=conv(g,z,n);if(n===d)break}let check=conv(rev,g,d);if(check.length!==1||check[0]!==1)throw Error('inverse series');let red=a=>{a=tr(a);if(a.length<=d)return a;let n=a.length-d,ar=a.slice(d).reverse(),qr=conv(ar,g,n);while(qr.length<n)qr.push(0);let q=qr.reverse(),r=ps(a,conv(q,f,a.length));if(r.length>d)throw Error('reduction');return r};let M=(a,b)=>red(conv(a,b)),A=pa,S=ps,C=a=>a?[m(a)]:[],P=(a,n)=>{let r=[1];while(n){if(n&1)r=M(r,a);a=M(a,a);n>>=1}return r};return {d,M,A,S,C,P,red}}
function poly(K){let {M,A,S,C}=K,trim=a=>{while(a.length&&!a.at(-1).length)a.pop();return a},add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>A(a[i]||[],b[i]||[]))),sub=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>S(a[i]||[],b[i]||[]))),scl=(a,c)=>trim(a.map(x=>M(x,c))),mul=(a,b)=>{if(!a.length||!b.length)return [];let r=Array.from({length:a.length+b.length-1},()=>[]);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)if(a[i].length&&b[j].length)r[i+j]=A(r[i+j],M(a[i],b[j]));return trim(r)},compose=(a,b)=>{let r=[];for(let i=a.length-1;i>=0;i--)r=add(mul(r,b),[a[i]]);return r},rem=(a,b)=>{a=a.slice();let lc=b.at(-1);while(a.length>=b.length){let k=a.length-b.length,c=a.at(-1);a=scl(a,lc);for(let j=0;j<b.length;j++)a[k+j]=S(a[k+j]||[],M(c,b[j]));trim(a)}return a},gcd=(a,b)=>{a=trim(a.slice());b=trim(b.slice());let trace=[];while(b.length){trace.push([a.length-1,b.length-1]);[a,b]=[b,rem(a,b)]}return {g:a,trace}},evalp=(a,z)=>a.reduceRight((r,c)=>A(M(r,z),c),[]);return {add,sub,scl,mul,compose,rem,gcd,evalp}}
function parse(){let rows={};for(let line of raw.split('\n')){if(!line.trim()||line.startsWith('#'))continue;let [k,s]=line.split(/\s+/);rows[k]=[...s].map(x=>parseInt(x,19))}return rows}
function setup(){let rows=parse(),K=field(rows.f),L=poly(K),{C,M,A,S,P}=K,Y=[[1],[0,1],rows.y,rows.v,rows.u],B=[];B[11]=[1];let Cn=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r)};for(let i=10;i>=6;i--){B[i]=[];for(let j=i+1;j<=11;j++)B[i]=S(B[i],M(C(m(Cn(20-i,j-i))),M(B[j],P(Y[i-6],j-i))))}let h=Array.from({length:14},()=>[]);for(let i=6;i<=11;i++)h[i-6]=M(C([7,14,18,5,15,5][i-6]),B[i]);h[13]=S([],h.reduce(A,[]));let H0=[[],...h];return {rows,K,L,Y,B,H:h,H0}}

let {K,L,Y,H,H0}=setup(),{M,A,S,C,P}=K,t=Y[4],b=Y[2],c=Y[3];
if (!Y.every(z=>!L.evalp(H,z).length) || !H[0].length || !H[13].length) throw Error('low');
let der=H.slice(1).map((h,i)=>M(h,C(m(i+1))));
if(L.gcd(H,der).g.length!==1)throw Error('squarefree');
for(let [a,b] of [[13,7],[15,5]]) {
  let g=L.gcd(H0,L.compose(H0,[M(t,C(a)),C(b)]));
  if(g.g.length!==2 || L.evalp(g.g,t).length)throw Error('affine');
}
let cc=A(A(M(C(13),M(t,t)),M(C(9),M(t,c))),M(C(5),M(c,c))),
ell=M(C(2),t),rr=[M(C(10),cc),M(C(9),t),C(5)],AA=[],BB=[];
for(let h of H0.slice().reverse()){
  let nA=L.add(L.mul(BB,rr),[h]),nB=L.add(AA,L.scl(BB,ell));AA=nA;BB=nB;
}
let norm=L.sub(L.add(L.mul(AA,AA),L.scl(L.mul(AA,BB),ell)),L.mul(rr,L.mul(BB,BB)));
if(L.gcd(H0,norm).g.length!==1)throw Error('conic');
if(!L.evalp(H0,S(M(C(2),t),c)).length)throw Error('3680 other root');
let e=[];
for(let [k,x,y,z] of [[-7,t,t,t],[2,t,t,c],[-8,t,c,c],[-6,t,b,b],[-7,t,b,c],[-8,c,c,c],[2,b,b,b],[-6,b,c,c]]) e=A(e,M(C(m(k)),M(x,M(y,z))));
if(!e.length)throw Error('E3');
console.log('independent giant high replay passed',e.slice(0,16));
```

The ring multiplication and pseudo-Euclidean remainder are purely algebraic, and
the independent replay agrees exactly with the prior certificate.
