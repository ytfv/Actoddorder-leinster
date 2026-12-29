
/* Exact coefficient arithmetic and heuristic sieve for Elkies' rank-18
   quadratic base change, arXiv:2608.25406v1, equations (1) and (11).
   Run: node rank18_basechange.js
   Scores are not rank certificates. */
function search(H=400, B0=251, B1=1009, K=500) {
 const S=[307516108335972163537936n,10476571005172375234427296n,234256046667228607566274912n,2020678721371875903158954848n,8789387383568632081365832240n,21430123310022469548285709072n,28607402618712438778345257832n,17860826619093915900857289304n,4201305425690184127251888481n];
 const T=[1050290276365892761266194577222156800n,67802587761728815952013525763236564480n,2392486076703808362288120169049836903680n,38126035250980128714796491999580538771200n,372202978476351718721663756748866085220800n,2373760737463050257069464720014664373086080n,9904246958414858348647761354992989326760320n,26905633537996991160744810870319331164617600n,47243082583908684509409509915652973906060800n,52862444598312784274784438443066814490530880n,36435013603665838306995466090052055171475872n,13865015501478235534002649882546248548532768n,2193201312876924214657300134273061462776968n];
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
 function hom(P,a,b){let q=P[0],v=b;for(let i=1;i<P.length;i++){q=q*a+P[i]*v;v*=b}return q}
 function coeff(a,b){return [-432n*hom(S,a,b),432n*hom(T,a,b)]}
 // r=500*m/n, u=65*t+r; solve for t.
 function param(m,n){let a=289444n*BigInt(n)**2n-250000n*BigInt(m)**2n,b=65000n*BigInt(m)*BigInt(n)-38636n*BigInt(n)**2n;let g=gcd(a,b);if(g===0n)return null;a/=g;b/=g;if(b<0n){a=-a;b=-b}return [a,b]}
 const mod=(x,p)=>(x%p+p)%p;
 const primes=[];for(let p=5;p<=B1;p++){let q=2;while(q*q<=p&&p%q)q++;if(q*q>p)primes.push(p)}
 function table(p){
   const pb=BigInt(p), cs=S.map(x=>Number(mod(x,pb))),ct=T.map(x=>Number(mod(x,pb)));
   const val=(P,z)=>P.reduce((r,c)=>(r*z+c)%p,0);
   const L=new Int8Array(p);L.fill(-1);L[0]=0;for(let x=1;x<p;x++)L[x*x%p]=1;
   const s=new Float64Array(p+1);
   for(let t=0;t<=p;t++){
      let a=mod(-432*(t===p?cs[0]:val(cs,t)),p),b=mod(432*(t===p?ct[0]:val(ct,t)),p);
      if((4*a*a*a+27*b*b)%p===0)continue;
      let n=p+1;for(let x=0;x<p;x++)n+=L[(x*x%p*x+a*x+b)%p];
      s[t]=Math.log(n/p);
   }
   return s;
 }
 const tables=primes.map(table);
 function tResid(m,n,p,inv){const a=mod(289444*(n*n%p)-250000*(m*m%p),p),b=mod(65000*(m*n%p)-38636*(n*n%p),p);if(!b&&!a){const q=param(m,n);if(!q)return p;const den=Number(mod(q[1],BigInt(p)));return den?Number(mod(q[0],BigInt(p)))*inv[den]%p:p}return b?a*inv[b]%p:p}
 const invs=primes.map(p=>{const t=new Int32Array(p);t[1]=1;for(let i=2;i<p;i++)t[i]=(p-(Math.floor(p/i)*t[p%i])%p)%p;return t});
 const cand=[];for(let n=1;n<=H;n++)for(let m=-H;m<=H;m++){let a=Math.abs(m),b=n;while(b)[a,b]=[b,a%b];if(a===1)cand.push([m,n,0])}
 let split=primes.findIndex(p=>p>B0);if(split<0)split=primes.length;
 for(let j=0;j<split;j++){const p=primes[j],tab=tables[j],inv=invs[j];for(const c of cand)c[2]+=tab[tResid(c[0],c[1],p,inv)]}
 cand.sort((a,b)=>b[2]-a[2]);const short=cand.slice(0,K);
 for(let j=split;j<primes.length;j++){const p=primes[j],tab=tables[j],inv=invs[j];for(const c of short)c[2]+=tab[tResid(c[0],c[1],p,inv)]}
 short.sort((a,b)=>b[2]-a[2]);const seen=new Set(),output=[];
 function verifyCover(a,b,m,n){const lhs=65n*a*BigInt(n)+500n*BigInt(m)*b;const rhs=(4225n*a*a+38636n*a*b+289444n*b*b)*BigInt(n)**2n;return lhs*lhs===rhs}
 for(const c of short){const q=param(c[0],c[1]);if(!q||!q[1])continue;const [a,b]=q, key=a+'/'+b;if(seen.has(key))continue;seen.add(key);if(!verifyCover(a,b,c[0],c[1]))throw Error("cover verification failed");const [A,B]=coeff(a,b);if(4n*A**3n+27n*B**2n===0n)continue;output.push({parameter_r_m_over_n:c[0]+'/'+c[1],t:key,score:c[2],A:A.toString(),B:B.toString()});if(output.length===50)break}
 // Published control fibers: evaluate the identical good-prime score.
 const controls=[[-2,377],[-308,251],[2456,135],[-9529,5471]].map(([a,b])=>({t:a+'/'+b,score:primes.reduce((s,p,j)=>s+tables[j][mod(b,p)?mod(a,p)*invs[j][mod(b,p)]%p:p],0)}));
 return {status:'heuristic only; cover condition verified exactly; no fiber rank claim',family:'Elkies X948 rank-18 base change',H,B0,B1,screened:cand.length,shortlisted:short.length,controls,candidates:output}
}

console.log(JSON.stringify(search(),null,2));
