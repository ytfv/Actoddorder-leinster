// Run node agent_X2820_search.js beside agent_X2820_four.json.
// ICARM #8835 #8808 #8763 #8807 report previous height <=10000 sweeps.
// No GRH checks repeated. #9111 gives X1932 specialization but no family formula.
// score = sum log(#E(Fp)/p) skipping singular reductions of displayed models.
// s uses raw homogeneous models to 1999, score uses reduced models to 6007.
// logProxy = log10 of small prime radical times remaining cofactor of C^3-D^2
// after scaling C,D at primes <=16001. Neither conductor nor rank bound.
// A,B give y^2=x^3+A*x+B. No sections or rank certifications recovered.
// Reproduction summary (sample counts include possible duplicate draws):
/*
[
  {
    "id": "8835",
    "scale": "36",
    "count": 134932,
    "rows": [
      {
        "a": 15186,
        "b": 29057,
        "s": 14.886032060138653,
        "logProxy": 178.17561773521075,
        "A": "-11767659488085284030803576366341010726474330818934012723275083405547",
        "B": "14226266401794234519753000318122040295914712484997425137446816473332242727367192867710496101103328486"
      },
      {
        "a": -25948,
        "b": 13337,
        "s": 14.781559317580282,
        "logProxy": 175.6262576934397,
        "A": "-212347162884597432151305486303672271028713227167229701218623864507",
        "B": "43347530150844902931191631950585194725694459030929512845552921273009548794168182015554907514739990"
      }
    ],
    "low": [
      {
        "a": -10913,
        "b": 668,
        "h": 161.63992311613615,
        "logProxy": 132.25746064351046,
        "A": "-126457481755584588085589879591911097105250088680671079975",
        "B": "546185930632142532617928772018588385146973055490615910009405341271765720098320203850",
        "score": 13.829505946409686
      },
      {
        "a": 10411,
        "b": 1082,
        "h": 162.6323749972839,
        "logProxy": 130.0395146798181,
        "A": "-61461816927825821054971211129681419595233512263744272347",
        "B": "216572444826700224411810115848709571668217314748402657237540707267125064350965271414",
        "score": 13.092129284821551
      }
    ]
  },
  {
    "id": "8808",
    "scale": "3",
    "count": 135182,
    "rows": [
      {
        "a": 19456,
        "b": 24923,
        "s": 14.316339411352347,
        "logProxy": 181.7835050036433,
        "A": "-6669247139242753352005569400498783132353379267744593135396916548",
        "B": "235729187100627551371070872910548313584142263959587230520726374287693316395440346379709917771428"
      },
      {
        "a": 15756,
        "b": 29359,
        "s": 14.285665309293915,
        "logProxy": 174.57525807886913,
        "A": "-606291830902992972633024659672802240993825910746585286285066452",
        "B": "8599978273737455559397830191018559326351349519280558607677652586067106811532112604375555111204"
      }
    ],
    "low": [
      {
        "a": -10121,
        "b": 1430,
        "h": 159.66136882880122,
        "logProxy": 122.7680849347745,
        "A": "-13251848467487260224873306509864835496703250653181240747",
        "B": "18204289858912989146597434117333850757223773451264539481828280468270306773446712614",
        "score": 14.859661164517625
      },
      {
        "a": 10367,
        "b": 810,
        "h": 163.23794631382125,
        "logProxy": 126.31119568604547,
        "A": "-57795561028282785436133954069286618932145797034160807707",
        "B": "281133613478508349477968886812345499372052446881743947050221800656362728188831325494",
        "score": 13.634248288345782
      }
    ]
  },
  {
    "id": "8763",
    "scale": "12",
    "count": 134883,
    "rows": [
      {
        "a": -19513,
        "b": 20977,
        "s": 15.302527722211542,
        "logProxy": 186.36263541102784,
        "A": "-2914986080600431455260120530854034139809321170308390439611860271487",
        "B": "1573700640877703545888110658197675077178449440746435724450564035755921318517759708406017026601594210"
      },
      {
        "a": 16699,
        "b": 18269,
        "s": 14.892610842104077,
        "logProxy": 215.16534927512188,
        "A": "-127606709706799364852005041555998921836460277694298074586701111467914357339487",
        "B": "14319146398785291774508476479348234521944263773941391014676541913423967613379488785792494600351440477470656530001090"
      }
    ],
    "low": [
      {
        "a": -9693,
        "b": 11302,
        "h": 141.61050447089798,
        "logProxy": 116.0980664806583,
        "A": "-64979260808669658279708812379549594655493090757507",
        "B": "201579664155680507240267664808099276908880611936199435306576002261923484030",
        "score": 13.854847123660583
      },
      {
        "a": -9154,
        "b": 10645,
        "h": 143.3674417473436,
        "logProxy": 116.7878890961628,
        "A": "-45681888331274800864221114237600418605733568173467",
        "B": "115946037535934023921948290828961270320707607256590873679271046686027321526",
        "score": 13.64287347700356
      }
    ]
  },
  {
    "id": "8807",
    "scale": "9",
    "count": 135001,
    "rows": [
      {
        "a": -1687,
        "b": 15037,
        "s": 15.043582616660887,
        "logProxy": 178.95136354619808,
        "A": "-34713414712313826422623776242052357133048883984459437328605536147",
        "B": "3138274121020122923823917627030441327907239746606537289593480411577768819136712789271683766159730"
      },
      {
        "a": -12411,
        "b": 24356,
        "s": 14.898916029937356,
        "logProxy": 167.41801945204102,
        "A": "-681091878315490283289680221396057579763947257229026137523506832",
        "B": "6737332299492124788799342394467018681914006038089156834880016650879337808696078249865968314000"
      }
    ],
    "low": [
      {
        "a": 4680,
        "b": 10217,
        "h": 157.11491963333248,
        "logProxy": 121.44674964305771,
        "A": "-1004057829297783906461186449017394673741945691923305707",
        "B": "433534621285036133683078963641733584975701215352636370937897660918584826575499494",
        "score": 13.657626029042246
      },
      {
        "a": 4932,
        "b": 10553,
        "h": 156.38006313295557,
        "logProxy": 124.3002266915945,
        "A": "-532242253668049419922934625220050779976122107625908587",
        "B": "171268749221729577124291740428849965484562602584233630272062256760606390921282150",
        "score": 13.219811265400363
      }
    ]
  }
]
*/
const gcd=(a,b)=>b?gcd(b,a%b):a<0?-a:a
function exact(f,a,b){
 let [C,D]=[f.c4,f.c6].map(v=>v.reduce((s,x,i)=>s*BigInt(a)+BigInt(x)*BigInt(b)**BigInt(i),0n))
 return [C,D]
}
function verify(f){
 let [C,D]=exact(f,...f.control),[c,d]=f.cc.map(BigInt)
 let [h,j,k,l,m]=f.control_a_invariants.map(BigInt),u=h*h+4n*j,v=h*k+2n*l,w=k*k+4n*m
 if(c!=u*u-24n*v||d!=-(u**3n)+36n*u*v-216n*w||C**3n*d*d!=c**3n*D*D)throw Error(f.id)
 let q=D*c/(C*d),r=BigInt(Math.round(Math.sqrt(Number(q))))
 if(C!=c*r**4n||D!=d*r**6n)throw Error('scale '+f.id+' '+q)
 return String(r)
}

