// Elkies arXiv:2608.25406 eqs 1,2 and Gram matrix
 const S=[307516108335972163537936n,10476571005172375234427296n,234256046667228607566274912n,2020678721371875903158954848n,8789387383568632081365832240n,21430123310022469548285709072n,28607402618712438778345257832n,17860826619093915900857289304n,4201305425690184127251888481n];
 const T=[1050290276365892761266194577222156800n,67802587761728815952013525763236564480n,2392486076703808362288120169049836903680n,38126035250980128714796491999580538771200n,372202978476351718721663756748866085220800n,2373760737463050257069464720014664373086080n,9904246958414858348647761354992989326760320n,26905633537996991160744810870319331164617600n,47243082583908684509409509915652973906060800n,52862444598312784274784438443066814490530880n,36435013603665838306995466090052055171475872n,13865015501478235534002649882546248548532768n,2193201312876924214657300134273061462776968n];
const G=[[4,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,1],[-2,4,2,1,0,1,0,1,1,1,1,2,1,1,1,1,1],[-2,2,4,2,1,0,1,2,1,1,1,0,1,1,2,1,0],[-2,1,2,4,1,0,1,1,2,1,1,1,0,1,0,1,0],[-2,0,1,1,4,2,0,1,1,0,1,1,1,2,1,0,-1],[-2,1,0,0,2,4,1,0,0,1,2,1,1,1,1,0,-1],[-2,0,1,1,0,1,4,0,0,1,1,0,1,1,2,2,-2],[-2,1,2,1,1,0,0,4,1,2,1,0,1,1,1,1,0],[-2,1,1,2,1,0,0,1,4,2,2,1,2,2,1,1,-1],[-2,1,1,1,0,1,1,2,2,4,2,0,2,1,2,1,-1],[-2,1,1,1,1,2,1,1,2,2,4,0,1,2,2,1,-2],[-2,2,0,1,1,1,0,0,1,0,0,4,0,1,0,1,1],[-2,1,1,0,1,1,1,1,2,2,1,0,4,2,2,1,-2],[-2,1,1,1,2,1,1,1,2,1,2,1,2,4,2,1,-2],[-2,1,2,0,1,1,2,1,1,2,2,0,2,2,4,1,-2],[-2,1,1,1,0,0,2,1,1,1,1,1,1,1,1,4,0],[1,1,0,0,-1,-1,-2,0,-1,-1,-2,1,-2,-2,-2,0,4]]
const X=[[419884536396n,-6900780974412n,84146613883956n,448019664127620n,304456582100883n],[960407733324n,32982109084392n,228946163155128n,451794461129916n,136981770876723n],[191092188813708n,1333867432517100n,1886874275645632n,-1605097821400112n,-329325794912045n],[881331598668n,20106018946320n,191145949680312n,489728900722308n,205182206512275n],[7087168886668n,60084894852268n,119727776998960n,70169296825056n,124968924115923n],[-2654105330292n,-75993994150932n,-436645278959760n,-794565531069024n,-379495133581677n],[-2842297467828n,-76265967628812n,-435348555495516n,-839785632779964n,-362275017421677n],[-2947994548863n,-25598671575906n,63026792718435n,464786649518334n,320073994727283n],[-2414976971316n,54450640822344n,2834155382615496n,-12715093268802228n,9732633560757363n],[13412195434209n,-250429886278338n,-242466751598877n,666777676835166n,521473683384723n],[353434406988n,62514191744628n,271192708423620n,-55497536934924n,-125053466701677n],[-1586365228500n,-83483171473260n,-486949775116428n,-653155402766412n,345607319019603n],[5724934740993n,-29562185743194n,-764745203764737n,-1492345666793982n,2685202943830203n],[2426651051916n,18957579322812n,164233784236041n,694007861500356n,964931580370398n],[3734241561804n,27061905787332n,153585168336648n,413697107315976n,260813404752123n],[-798764561556n,-57890934328188n,-354534107851872n,-678508004328024n,-287286844790877n],[2607059076492n,25332675721548n,206429765168484n,494998206601236n,408936541867923n]]
function sqrt(n){if(n<0n)throw Error("negative");if(!n)return 0n;let a=n,b;while((b=(a+n/a)/2n)<a)a=b;if(a*a!==n)throw Error('nonsquare');return a}
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]+=x*y));return c}
const A=S.map(x=>-432n*x),B=T.map(x=>432n*x)
X.forEach(r=>r.forEach((x,i)=>r[i]=4n*x));const Y=X.map((x,i)=>{let f=mul(mul(x,x),x),g=mul(A,x);f=f.map((v,j)=>v+g[j]+B[j]);let y=[sqrt(f[0])*('-+-+++++-+-+++-++'[i]=='-'?-1n:1n)];for(let j=1;j<=6;j++)y.push((f[j]-(mul(y,y)[j]||0n))/(2n*y[0]));if(String(mul(y,y))!=String(f))throw Error('section '+i);return y})
function vectors(){
 let R=G.map(r=>r.slice()),v=Array(17).fill(0),out=new Map()
 for(let i=0;i<17;i++){for(let j=i+1;j<17;j++)for(let k=j;k<17;k++)R[j][k]-=R[i][j]*R[i][k]/R[i][i];let a=Math.sqrt(R[i][i]);for(let j=i;j<17;j++)R[i][j]/=a}
 function visit(i,n,mask){if(i<0){if(Math.abs(n)<1e-6&&!out.has(mask))out.set(mask,v.slice());return}
 let s=0;for(let j=i+1;j<17;j++)s+=v[j]*R[i][j]
 let d=Math.sqrt(n+1e-7),a=R[i][i]
 for(let k=Math.ceil((-s-d)/a);k<=(d-s)/a;k++){v[i]=k;visit(i-1,n-(s+a*k)**2,mask*2+(k&1))}}
 visit(16,6,0);visit(16,10,0);return [...out.values()].filter(v=>v.reduce((s,x,i)=>s+x*G[i].reduce((z,a,j)=>z+a*v[j],0),0)==10)}

