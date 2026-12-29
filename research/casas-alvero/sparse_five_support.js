// Exact necessary-condition sieve for degree-20 centred supports of size five.
// The singleton, pair and triple finite-field tests are copied from
// sparse_four_support.js; the direct triple test is conservative:
// true means no residual CA witness configuration exists.
function mod(x,p){return ((x%p)+p)%p;}
function chooseExact(n,k){
  let r=1n;
  for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);
  return r;
}
function cmod(n,k,p){return Number(chooseExact(n,k)%BigInt(p));}
function invmod(x,p){
  x=mod(x,p);
  for(let j=1;j<p;j++)if(mod(j*x,p)===1)return j;
  throw Error("no inverse");
}
function powmod(x,e,p){
  let r=1;
  for(let i=0;i<e;i++)r=mod(r*x,p);
  return r;
}
function gcdInt(a,b){return b?gcdInt(b,a%b):a;}
function singlePossible(m,p){return cmod(20,m,p)===1;}
function pairPossible(a,b,p){
  const A=cmod(20,a,p),B=cmod(20,b,p),K=cmod(b,a,p);
  if(!A||!B)return false;
  const v=mod((A-1)*invmod(B,p),p);
  if(v===0)return false;
  const r=mod(K-A,p),z=mod(v-A+1,p);
  if(r===0)return z===0; // conservative degenerate branch
  const t=mod(z*invmod(r,p),p),u=mod(A*t-A+1,p),d=gcdInt(b,b-a);
  return t!==0&&u!==0&&powmod(t,b/d,p)===powmod(u,(b-a)/d,p);
}

