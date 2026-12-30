// Append to exact STAR folding arithmetic before invoking.
function subset(gens0,ps,base,ids){let gens=[...gens0,...gens0.map(inv)],pp=[2,3,41],mg=gens.map(g=>ids.map(j=>reduce(conj(ps[j],g),pp[j]))),keyv=x=>x.join(","),move=(i,x)=>x.map((q,j)=>act(mg[i][j],q,pp[ids[j]])),b=ids.map(j=>base[j]),orb=new Map([[keyv(b),{g:I,w:""}]]),arr=[b];for(let x of arr)for(let i=0;i<4;i++){let y=move(i,x),k=keyv(y);if(!orb.has(k)){let r=orb.get(keyv(x));orb.set(k,{g:m(gens[i],r.g),w:i+r.w});arr.push(y)}}let K=[];for(let x of arr)for(let i=0;i<4;i++){let y=move(i,x),r=orb.get(keyv(x)),s=orb.get(keyv(y)),k=m(m(inv(s.g),gens[i]),r.g);if(key(k)===key(I)||key(k)===key(I.map(neg)))continue;K.push({k,w:[s.w,i,r.w]})}return{orbit:arr.length,K}}let corners=[];for(let mask=1;mask<7;mask++){let ids=[0,1,2].filter(i=>mask&(1<<i)),oth=[0,1,2].filter(i=>!(mask&(1<<i))),k0=subset([Aa,D],[P2,P3,P41],[1,2,norm([5,13],41)],ids),k1=subset([B,C],[P2b,P3b,P41b],[0,0,0],oth);corners.push({mask,idx:[k0.orbit,k1.orbit],gens:[...k0.K,...k1.K]})}
// Exact cube transfer routine: requires torsion-aware tree folding backend.
const cubePs=[[P2,P2b],[P3,P3b],[P41,P41b]],cubeDirs=[[1,0],[2,0],[norm([5,13],41),0]],cubePrimes=[2,3,41];
function edgeTransfer(gens0,mask,i){
  const bit=(mask>>i)&1,p=cubePrimes[i],P=cubePs[i][bit],base=cubeDirs[i][bit];
  const gs=[...gens0,...gens0.map(inv)],mg=gs.map(g=>reduce(conj(P,g),p));
  let orbit=new Map([[base,I]]),arr=[base];
  for(let x of arr)for(let j=0;j<gs.length;j++){let y=act(mg[j],x,p);if(!orbit.has(y)){orbit.set(y,m(gs[j],orbit.get(x)));arr.push(y)}}
  let K=[],seen=new Set();
  for(let x of arr)for(let j=0;j<gs.length;j++){
    const y=act(mg[j],x,p),k=m(m(inv(orbit.get(y)),gs[j]),orbit.get(x));
    if(key(k)===key(I)||key(k)===key(I.map(neg)))continue;
    const canon=[key(k),key(k.map(neg)),key(inv(k)),key(inv(k).map(neg))].sort()[0];if(!seen.has(canon)){seen.add(canon);K.push(k)}
  }return {index:arr.length,K};
}
function localOrbit(gens0,mask,ids=[0,1,2]){
  let gs=[...gens0,...gens0.map(inv)],ps=ids.map(i=>cubePrimes[i]),base=ids.map(i=>cubeDirs[i][(mask>>i)&1]),mg=gs.map(g=>ids.map(i=>reduce(conj(cubePs[i][(mask>>i)&1],g),cubePrimes[i]))),seen=new Set([base.join(",")]),arr=[base];
  for(let x of arr)for(let j=0;j<gs.length;j++){let y=x.map((q,k)=>act(mg[j][k],q,ps[k])),key=y.join(",");if(!seen.has(key)){seen.add(key);arr.push(y)}}
  return arr.length;
}
function graphGenerators(F){
  let seen=new Map([[0,I]]),arr=[0],edges=new Set(),gs=[];
  for(let u of arr)for(let j=0;j<F.E.length;j++){let e=F.E[j];if(!e)continue;let s=e.u===u?0:e.v===u?1:-1;if(s<0)continue;let v=s?e.u:e.v,h=s?inv(e.h):e.h;if(!seen.has(v)){seen.set(v,m(seen.get(u),h));arr.push(v);edges.add(j)}}
  for(let j=0;j<F.E.length;j++){let e=F.E[j];if(!e||edges.has(j))continue;let g=m(m(seen.get(e.u),e.h),inv(seen.get(e.v)));if(key(g)!==key(I)&&key(g)!==key(I.map(neg)))gs.push(g)}
  for(let u of arr){let S=F.S?.[u]??[];for(let s of S){if(key(s)===key(I)||key(s)===key(I.map(neg)))continue;let g=m(m(seen.get(u),s),inv(seen.get(u)));gs.push(g);break}}
  return gs;
}
