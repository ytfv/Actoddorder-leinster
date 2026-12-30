// Exact fixed alternating skeleton all-exponent cusp algorithm.
// Projective rational lambda=117/2125, eigenbasis P from third STAR.
const G=(a,b)=>b?G(b,a%b):a<0n?-a:a,Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw 0;if(d<0n){n=-n;d=-d}let g=G(n,d);return[n/g,d/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),m=(A,B)=>[add(mul(A[0],B[0]),mul(A[1],B[2])),add(mul(A[0],B[1]),mul(A[1],B[3])),add(mul(A[2],B[0]),mul(A[3],B[2])),add(mul(A[2],B[1]),mul(A[3],B[3]))],tr=A=>add(A[0],A[3]),det=A=>sub(mul(A[0],A[3]),mul(A[1],A[2])),inv=A=>[A[3],neg(A[1]),neg(A[2]),A[0]],I=[Q(1),Q(0),Q(0),Q(1)],solve=(M,r)=>{let T=M.map((a,i)=>[a[0],a[2],a[1],a[3],r[i]]);for(let j=0;j<4;j++){let k=T.findIndex((z,i)=>i>=j&&z[j][0]);if(k<0)throw 1;[T[j],T[k]]=[T[k],T[j]];let d=T[j][j];T[j]=T[j].map(q=>div(q,d));for(let i=0;i<4;i++)if(i!==j){let f=T[i][j];T[i]=T[i].map((q,l)=>sub(q,mul(f,T[j][l])))}}return T.map(a=>a[4])},fmt=a=>a[0]+"/"+a[1],A=[Q(1,2),Q(-3,2),Q(1,2),Q(1,2)]; 
function build(x,y,z,t,X,Y,den){let u=div(add(Q(1),Q(X,den)),Q(2)),w=div(sub(Q(Y,den),sub(mul(Q(2),y),Q(1))),Q(6)),v=add(sub(mul(Q(2),y),Q(1)),mul(Q(3),w)),C=[u,v,w,sub(Q(1),u)],B=solve([I,A,C,m(C,A)],[Q(1),x,z,t]);let D=solve([m(m(A,B),C),m(m(inv(A),B),C),m(m(A,inv(B)),C),m(m(A,B),inv(C))],[Q(0),tr(m(m(inv(A),B),C)),tr(m(m(A,inv(B)),C)),tr(m(m(A,B),inv(C)))]);return [A,B,C,D]}