const primes=[]
for(let p=5;p<=16001;p+=2)if(p%3&&primes.every(q=>p%q))primes.push(p)
function table(f,p){
 let inv=[0,1],chi=new Int8Array(p).fill(-1),t=[]
 chi[0]=0
 for(let x=1;x<p;x++){chi[x*x%p]=1;if(x>1)inv[x]=p-Math.floor(p/x)*inv[p%x]%p}
 let polys=[f.c4,f.c6].map(v=>v.map(x=>Number(BigInt(x)%BigInt(p))))
 for(let r=0;r<=p;r++){
 let [A,B]=polys.map((v,i)=>((i?54:27)*(p-(r==p?v[0]:v.reduce((s,x)=>(s*r+x)%p,0))))%p)
 let n=p+1
 if((4*A*A*A+27*B*B)%p)for(let x=0;x<p;x++)n+=chi[((x*x+A)*x+B)%p]
 else n=p
 t.push(Math.log(n/p))
 }
 return {p,inv,t}
}
let seed=123456
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function run(f){
 let rows=[]
 for(let i=0;i<250000;i++){
 let a=Math.floor(rand()*60001)-30000,b=1+Math.floor(rand()*30000)
 if(Math.max(Math.abs(a),b)>10000&&gcd(a,b)==1)rows.push({a,b,s:0})
 }
 let count=rows.length
 for(let p of primes){
 if(p>1999)break
 let {inv,t}=table(f,p)
 for(let r of rows)r.s+=t[r.b%p?((r.a%p+p)*inv[r.b%p])%p:p]
 if(p==199||p==599||p==1999)rows=rows.sort((a,b)=>b.s-a.s).slice(0,p==199?6000:p==599?500:40)
 }
 return {id:f.id,scale:verify(f),count,rows}
}

