// Direct characteristic-13 exclusion of the reduced three-index support
// {3,4,19} arising from the degree-20 six-support candidate
// {3,4,9,10,12,19}. Binomial coefficients are computed over Z first,
// then reduced mod 13 (important because c=19 exceeds the characteristic).
function test(n,a,b,c,p){
 const mod=x=>((x%p)+p)%p,trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f};
 const mono=(v,e)=>mod(v)===0?[]:[...Array(e).fill(0),mod(v)];
 const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0))));
 const scale=(f,v)=>trim(f.map(x=>mod(x*v))),sub=(f,g)=>add(f,scale(g,-1));
 const mul=(f,g)=>{if(!f.length||!g.length)return [];const h=Array(f.length+g.length-1).fill(0);for(let i=0;i<f.length;i++)if(f[i])for(let j=0;j<g.length;j++)h[i+j]=mod(h[i+j]+f[i]*g[j]);return trim(h)};
 const inv=x=>{if(mod(x)===0)throw Error("zero inverse");let o=1,z=x,k=p-2;while(k){if(k&1)o=mod(o*z);z=mod(z*z);k>>=1}return o};
 const div=(f,g)=>{if(!g.length)throw Error("zero");let r=f.slice(),q=Array(Math.max(0,f.length-g.length+1)).fill(0),ig=inv(g.at(-1));while(r.length>=g.length){const k=r.length-g.length,t=mod(r.at(-1)*ig);q[k]=t;for(let i=0;i<g.length;i++)r[i+k]=mod(r[i+k]-t*g[i]);trim(r)}return [trim(q),r]};
 const rem=(f,g)=>div(f,g)[1],monic=f=>f.length?scale(f,inv(f.at(-1))):[];
 const gcd=(f,g)=>{while(g.length){const h=rem(f,g);f=g;g=h}return monic(f)};
 const egcd=(f,g)=>{let x=[1],y=[];while(g.length){const [q,r]=div(f,g);f=g;g=r;const t=sub(x,mul(q,y));x=y;y=t}const u=inv(f.at(-1));return [scale(f,u),scale(x,u)]};
 const choose=(i,j)=>{let r=1n;for(let k=1;k<=j;k++)r=r*BigInt(i-k+1)/BigInt(k);return Number(r%BigInt(p))};
 const A=choose(n,a),B=choose(n,b),C=choose(n,c),K=choose(b,a),L=choose(c,a),M=choose(c,b);
 const D=mod(C*L-A),E=mod(B-C*M);
 if(mod(E*(K-A))===0||mod(E*K)===0||mod(1-A)===0)return false;
 const D0=add([D],mono(E*K,b-a)),R=add([mod(C-1)],mono(E,b));
 if(gcd(D0,R).length!==1)return false;
 const L0=add(add(mono(1-B,c),mono(B,b)),[p-1]);
 const L1=add(add(mono(B*K-A,c-a),mono(-B*K,b-a)),[A]);
 const F=add(mul(L0,D0),mul(L1,R));
 if(F.length!==c+b-a+1)throw Error("unexpected leading coefficient loss");
 const df=trim(F.slice(1).map((x,i)=>mod(x*(i+1))));
 const sf=monic(div(F,gcd(F,df))[0]);
 const V=sub(mul(mono(K,b-a),R),mul(mono(1,b),D0));
 const X=Array.from({length:a+1},()=>[]);X[0]=scale(R,-1);X[a]=D0;
 const Q=Array.from({length:c+1},()=>[]);
 Q[0]=sub(scale(D0,-1),scale(V,B));
 Q[a]=add(Q[a],scale(D0,A));
 Q[c-b]=add(Q[c-b],scale(V,B));
 Q[c]=add(Q[c],scale(D0,1-A));
 function noRoots(f,H,J){
  const reduce=x=>rem(x,f),clean=x=>{while(x.length&&!x.at(-1).length)x.pop();return x};
  H=clean(H.map(reduce));J=clean(J.map(reduce));
  while(J.length){
   const lc=J.at(-1),g=gcd(lc,f);
   if(g.length>1){if(g.length===f.length)throw Error("unexpected full factor");return noRoots(g,H,J)&&noRoots(div(f,g)[0],H,J)}
   if(J.length===1)return true;
   const w=reduce(egcd(lc,f)[1]);let U=H.map(x=>x.slice());
   while(U.length>=J.length){const k=U.length-J.length,t=reduce(mul(U.at(-1),w));for(let j=0;j<J.length;j++)U[j+k]=reduce(sub(U[j+k],mul(t,J[j])));clean(U)}
   H=J;J=U;
  }
  return H.length===1&&gcd(H[0],f).length===1;
 }
 const answer=noRoots(sf,X,Q);
 console.log({prime:p,support:[a,b,c],binomialCoefficients:[A,B,C],KLM:[K,L,M],D,E,D0R_gcd:gcd(D0,R),Fy_degree:F.length-1,Fy_squarefree_degree:sf.length-1,noCommonSolution:answer});
 return answer;
}

// The p=13 reduction of S={3,4,9,10,12,19} has surviving indices
// {3,4,19}; the exact binomial factors at those indices are 9,9,7.
// The zeroed indices have binomial factors divisible by 13.
const ok=test(20,3,4,19,13);
if(!ok)throw Error("The reduced three-index CA system was not excluded.");
console.log("Direct F_13 three-index exclusion passed.");