// Exact univariate polynomial arithmetic over F_p.
function tripleNoSolution(n,a,b,c,p,direct=true){
  const trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f;};
  const mono=(q,e)=>mod(q,p)===0?[]:[...Array(e).fill(0),mod(q,p)];
  const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0),p)));
  const scale=(f,q)=>trim(f.map(v=>mod(v*q,p)));
  const sub=(f,g)=>add(f,scale(g,-1));
  const mul=(f,g)=>{
    if(!f.length||!g.length)return [];
    const h=Array(f.length+g.length-1).fill(0);
    for(let i=0;i<f.length;i++)if(f[i])for(let j=0;j<g.length;j++)h[i+j]=mod(h[i+j]+f[i]*g[j],p);
    return trim(h);
  };
  const inv=x=>{if(mod(x,p)===0)throw Error("zero inverse");let r=1,z=x,k=p-2;while(k){if(k&1)r=mod(r*z,p);z=mod(z*z,p);k>>=1;}return r;};
  const div=(f,g)=>{
    if(!g.length)throw Error("division by zero");
    let r=f.slice(),q=Array(Math.max(0,f.length-g.length+1)).fill(0),ig=inv(g.at(-1));
    while(r.length>=g.length){
      const k=r.length-g.length,t=mod(r.at(-1)*ig,p);q[k]=t;
      for(let i=0;i<g.length;i++)r[i+k]=mod(r[i+k]-t*g[i],p);
      trim(r);
    }
    return [trim(q),r];
  };
  const rem=(f,g)=>div(f,g)[1];
  const monic=f=>f.length?scale(f,inv(f.at(-1))):[];
  const gcd=(f,g)=>{while(g.length){const h=rem(f,g);f=g;g=h;}return monic(f);};
  const egcd=(f,g)=>{
    let a=[1],b=[];
    while(g.length){const [q,r]=div(f,g),t=sub(a,mul(q,b));f=g;g=r;a=b;b=t;}
    const t=inv(f.at(-1));return [scale(f,t),scale(a,t)];
  };
  const ch=(i,j)=>Number(chooseExact(i,j)%BigInt(p));
  const A=ch(n,a),B=ch(n,b),C=ch(n,c),K=ch(b,a),L=ch(c,a),M=ch(c,b);
  const D=mod(C*L-A,p),E=mod(B-C*M,p);
  if(!direct&&(mod(E*(K-A),p)===0||mod(E*K,p)===0||mod(1-A,p)===0))return false;
  const D0=add([D],mono(E*K,b-a)),R=add([mod(C-1,p)],mono(E,b));
  if(!direct&&gcd(D0,R).length!==1)return false;
  const L0=add(add(mono(1-B,c),mono(B,b)),[p-1]);
  const L1=add(add(mono(B*K-A,c-a),mono(-B*K,b-a)),[A]);
  const F=add(mul(L0,D0),mul(L1,R));
  if(!F.length)return false;
  if(!direct&&F.length!==c+b-a+1)throw Error("unexpected leading coefficient drop");
  function rad(f){
    if(f.length<=1)return [1];
    const df=trim(f.slice(1).map((x,i)=>mod(x*(i+1),p)));
    if(!df.length)return rad(f.filter((_,i)=>i%p===0));
    const g=gcd(f,df),w=div(f,g)[0],r=rad(g);
    return monic(div(mul(w,r),gcd(w,r))[0]);
  }
  let sf=rad(F);
  if(direct&&sf[0]===0)sf=sf.slice(1);
  if(sf.length<=1)return true;
  const V=sub(mul(mono(K,b-a),R),mul(mono(1,b),D0));
  const H=Array.from({length:a+1},()=>[]);
  H[0]=scale(R,-1);H[a]=D0;
  const Q=Array.from({length:c+1},()=>[]);
  Q[0]=sub(scale(D0,-1),scale(V,B));
  Q[a]=add(Q[a],scale(D0,A));
  Q[c-b]=add(Q[c-b],scale(V,B));
  Q[c]=add(Q[c],scale(D0,1-A));
  function noRoots(f,U,W){
    const r=x=>rem(x,f),clean=x=>{while(x.length&&!x.at(-1).length)x.pop();return x;};
    U=clean(U.map(r));W=clean(W.map(r));
    while(W.length){
      const lc=W.at(-1),g=gcd(lc,f);
      if(g.length>1){
        if(g.length===f.length)throw Error("unexpected full gcd");
        return noRoots(g,U,W)&&noRoots(div(f,g)[0],U,W);
      }
      if(W.length===1)return true;
      const w=r(egcd(lc,f)[1]),T=U.map(x=>x.slice());
      while(T.length>=W.length){
        const k=T.length-W.length,t=r(mul(T.at(-1),w));
        for(let j=0;j<W.length;j++)T[j+k]=r(sub(T[j+k],mul(t,W[j])));
        clean(T);
      }
      U=W;W=T;
    }
    return U.length===1&&gcd(U[0],f).length===1;
  }
  return noRoots(sf,H,Q);
}
function triplePossible(a,b,c,p){return !tripleNoSolution(20,a,b,c,p,true);}

function choose(arr,k){
  const out=[];
  function rec(i,cur){
    if(cur.length===k){out.push(cur.slice());return;}
    for(let j=i;j<=arr.length-(k-cur.length);j++)rec(j+1,[...cur,arr[j]]);
  }
  rec(0,[]);
  return out;
}
function allSupports(k){
  return choose(Array.from({length:18},(_,i)=>i+2),k);
}
function binomialPrunedFive(S){
  return (S.includes(4)||S.includes(16))
    &&S.includes(19)
    &&S.some(i=>[2,3,17,18].includes(i))
    &&(S.includes(10)||(S.includes(5)&&S.includes(15)));
}
function possibleResidualSubsupport(T,p){
  for(let k=1;k<=Math.min(3,T.length);k++){
    for(const U of choose(T,k)){
      if(k===1&&singlePossible(U[0],p))return {U,method:"single"};
      if(k===2&&pairPossible(U[0],U[1],p))return {U,method:"pair"};
      if(k===3&&triplePossible(U[0],U[1],U[2],p))return {U,method:"triple"};
    }
  }
  return null;
}
function primeFilter(S,p,allowed){
  const T=S.filter(i=>allowed.includes(i));
  if(T.length===0)return {keep:false,T,reason:"residual polynomial would be X^20"};
  const possible=possibleResidualSubsupport(T,p);
  if(possible)return {keep:true,T,possible};
  // Residual support larger than three is not tested by this checker.
  if(T.length>3)return {keep:true,T,unresolved:"residual support size > 3"};
  return {keep:false,T,reason:"all nonempty residual supports of size <= 3 excluded"};
}

