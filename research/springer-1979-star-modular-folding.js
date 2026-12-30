// Exact PSL2(Z)=C2*C3 subgroup folding and parabolic detector.
// Input matrices are BigInt rational arrays from torsion-aware backend.
// Full factor cycles are completed at each path edge, with DSU folds.
// A cycle of the partial action of T=S R detects a conjugate of T^m.
// Word size cap is operational, not a negative membership result.
const {G,Q,m,tr,det,inv,I,fmt,pkey,isCentral}=require("./springer-1979-star-torsion-folding.js");

const MS=[Q(0),Q(-1),Q(1),Q(0)],MR=[Q(0),Q(-1),Q(1),Q(1)],MRI=inv(MR);
function modularWord(g,maxWord=200000){if(g.some(q=>q[1]!==1n)||fmt(det(g))!=="1/1")throw Error("nonintegral modular matrix");let [a,b,c,d]=g.map(q=>q[0]),w=[];function T(q){if(q>BigInt(maxWord)||q<-BigInt(maxWord)||w.length+2*Number(q<0n?-q:q)>maxWord)throw Error("modular word limit");let t=q<0n?[2,0]:[0,1];for(let i=0n;i<(q<0n?-q:q);i++)w.push(...t)}
 while(c){let q=a/c;T(q);w.push(0);[a,b,c,d]=[c,d,-a+q*c,-b+q*d];if(w.length>maxWord)throw Error("modular word limit")}if(a!==1n&&a!==-1n)throw Error("bad modular triangular matrix");T(b/a);return w}
function wordMat(w){let g=I;for(let i of w)g=m(g,[MS,MR,MRI][i]);return g}
function invWord(w){return w.slice().reverse().map(i=>[0,2,1][i])}
function modularFold(gs,maxWord=200000){
 let par=[],ts=[],queue=[];function node(){let x=par.length;par.push(x);ts.push([-1,-1,-1]);return x}node();
 function find(x){while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x}
 function merge(a,b){a=find(a);b=find(b);if(a===b)return;if(a>b)[a,b]=[b,a];par[b]=a;for(let l=0;l<3;l++)if(ts[b][l]>=0){if(ts[a][l]<0)ts[a][l]=ts[b][l];else queue.push([ts[a][l],ts[b][l]])}}
 function arc(a,l,b){a=find(a);b=find(b);if(ts[a][l]<0)ts[a][l]=b;else queue.push([ts[a][l],b]);let z=[0,2,1][l];if(ts[b][z]<0)ts[b][z]=a;else queue.push([ts[b][z],a])}
 function edge(a,l,b){if(l===0){arc(a,0,b)}else{if(l===2)[a,b]=[b,a];let c=node();arc(a,1,b);arc(b,1,c);arc(c,1,a)}while(queue.length){let [x,y]=queue.pop();merge(x,y)}}
 let words=[];for(let g of gs){let w=modularWord(g,maxWord);words.push(w);if(pkey(wordMat(w))!==pkey(g))throw Error("word conversion mismatch");let u=0;for(let i=0;i<w.length;i++){let v=i===w.length-1?0:node();edge(u,w[i],v);u=v}}
 let roots=par.map((_,i)=>i).filter(i=>find(i)===i),base=find(0);function step(u,l){let t=ts[find(u)][l];return t<0?-1:find(t)}
 function accepts(w){let u=base;for(let l of w){u=step(u,l);if(u<0)return false}return u===base}
 function member(g){return accepts(modularWord(g,maxWord))}
 for(let w of words)if(!accepts(w))throw Error("modular fold lost input");
 function Tstep(u){let v=step(u,0);return v<0?-1:step(v,1)}
 let seen=new Set(),cycle=null;for(let u of roots){if(seen.has(u))continue;let path=[],at=new Map(),v=u;while(v>=0&&!seen.has(v)&&!at.has(v)){at.set(v,path.length);path.push(v);v=Tstep(v)}if(v>=0&&at.has(v)){cycle={u:v,length:path.length-at.get(v)};break}for(let x of path)seen.add(x)}
 let parabolic=null;if(cycle){let paths=new Map([[base,[]]]),q=[base];for(let u of q){if(u===cycle.u)break;for(let l=0;l<3;l++){let v=step(u,l);if(v<0||paths.has(v))continue;paths.set(v,[...paths.get(u),l]);q.push(v)}}let w=paths.get(cycle.u);if(!w)throw Error("cycle unreachable");let z=[...w];for(let i=0;i<cycle.length;i++)z.push(0,1);z.push(...invWord(w));if(!accepts(z))throw Error("parabolic loop not accepted");let g=wordMat(z);if(fmt(mul(tr(g),tr(g)))!=="4/1"||isCentral(g))throw Error("bad parabolic witness");parabolic={word:z,matrix:g,length:cycle.length}}
 return {member,accepts,parabolic,vertices:roots.length,wordLengths:words.map(w=>w.length)}
}
function egcd(a,b){if(!b)return [a<0n?-a:a,a<0n?-1n:1n,0n];let [g,u,v]=egcd(b,a%b);return[g,v,u-(a/b)*v]}
function globalBasis(localPs){let B=I;for(let P of localPs){if(P.some(q=>q[1]!==1n))throw Error("local basis not integral");let modulus=det(P)[0];if(modulus<0n)modulus=-modulus;if(!modulus)throw Error("singular lattice");let Adj=inv(P); // adjugate, not inverse, from helper
 for(let row=0;row<2;row++){let R=m(Adj,B),a=R[2*row][0],b=R[2*row+1][0];if(R[2*row][1]!==1n||R[2*row+1][1]!==1n)throw Error("nonintegral congruence");if(!a&&!b)continue;let [g,u,v]=egcd(a,b),k=modulus/G(modulus,g),K=[Q(k*u),Q(-b/g),Q(k*v),Q(a/g)];B=m(B,K)}}return B}

module.exports={modularWord,wordMat,invWord,modularFold,globalBasis};
if(require.main===module){
 let X=[Q(3),Q(5),Q(-2),Q(-3)],Y=[Q(44516944447n),Q(111975641581n),Q(-17698120010n),Q(-44516944447n)];
 let f=modularFold([X,Y]),u=modularFold([m(MS,MR)]);
 if(f.parabolic||!f.member(X)||!f.member(Y)||!u.parabolic)throw Error("modular folding test mismatch");
 console.log(JSON.stringify({dihedral:{vertices:f.vertices,wordLengths:f.wordLengths,parabolic:!!f.parabolic},unipotent:u.parabolic.matrix.map(fmt)},null,2));
}
