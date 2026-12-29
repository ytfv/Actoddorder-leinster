// node agent_sieve_benchmark.js
const rows=require('./agent_sieve_features.json')
const train=rows.filter(x=>x[0]<8000),test=rows.filter(x=>x[0]>=8000),archives=rows.filter(x=>x[1]==null)
const sum=a=>a.reduce((x,y)=>x+y,0), mean=a=>sum(a)/a.length
const positive=x=>+(x[1]>=30)
function fit(features){
  const F=features.map(f=>{
    let m=mean(train.map(f)),sd=Math.sqrt(mean(train.map(x=>(f(x)-m)**2)))
    return x=>(f(x)-m)/sd
  })
  F.unshift(()=>1)
  let w=F.map(()=>0)
  const score=x=>sum(F.map((f,i)=>w[i]*f(x)))
  for(let j=0;j<600;j++){
    let err=train.map(x=>positive(x)-1/(1+Math.exp(-score(x))))
    w=w.map((v,i)=>v+0.5*(mean(train.map((x,k)=>err[k]*F[i](x)))-(i?0.002*v:0)))
  }
  return score
}
const scores={N:x=>x[2],H:x=>x[3]}
for(let [i,b] of [[4,256],[7,1024],[10,4096],[13,8192]]){
  let s=x=>x[i],w=x=>x[i+1]
  scores['S'+b]=s
  scores['W'+b]=w
  scores['SN'+b]=fit([s,scores.N])
  scores['SH'+b]=fit([s,scores.H])
}
scores.omit256=x=>x[13]-x[4]
scores.omit1024=x=>x[13]-x[7]
scores.omit4096=x=>x[13]-x[10]
scores.bands=fit([scores.S256,x=>x[7]-x[4],x=>x[10]-x[7],scores.omit4096])
scores.full=fit([scores.N,scores.H,scores.S256,x=>x[7]-x[4],x=>x[10]-x[7],scores.omit4096,scores.W8192,x=>x[15]])
function metrics(group,f){
  const a=group.slice().sort((x,y)=>f(y)-f(x)||x[0]-y[0])
  const P=a.filter(positive),N=a.filter(x=>!positive(x))
  const auc=mean(P.map(x=>mean(N.map(y=>f(x)>f(y)?1:f(x)==f(y)?.5:0))))
  return [auc.toFixed(3),...[.05,.1,.25].map(q=>sum(a.slice(0,Math.ceil(q*a.length)).map(positive)))]
}
for(let g of [test,test.filter(x=>x[1]>=28)]){
  console.log('n',g.length,'positive',sum(g.map(positive)))
  for(let [name,f] of Object.entries(scores))console.log(name,...metrics(g,f))
}
for(let f of ['S8192','W8192','omit1024','bands']){
 let controls=test.filter(positive).map(scores[f]).sort((a,b)=>a-b)
 console.log(f,'archive above held-out positive median',archives.filter(x=>scores[f](x)>controls[Math.floor(controls.length/2)]).length)
}

// Secondary diagnostic, raw features only, no learned weights.
for(let cohort of [train,test]){
 const pairs=cohort.filter(positive).flatMap(x=>cohort.filter(y=>y[1]>=28&&!positive(y)&&Math.abs(x[2]-y[2])<10).map(y=>[x,y]))
 console.log('matched pairs, distinct positives, distinct negatives',pairs.length,...[0,1].map(i=>new Set(pairs.map(p=>p[i][0])).size))
 for(let k of ['N','H','S256','S1024','S4096','S8192','W8192','omit1024','omit4096']){
 const f=scores[k]
 console.log(k,mean(pairs.map(([x,y])=>f(x)>f(y)?1:f(x)==f(y)?.5:0)).toFixed(3))
 }
}