let [Aa,B,C,D]=build(Q(-2786,1105),Q(-712981,271830),Q(-271,246),Q(-916,205),-688294,-892316,271830),H=[Aa,inv(Aa),B,inv(B),C,inv(C),D,inv(D)],P=[Q(-5),Q(3),Q(1),Q(1)],Pi=inv(P).map(q=>div(q,det(P))),E=H.map(g=>m(m(Pi,g),P)),lam=Q(117,2125),pr=[3n,5n,13n,17n],sv=[2,-3,1,-1],powers=new Map([[0,Q(1)]]),pow=n=>{if(!powers.has(n))powers.set(n,n>0?Q(117n**BigInt(n),2125n**BigInt(n)):Q(2125n**BigInt(-n),117n**BigInt(-n)));return powers.get(n)},val=(x,p)=>{if(!x)return Infinity;let k=0;while(x%p===0n){x/=p;k++}return k},qval=(q,p)=>q[0]?val(q[0],p)-val(q[1],p):Infinity;
const Gens=[];function walk(M,w,last,n){if(w.length)Gens.push({M,w,V:pr.map(p=>M.map(q=>qval(q,p)))});if(!n)return;for(let i=0;i<8;i++)if((i>>1)!==(last>>1))walk(m(M,E[i]),w+i,i,n-1)}walk(I,"",-2,1);
const exps=[[1,0],[0,1],[0,-1],[-1,0],[0,0]],gg=(a,b)=>b?gg(b,a%b):Math.abs(a);
function lines(v,s){let out=[],seen=new Set();for(let i=0;i<5;i++)if(Number.isFinite(v[i]))for(let j=i+1;j<5;j++)if(Number.isFinite(v[j])){let a=exps[i][0]-exps[j][0],b=exps[i][1]-exps[j][1],c=(v[j]-v[i])/s,z=gg(a,b);a/=z;b/=z;c/=z;if(a<0||!a&&b<0){a=-a;b=-b;c=-c}if(!Number.isInteger(c))continue;let k=[a,b,c].join(",");if(!seen.has(k)){seen.add(k);out.push([a,b,c])}}return out}
function minimum(v,s,x,y){let a=v.map((z,i)=>z+s*(exps[i][0]*x+exps[i][1]*y)),m=Math.min(...a);return a.filter(z=>z===m).length>=2}
function inter(l,k){let [a,b,c]=l,[d,e,f]=k,z=a*e-b*d;if(!z)return a===d&&b===e&&c===f?l:null;let x=(c*e-b*f)/z,y=(a*f-c*d)/z;return Number.isInteger(x)&&Number.isInteger(y)?[x,y]:null}
const sq=n=>{if(n<0n)return null;if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:null;x=y}},sqrtQ=q=>{let a=sq(q[0]),b=sq(q[1]);return a===null||b===null?null:Q(a,b)};
function roots(a,b,c){if(!a[0])return b[0]?[div(neg(c),b)]:[];let d=sqrtQ(sub(mul(b,b),mul(Q(4),mul(a,c))));if(!d)return[];return [div(add(neg(b),d),mul(Q(2),a)),div(sub(neg(b),d),mul(Q(2),a))]}
function candidatesOnLine(l,C){let [a,b,c]=l,offX,offY,kx,ky;if(!b){offX=c;offY=0;kx=0;ky=1}else{offX=0;offY=c/b;kx=1;ky=-a/b}if(!Number.isInteger(offY)||!Number.isInteger(ky))throw 0;let U=Q(0),V=Q(0),W=Q(0);for(let i=0;i<4;i++){let [x,y]=exps[i],o=x*offX+y*offY,k=x*kx+y*ky,z=mul(C[i],pow(o));if(k===1)U=add(U,z);else if(k===-1)V=add(V,z);else if(k===0)W=add(W,z);else throw 1}let ans=[];for(let t of [2,-2]){let c=sub(W,Q(t));if(!U[0]&&!V[0]&&!c[0]){for(let e=-5;e<=5;e++)ans.push([offX+kx*e,offY+ky*e]);continue}for(let r of roots(U,c,V))if(r[0]>0n){let e=qval(r,13n);if(Number.isFinite(e)&&fmt(r)===fmt(pow(e)))ans.push([offX+kx*e,offY+ky*e])}}return ans}
function search(g,k){let V=pr.map((p,i)=>{let a=g.V[i],b=k.V[i];return[a[0]+b[0],a[1]+b[2],a[2]+b[1],a[3]+b[3],0]}),ls=V.map((v,i)=>lines(v,sv[i]));if(ls.some(x=>!x.length))return[];let pts=new Map(),ls0=ls[0];for(let i=1;i<4;i++){let next=new Map();for(let a of ls0)for(let b of ls[i]){let z=inter(a,b);if(!z)continue;if(z.length===2){if(V.every((v,j)=>minimum(v,sv[j],...z)))pts.set(z.join(","),z)}else next.set(z.join(","),z)}ls0=[...next.values()];if(!ls0.length)break}
let C=[mul(g.M[0],k.M[0]),mul(g.M[1],k.M[2]),mul(g.M[2],k.M[1]),mul(g.M[3],k.M[3])];for(let l of ls0)for(let z of candidatesOnLine(l,C))pts.set(z.join(","),z);let out=[];for(let [x,y] of pts.values()){if((x+y)%2)continue;let n=(x+y)/2,mn=(x-y)/2;if(!n||!mn)continue;let t=C.reduce((a,b,i)=>add(a,mul(b,pow(exps[i][0]*x+exps[i][1]*y))),Q(0));if(t[1]===1n&&(t[0]===2n||t[0]===-2n)){let X=[pow(n),Q(0),Q(0),pow(-n)],Y=[pow(mn),Q(0),Q(0),pow(-mn)],M=m(m(m(X,g.M),Y),k.M);if(M[1][0]||M[2][0]||fmt(M[0])!==fmt(M[3]))out.push({g:g.w,k:k.w,n,m:mn,t:fmt(t),M:m(m(P,M),Pi).map(fmt)})}}return out}

