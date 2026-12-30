// Exact alternating-gap transition necessary-condition checker.
// Input: cyclic array of 0..k-1 gap IDs (all used), and optional
// primal edges [[u,v],...] of connected occupied-gap quotient G, one per gap.
function checkAlternatingGap(word, primalEdges=null) {
  const M=word.length;
  if(M===0||M%2!==0)throw Error("requires nonempty even word");
  const k=Math.max(...word)+1;
  if(word.some(x=>!Number.isInteger(x)||x<0)||new Set(word).size!==k)throw Error("labels must be consecutive and all used");
  const p=[0,1].map(()=>Array.from({length:k},(_,i)=>i));
  function find(a,x){return a[x]===x?x:a[x]=find(a,a[x]);}
  for(let i=0;i<M;i++){let a=p[i&1];a[find(a,word[i])]=find(a,word[(i+1)%M]);}
  const cls=p.map(a=>a.map((_,g)=>find(a,g)));
  const seen=new Map;
  const es=Array.from({length:k},(_,g)=>[cls[0][g],k+cls[1][g]]);
  for(let i=0;i<k;i++){const key=es[i].join(",");if(seen.has(key))return {pass:false,why:"parallel transition edges",gaps:[seen.get(key),i],classes:cls};seen.set(key,i);}
  if(!primalEdges)return {pass:true,classes:cls};
  if(primalEdges.length!==k)throw Error("one primal edge per gap required");
  // Build transition spanning tree and test fundamental cycles in primal cut space.
  const tree=Array.from({length:2*k},()=>[]);
  const d=Array.from({length:2*k},(_,i)=>i);
  function inPrimalCut(cycle){
    const n=1+Math.max(...primalEdges.flat()),val=Array(n).fill(-1),adj=Array.from({length:n},()=>[]);
    const S=new Set(cycle);
    primalEdges.forEach(([u,v],g)=>{let b=+S.has(g);adj[u].push([v,b]);adj[v].push([u,b]);});
    for(let v=0;v<n;v++)if(val[v]<0){val[v]=0;let q=[v];for(let i=0;i<q.length;i++)for(let [w,b] of adj[q[i]]){let x=val[q[i]]^b;if(val[w]<0){val[w]=x;q.push(w);}else if(val[w]!==x)return false;}}
    return true;
  }
  function treePath(u,v){
    let prev=Array(2*k).fill(null),q=[u];prev[u]=[-1,-1];
    for(let i=0;i<q.length;i++)for(let [w,g] of tree[q[i]])if(prev[w]===null){prev[w]=[q[i],g];q.push(w);}
    let c=[];while(v!==u){if(prev[v]===null)throw Error("tree path missing");c.push(prev[v][1]);v=prev[v][0];}return c;
  }
  for(let g=0;g<k;g++){
    let[u,v]=es[g];
    if(find(d,u)!==find(d,v)){d[find(d,u)]=find(d,v);tree[u].push([v,g]);tree[v].push([u,g]);}
    else{let c=[g,...treePath(u,v)];if(!inPrimalCut(c))return {pass:false,why:"transition cycle not primal cut",cycle:c,classes:cls};}
  }
  return {pass:true,classes:cls};
}
function selfTest(){
 const a=checkAlternatingGap([0,0,0,1,1,0,2,2,1,1]);
 if(a.pass||a.why!=="parallel transition edges")throw Error("local-clause pass / global reject regression");
 const b=checkAlternatingGap([0,1,2,3],[[0,1],[0,1],[0,1],[0,1]]);
 if(!b.pass)throw Error("dual 4-cycle of four parallel primal edges must pass");
 const c=checkAlternatingGap([0,1,2,3],[[0,0],[0,0],[0,0],[0,0]]);
 if(c.pass||c.why!=="transition cycle not primal cut")throw Error("non-cut cycle regression");
 return {a,b,c};
}
console.log(JSON.stringify(selfTest()));