function proxy(f,r){
 let [C,D]=exact(f,r.a,r.b)
 let z=C**3n-D*D
 if(!z)throw Error("singular")
 if(z<0)z=-z
 let rad=1n
 for(let p of [2,3,...primes]){
 let l=BigInt(p)
 while(C%l**4n==0n&&D%l**6n==0n){C/=l**4n;D/=l**6n;z/=l**12n}
 if(z%l==0n){rad*=l;while(z%l==0n)z/=l}
 }
 return {...r,logProxy:Math.log10(Number(rad*z)),A:String(-27n*C),B:String(-54n*D)}
}
function report(f){
 let out=run(f)
 out.rows=out.rows.map(r=>proxy(f,r))
 return out
}

function low(f){
 let rows=[]
 for(let i=0;i<50000;i++){
 let a=Math.floor(rand()*30001)-15000,b=1+Math.floor(rand()*15000)
 if(Math.max(Math.abs(a),b)<=10000||gcd(a,b)!=1)continue
 let [C,D]=exact(f,a,b)
 for(let p of [2n,3n,5n,7n,11n,13n,47n])while(C%p**4n==0n&&D%p**6n==0n){C/=p**4n;D/=p**6n}
 rows.push({a,b,h:Math.log10(Math.abs(Number(C**3n-D*D)))})
 }
 return rows.sort((a,b)=>a.h-b.h).slice(0,120).map(r=>proxy(f,r)).sort((a,b)=>a.logProxy-b.logProxy).slice(0,10)
}

function score(rows){
 for(let r of rows)r.score=0
 for(let p of primes){
 if(p>6007)break
 let chi=new Int8Array(p).fill(-1);chi[0]=0
 for(let x=1;x<p;x++)chi[x*x%p]=1
 for(let r of rows){
 let A=Number(BigInt(r.A)%BigInt(p))+p,B=Number(BigInt(r.B)%BigInt(p))+p
 if((4*A*A*A+27*B*B)%p==0)continue
 let n=p+1
 for(let x=0;x<p;x++)n+=chi[((x*x+A)*x+B)%p]
 r.score+=Math.log(n/p)
 }
 }
 return rows.sort((a,b)=>b.score-a.score)
}

const fs=require('./agent_X2820_four.json').families
const results=fs.map(report)
seed=123456
fs.forEach((f,i)=>results[i].low=score(low(f)))
console.log(JSON.stringify(results,null,2))