// General arbitrary-power skeleton cusp test in rational split eigenbasis.
// Returns a concrete subgroup expression/matrix, or null for this skeleton.
const absn=x=>x<0n?-x:x, same=(a,b)=>fmt(a)===fmt(b),central=M=>!M[1][0]&&!M[2][0]&&same(M[0],M[3]),diagPow=n=>[pow(n),Q(0),Q(0),pow(-n)],hM=diagPow(1);
function result(M,w,why){let t=tr(M);if(t[1]!==1n||(absn(t[0])!==2n)||central(M))throw Error("bad cusp witness");return{why,w,trace:fmt(t),matrix:m(m(P,M),Pi).map(fmt)}}
function general(gs,cache=new Map()){
 const memo=gs.map(g=>g.M.map(fmt).join(",")).join(";");
 if(cache.has(memo))return null;
 const r=gs.length;if(!r)return null;
 for(let i=0;i<r;i++){let g=gs[i],Z=g.M.map(q=>!q[0]);if(!Z.some(Boolean))continue;
   let diag=Z[1]&&Z[2],anti=Z[0]&&Z[3];
   if(!diag&&!anti){
     let gh=m(m(g.M,hM),inv(g.M)),U=m(m(m(hM,gh),inv(hM)),inv(gh));
     return result(U,"[h,("+g.w+")h("+g.w+")^-1]","one endpoint collision");
   }
   if(r===1){cache.set(memo,true);return null}
   let j=(i+1)%r,merged={M:m(g.M,gs[j].M),w:"("+g.w+")("+gs[j].w+")"},out=[merged];
   for(let k=2;k<r;k++)out.push(gs[(i+k)%r]);
   let z=general(out,cache);if(z)return z;cache.set(memo,true);return null;
 }
 if(r===1){let g=gs[0];for(let t of [2,-2])for(let q of roots(g.M[0],Q(-t),g.M[3]))if(q[0]>0n){let n=qval(q,13n);if(Number.isInteger(n)&&same(q,pow(n))){let M=m(diagPow(n),g.M);if(!central(M))return result(M,"h^"+n+"("+g.w+")","quadratic root")}}
   cache.set(memo,true);return null;
 }
 // Here lambda=117/2125 (positive projective choice), v13(lambda)=1, p odd.
 let lo=0,hi=0;for(let g of gs){let v=g.M.map(q=>qval(q,13n));lo+=Math.min(...v);hi+=Math.max(...v)}
 let B=Math.max(0,Math.floor(Math.max((hi-lo)/2,hi/r)));
 for(let i=0;i<r;i++)for(let n=-B;n<=B;n++){
   let j=(i+r-1)%r,merged={M:m(m(gs[j].M,diagPow(n)),gs[i].M),w:"("+gs[j].w+")h^"+n+"("+gs[i].w+")"},out=[];
   for(let k=1;k<r-1;k++)out.push(gs[(i+k)%r]);out.push(merged);
   let z=general(out,cache);if(z)return z;
 }
 cache.set(memo,true);return null;
}

let cache=new Map(),hit=null,counts=[];function go(gs,r){if(hit)return;if(!r){counts[counts.length-1]++;hit=general(gs,cache);return}for(let g of Gens){go([...gs,g],r-1);if(hit)return}}for(let r=1;r<=4&&!hit;r++){counts.push(0);go([],r)}console.log(JSON.stringify({counts,cache:cache.size,hit},null,2));