const covers=[[4225,38636,289444],[54756,-3269604,22473889]]
function scan(V,p=10007){
 const mod=x=>(x%p+p)%p,I=[0,1];for(let i=2;i<p;i++)I[i]=mod(-Math.floor(p/i)*I[p%i])
 const data=Array.from({length:19},(_,t)=>{
 let ev=r=>r.reduce((s,x)=>mod(s*t+Number(x%BigInt(p))),0),a=ev(A)
 function add(P,Q){if(!P)return Q;if(!Q)return P;let [x,y]=P,[u,v]=Q;if(x==u&&y!=v||x==u&&!y)return null
 let m=mod(x==u?(3*x*x+a)*I[mod(2*y)]:(v-y)*I[mod(u-x)]),z=mod(m*m-x-u);return [z,mod(m*(x-z)-y)]}
 let table=X.map((r,i)=>{let x=ev(r),y=ev(Y[i]),h={0:null};for(let j=1;j<=12;j++){h[j]=add(h[j-1],[x,y]);h[-j]=h[j]?[h[j][0],mod(-h[j][1])]:null}return h})
 let powers=[1];while(powers.length<10)powers.push(mod(powers.at(-1)*t))
 return {add,table,powers,a}})
 let hits=[]
 outer:for(let v of V){
 let points=[],rows=data.map(({add,table,powers},i)=>{let P=null;for(let j=0;j<17;j++)if(v[j])P=add(P,table[j][v[j]])
 points.push(P);let [x,y]=P||[0,1];return [...powers.map(z=>P?z:0),...powers.slice(0,6).map(z=>mod(x*z)),...powers.slice(0,4).map(z=>mod(-y*z))]})
 for(let i=0;i<19;i++){let j=i;while(j<19&&!rows[j][i])j++;if(j==19)continue outer
 let r=rows[j];rows[j]=rows[i];rows[i]=r;let d=I[r[i]]
 for(let k=i;k<20;k++)r[k]=mod(r[k]*d)
 for(j=i+1;j<19;j++){let b=rows[j],c=b[i];if(c)for(let k=i;k<20;k++)b[k]=mod(b[k]-c*r[k])}}
 let w=Array(20).fill(1);for(let i=18;i>=0;i--){let z=0;for(let j=i+1;j<20;j++)z-=w[j]*rows[i][j];w[i]=mod(z)}
 let ratios=[],ok=[true,true]
 for(let i=0;i<6;i++){if(!points[i])continue;let {a,powers}=data[i],ev=(l,h)=>mod(w.slice(l,h).reduce((s,x,j)=>s+x*powers[j],0)),d=ev(16,20),m=mod(ev(10,16)*I[d]),b=mod(ev(0,10)*I[d]),x=points[i][0],s=mod(m*m-x),disc=mod(s*s-4*(a-2*m*b-x*s))
 for(let j=0;j<2;j++){let [f,g,h]=covers[j],q=mod(f*i*i+g*i+h),r=mod(mod(disc*I[q])*I[mod(d*d)]);if(ratios[j]==null)ratios[j]=r;else if(ratios[j]!=r)ok[j]=false}
 if(!ok.some(Boolean))continue outer}
 hits.push([ok,v])}
 return hits}

/* node agent_alternative_trace.js
Cholesky enumeration keeps one norm-10 vector per parity class
after removing norm-6 classes. For each trace T fit b+m*x=d*y
of degrees (9,5,3) through T by 19 evaluations. Test the residual
quadratic discriminant divided by d^2 against the two covers.
This modular discovery sieve may miss vectors at exceptional primes
or pivots. Use sections.py for verification over Q. */
console.log(JSON.stringify(scan(vectors())))