const allowed={
  2:[4,16],
  3:[2,9,10,11,18,19],
  5:[5,10,15],
  11:[2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19],
  13:[2,3,4,5,6,7,13,14,15,16,17,18,19],
  17:[2,3,17,18,19],
  19:[19]
};

function run(){
  const raw=allSupports(5),candidates=raw.filter(binomialPrunedFive);
  const p17=candidates.map(S=>({S,...primeFilter(S,17,allowed[17])}));
  const p17Survivors=p17.filter(r=>r.keep).map(r=>r.S);
  const p13=p17Survivors.map(S=>({S,...primeFilter(S,13,allowed[13])}));
  const p3=p17Survivors.map(S=>({S,...primeFilter(S,3,allowed[3])}));
  const p2=p17Survivors.map(S=>({S,...primeFilter(S,2,allowed[2])}));
  const p5=p17Survivors.map(S=>({S,...primeFilter(S,5,allowed[5])}));
  const p19=p17Survivors.map(S=>({S,...primeFilter(S,19,allowed[19])}));
  const p13Keep=new Set(p13.filter(r=>r.keep).map(r=>r.S.join(",")));
  const p3Keep=new Set(p3.filter(r=>r.keep).map(r=>r.S.join(",")));
  const final=p17Survivors.filter(S=>p13Keep.has(S.join(","))&&p3Keep.has(S.join(",")));
  const p11=final.map(S=>({S,...primeFilter(S,11,allowed[11])}));
  return {
    raw_supports:raw.length,
    binomial_candidates:candidates.length,
    p17:{eliminated:p17.filter(r=>!r.keep).length,survivors:p17Survivors.length},
    p13_on_p17_survivors:{eliminated:p13.filter(r=>!r.keep).length,survivors:p13.filter(r=>r.keep).length},
    p3_on_p17_survivors:{eliminated:p3.filter(r=>!r.keep).length,survivors:p3.filter(r=>r.keep).length},
    p2_on_p17_survivors:{eliminated:p2.filter(r=>!r.keep).length,survivors:p2.filter(r=>r.keep).length},
    p5_on_p17_survivors:{eliminated:p5.filter(r=>!r.keep).length,survivors:p5.filter(r=>r.keep).length},
    p19_on_p17_survivors:{eliminated:p19.filter(r=>!r.keep).length,survivors:p19.filter(r=>r.keep).length},
    combined_survivors:final.length,
    p11_diagnostic:{
      eliminated:p11.filter(r=>!r.keep).length,
      possible_small_residual:p11.filter(r=>r.keep&&r.possible).length,
      require_residual_size_four_or_more:p11.filter(r=>r.keep&&r.unresolved).length
    },
    final_supports:final,
    p13_unresolved_large:p13.filter(r=>r.keep&&r.unresolved).map(r=>({S:r.S,T:r.T})),
    p11_unresolved_large:p11.filter(r=>r.keep&&r.unresolved).map(r=>({S:r.S,T:r.T}))
  };
}
const result=run();
console.log(JSON.stringify(result,null,2));
if(result.raw_supports!==8568||result.binomial_candidates!==104||
   result.p17.eliminated!==46||result.p17.survivors!==58||
   result.p13_on_p17_survivors.eliminated!==16||
   result.p3_on_p17_survivors.eliminated!==4||
   result.p2_on_p17_survivors.eliminated!==0||
   result.p5_on_p17_survivors.eliminated!==0||
   result.p19_on_p17_survivors.eliminated!==0||
   result.combined_survivors!==38) {
  throw Error("support-five sieve counts changed; audit the implementation");
}
