// Run with Node. X1152 #3897 from x1152_sieve.py. Scores only heuristic.
// t=u+r*s, u divisible by 31*37*41. Select best finite residues independently.
// Omit selection primes from all ranking. Singular reductions contribute zero.
function model(t,s){
let L=266209n*t*t+82936n*t*s-341948n*s*s
let P=207259n*t*t+5429n*t*s-17528n*s*s
let Q=23n*(1200n*t*t+4964n*t*s+1995n*s*s)
let D=-6676507890n*t**4n+18743234661n*t**3n*s+86315454132n*t*t*s*s+26986412517n*t*s**3n+998361000n*s**4n
let E=-345n*(1323600n*t**4n+1949872n*t**3n*s-87498021n*t*t*s*s-249387955n*t*s**3n+11203920n*s**4n)
let B=P*E+Q*D+P*Q*(L-P-Q)
return [L,D+E,B,D*E,0n]
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
let primes=[],tables={},M=1,r=0
for(let p=5;p<=10007;p+=2){
 if(Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).some(i=>p%i===0))continue
 let leg=new Int8Array(p).fill(-1),inv=new Int32Array(p),cache=[]
 for(let i=1;i<p;i++){leg[i*i%p]=1;inv[i]=i===1?1:p-Math.floor(p/i)*inv[p%i]%p}
 leg[0]=0
 function count(k){
 if(cache[k]!==undefined)return cache[k]
 let [a,b,c,d]=model(BigInt(k===p?1:k),BigInt(k===p?0:1)).map(x=>Number(x%BigInt(p))+p)
 let A=(a*a+4*b)%p,B=(2*a*c+4*d)%p,C=c*c%p
 if(((A*B%p)**2-16*B**3-4*(A**3%p)*C-432*C*C+72*A*B*C)%p===0)return cache[k]=0
 let N=p+1
 for(let x=0;x<p;x++)N+=leg[(((4*x+A)*x+B)*x+C)%p]
 return cache[k]=N
 }
 if([31,37,41].includes(p)){
 let best=0
 for(let i=1;i<p;i++)if(count(i)>count(best))best=i
 while(r%p!==best)r+=M
 M*=p
 }else{primes.push(p);tables[p]=(t,s)=>count(s%p?((t%p+p)*inv[s%p])%p:p)}
}
let rows=[]
for(let s=30001;s<=40000;s++)
 for(let t=r*s%M-M;t<=40000;t+=M)if(t>=-40000&&gcd(t,s)===1)rows.push({t,s,score:0,g:0})
let sizes=[rows.length],lo=0
for(let [hi,n] of [[401,200],[2003,20],[10007,5]]){
 for(let q of rows)for(let p of primes)if(p>lo&&p<=hi){
 let N=tables[p](q.t,q.s)
 if(N){q.score+=Math.log(N/p);q.g=gcd(q.g,N)}
 }
 rows.sort((a,b)=>b.score-a.score)
 rows=rows.slice(0,n);lo=hi
}
for(let q of rows){
 q.a=model(BigInt(q.t),BigInt(q.s)).map(String)
 if(q.g!==1)throw Error('torsion unchecked')
}
console.log(JSON.stringify({M,r,sizes,rows},null,2))

/*
Recorded run. No descent, no rank-33 inference and no GRH exclusions used.
Denominator > 30000 avoids the initial height and conductor boxes.
Raw random sample overlap unknown. No shared checkpoint touched.
Score is sum log(#E(Fp)/p) over included good primes, selection biased.
Each a lists [a1,a2,a3,a4,a6]. Since a6=0, (0,0) is affine.
Independent direct enumeration of affine pairs plus infinity gives these
[p, #E(Fp)] for good primes in row order:
[[[5,10],[7,13]],[[7,13],[11,18]],[[5,10],[11,18],[17,26],[19,27]],[[5,10],[11,18],[13,20],[17,24],[19,28],[29,40],[31,43]],[[5,10],[7,13]]]
Each list has gcd 1. For good reduction at odd p over Qp the formal
group kernel is torsion free, so rational torsion injects into each group.
Hence (0,0) has infinite order on each nonsingular curve.
{
  "M": 47027,
  "r": 4440,
  "sizes": [
    9515
  ],
  "rows": [
    {
      "t": 34003,
      "s": 39737,
      "score": 18.704265166755444,
      "g": 1,
      "a": [
        "-120092720077835",
        "465387112296838681909066246734",
        "77501756277496725545210919294856012384521888",
        "54118062603600379066627295163090201078714722591287151768640",
        "0"
      ]
    },
    {
      "t": 14578,
      "s": 37985,
      "score": 18.277834677418106,
      "g": 1,
      "a": [
        "-390883518905864",
        "121863899468318877214702340580",
        "6943653185791602112346492929021721958931500",
        "3633126044626514066924522757714640988252446967963708218500",
        "0"
      ]
    },
    {
      "t": -20572,
      "s": 30457,
      "score": 17.814718498735516,
      "g": 1,
      "a": [
        "-256503765014540",
        "-28492056649928528988026532696",
        "-2677809300027979622354557619999145378068592",
        "-533628730775918575393652023850480511391171784861324214960",
        "0"
      ]
    },
    {
      "t": -28934,
      "s": 35179,
      "score": 17.75507090735595,
      "g": 1,
      "a": [
        "-284735983051560",
        "-46461047845337989699112732076",
        "-11330737067984751911561652822622382768202068",
        "-3005605412017970261910086989761985798652064804964827654060",
        "0"
      ]
    },
    {
      "t": 31524,
      "s": 39281,
      "score": 17.61209175371498,
      "g": 1,
      "a": [
        "-160377011805260",
        "402963743917067026433937839784",
        "59699893961656125202863612139476048149246352",
        "40593299341152815531801698567022344152328406239365435170640",
        "0"
      ]
    }
  ]
}
*/
