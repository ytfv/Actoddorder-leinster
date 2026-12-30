const {model,faces}=require("./interlacement_exact_model.js");
const {fourStrandCNF,emitDIMACS}=require("./four_strand_compact_sat.js");

/* Exact C6 route strengthening of four-strand CNF. Sign convention matches four_strand_compact_sat.js.
   Every edge of B traces a face walk through the fixed A planarization with distinct A colors.
   Units fix signed A crossing order; route selectors impose crossing segments, directions and order. */
function c6Patterns() {
 const p=6, M=model(p,3), pairs=M.cross.filter(([e,f])=>f<p), n=pairs.length, adj=Array.from({length:p},()=>[]);
 pairs.forEach(([e,f],k)=>{adj[e].push(k);adj[f].push(k)});
 function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(z=>[x,...z]))}
 let O=adj.map(perms),out=[];
 function rec(i,w){if(i<p){for(let z of O[i])rec(i+1,[...w,...z]);return}
   let pos=Array.from({length:n},()=>[]);w.forEach((k,j)=>pos[k].push(j));
   if(pos.some(([u,v])=>!( (v-u)&1)))return;
   let A=pos.map(([u,v])=>pos.map(([s,t])=>Number((u<s&&s<v)!==(u<t&&t<v))));
   if(A.some((r,i)=>r.reduce((s,b)=>s^b,0)||A.some((q,j)=>i!==j&&r.reduce((s,b,k)=>s^(b&q[k]),0)&&!r[j])))return;
   for(let s=0;s<1<<n;s++){
     let D=Array.from({length:n},(_,i)=>s>>i&1), word=[n,...w,n];
     if(faces(word,n,D)!==n+3)continue;
     out.push({pairs,w,sign:D});
   }
 }
 rec(0,[]);if(out.length!==16)throw Error("C6 patterns="+out.length);
 return out;
}
function c6Dual(P){
 let {pairs,w,sign}=P,p=6,n=pairs.length,N=4*n+2*p,rot=new Int32Array(N),edge=new Int32Array(N),colour=new Int32Array(N),segment=new Int32Array(N);
 const dir=(k,i,s)=>4*k+2*(i!==pairs[k][0]?1:0)+(s?0:1);
 for(let k=0;k<n;k++){let seq=sign[k]?[4*k,4*k+2,4*k+1,4*k+3]:[4*k,4*k+3,4*k+1,4*k+2];for(let t=0;t<4;t++)rot[seq[t]]=seq[(t+1)%4]}
 for(let i=0;i<p;i++){let d0=4*n+2*i,d1=d0+1;rot[d0]=d1;rot[d1]=d0}
 let arc=[];
 for(let i=0;i<p;i++){let a=4*n+2*i,j=0;for(let k of w.slice(i*3,(i+1)*3)){let b=dir(k,i,0);edge[a]=b;edge[b]=a;colour[a]=colour[b]=i;segment[a]=segment[b]=j;arc.push([a,b,i,j++]);a=dir(k,i,1)}let b=4*n+2*((i+1)%p)+1;edge[a]=b;edge[b]=a;colour[a]=colour[b]=i;segment[a]=segment[b]=j;arc.push([a,b,i,j]);}
 let face=new Int32Array(N).fill(-1),pos=new Int32Array(N),F=0;
 for(let i=0;i<N;i++)if(face[i]<0){let x=i,k=0;while(face[x]<0){face[x]=F;pos[x]=k++;x=rot[edge[x]]}F++}
 if(F!==n+2)throw Error("nonplanar A");
 let adj=Array.from({length:F},()=>[]);
 for(let[a,b,e,k]of arc){if(face[a]===face[b])throw Error("A has bridge");adj[face[a]].push({to:face[b],e,k,s:1,fromD:a,toD:b});adj[face[b]].push({to:face[a],e,k,s:0,fromD:b,toD:a})}
 let root=face[4*n],colors=Array(F).fill(-1),Q=[root];colors[root]=0;for(let i=0;i<Q.length;i++)for(let {to} of adj[Q[i]]){if(colors[to]<0){colors[to]=1-colors[Q[i]];Q.push(to)}else if(colors[to]===colors[Q[i]])throw Error('not bipartite')}
 function simple(path,onlyStart,onlyEnd){let C=[];for(let i=1;i<path.length;i++)C.push([path[i-1].to,pos[path[i-1].toD],pos[path[i].fromD]]);if(onlyStart>=0)C.push([root,pos[4*n]-.5,pos[path[0].fromD]]);if(onlyEnd>=0)C.push([root,pos[path.at(-1).toD],pos[4*n]-.5]);let between=(x,a,b)=>(a<x&&x<b)||(b<x&&x<a);for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++)if(C[i][0]===C[j][0]&&(between(C[i][1],C[j][1],C[j][2])!==between(C[i][2],C[j][1],C[j][2])))return false;return true} 
 function routes(mask,onlyStart=-1,onlyEnd=-1){
  let out=[];
  function walk(start,v,used,path){
    if(used===mask){
     if((onlyEnd<0||v===onlyEnd)&&path.some(x=>x.k===1||x.k===2)&&simple(path,onlyStart,onlyEnd))out.push({start,end:v,path});
     return;
    }
    for(let x of adj[v])if((mask>>x.e&1)&&!(used>>x.e&1))walk(start,x.to,used|(1<<x.e),[...path,x])
  }
  for(let i=0;i<F;i++)if(colors[i]===0&&(onlyStart<0||i===onlyStart))walk(i,i,0,[]);
  return out
 }
 return {F,root,adj,routes,face,pos,colors};
}
function strengthenC6(M,C,P,minimal=true,exactAdjacent=true){
 let {m,c,p,q,V}=M;if(p!==6)throw Error("p=6 needed");let {pairs,w,sign}=P,D=c6Dual(P),{F,root}=D;
 let crossID=new Map(M.cross.map(([e,f],i)=>[e*m+f,i])),cid=(e,f)=>crossID.get(Math.min(e,f)*m+Math.max(e,f)),clauses=C.clauses,nv=C.nv;
 const add=(...c)=>clauses.push(c);
 function before(e,f,g){let a=cid(e,f),b=cid(e,g);if(a===undefined||b===undefined||a===b)throw Error("bad cmp");let k=M.orders[e].get(Math.min(a,b)*c+Math.max(a,b));if(!k)throw Error("order var");return a<b?k:-k}
 function crossingSign(e,f){return e<f?M.D[cid(e,f)]:-M.D[cid(e,f)]}
 const lit=(x,val)=>val?x:-x, fresh=()=>++nv;
 for(let e=0;e<p;e++){
   let a=w.slice(e*3,(e+1)*3).map(k=>pairs[k].find(f=>f!==e));for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)add(before(e,a[i],a[j]))
 }
 for(let i=0;i<pairs.length;i++)add(lit(crossingSign(...pairs[i]),sign[i]));
 // One-hot face for each vertex of B including root, with the fixed common-root sector.
 let vertexFace=Array.from({length:q},()=>Array.from({length:F},fresh));
 for(let f=0;f<F;f++)add(lit(vertexFace[0][f],f===root));
 for(let j=1;j<q;j++){let a=vertexFace[j];clauses.push(a);for(let f=0;f<F;f++)for(let g=f+1;g<F;g++)add(-a[f],-a[g])}
 let routeCounts=[],pathTypes=[],selectors=[];
 for(let e=p;e<m;e++){
  let j=e-p,R=D.routes(j===0||j===q-1?30:63,j===0?root:-1,j===q-1?root:-1);routeCounts.push(R.length);
  let sel=R.map(fresh);clauses.push(sel);pathTypes.push(R);selectors.push(sel);
  // Sequential at most one, redundant but strengthens unit propagation.
  let prev=0;for(let s of sel){let now=fresh();add(-s,now);if(prev){add(-prev,now);add(-prev,-s)}prev=now}
  for(let i=0;i<R.length;i++){
   let {start,end,path}=R[i],s=sel[i];add(-s,vertexFace[j][start]);add(-s,vertexFace[(j+1)%q][end]);
   for(let a=0;a<path.length;a++){
    let {e:f,k,s:sgn}=path[a];add(-s,lit(crossingSign(f,e),sgn));
    let A=w.slice(f*3,(f+1)*3).map(k=>pairs[k].find(g=>g!==f));
    for(let b=0;b<A.length;b++)add(-s,lit(before(f,A[b],e),b<k));
    for(let b=a+1;b<path.length;b++)add(-s,before(e,f,path[b].e));
   }
  }
 }
 // Compatibility table: adjacent B-edges can have only their shared endpoint.
 let cache=new Map(),numAdj=0;
 function tbl(j,k,adj){let rt=j===0?1:j===q-1?2:0,st=k===0?1:k===q-1?2:0,key=[rt,st,adj].join(':');let T=cache.get(key);
  if(!T){T=pathTypes[j].map(a=>pathTypes[k].map(b=>routeCompatibility(D,a,b,adj,rt,st)));cache.set(key,T)} return T
 }
 for(let j=0;j<q;j++){let k=(j+1)%q,T=tbl(j,k,true);for(let i=0;i<T.length;i++){clauses.push([-selectors[j][i],...selectors[k].filter((_,r)=>T[i][r])]);numAdj++}for(let r=0;r<T[0].length;r++){clauses.push([-selectors[k][r],...selectors[j].filter((_,i)=>T[i][r])]);numAdj++}}
 // Independent root-tip/ordinary compatibility (necessarily at most 1 forced crossing).
 for(let j of [0,q-1])for(let k=0;k<q;k++)if(k!==j&&k!==(j+1)%q&&k!==(j+q-1)%q){let T=tbl(j,k,false);for(let i=0;i<T.length;i++)for(let r=0;r<T[i].length;r++)if(!T[i][r])add(-selectors[j][i],-selectors[k][r])}
 // Exact shared-segment order propagation for adjacent edges.
 let orderClauses=0, maskCache=new Map();
 if(exactAdjacent)for(let j=0;j<q;j++){
  let k=(j+1)%q,rt=j===0?1:j===q-1?2:0,st=k===0?1:k===q-1?2:0,key=[rt,st].join(':');
  let T=maskCache.get(key);
  if(!T){T=pathTypes[j].map(a=>pathTypes[k].map(b=>routeMasks(D,a,b,true,rt,st)));maskCache.set(key,T)}
  for(let i=0;i<T.length;i++)for(let r=0;r<T[i].length;r++){
   let {same,masks}=T[i][r];if(!masks.length)continue; // prior compatibility clause excludes the pair
   let left=-selectors[j][i],right=-selectors[k][r];
   // mask=0 means first edge precedes second along the oriented A edge.
   let lits=same.map(e=>before(e,p+j,p+k));
   // Enumerate mixed-order assignments in this pair's at-most-six common A segments.
   // Prefix subcube clauses compress all forbidden masks, not just forced bits.
   function reject(rem,allowed,prefix){
    if(!allowed.length){add(left,right,...prefix);orderClauses++;return}
    if(allowed.length===1<<rem.length)return;
    // choose currently strongest splitting variable (most unbalanced allowed masks).
    let bit=rem[0],best=-1;
    for(let t of rem){let n=allowed.filter(m=>m>>t&1).length,score=Math.abs(allowed.length-2*n);if(score>best){best=score;bit=t}}
    let rest=rem.filter(t=>t!==bit);
    reject(rest,allowed.filter(m=>!(m>>bit&1)),[...prefix,-lits[bit]]);
    reject(rest,allowed.filter(m=>m>>bit&1),[...prefix,lits[bit]]);
   }
   reject(same.map((_,t)=>t),masks,[]);
  }
 }
 // Shared B-self-crossing face consistency, indexed by route-transition types.
 let transitionCount=0, faceClauses=0;
 let crossFaces=new Map();
 for(let e=p;e<m;e++)for(let f=e+1;f<m;f++)if(cid(e,f)!==undefined){
   let fs=Array.from({length:F},fresh);crossFaces.set(cid(e,f),fs);
   add(...fs);
   for(let i=0;i<F;i++)for(let j=i+1;j<F;j++)add(-fs[i],-fs[j]);
 }
 for(let j=0;j<q;j++){
  let e=p+j, groups=new Map();
  for(let i=0;i<pathTypes[j].length;i++){
   let R=pathTypes[j][i],path=R.path;
   for(let z=0;z<=path.length;z++){
    let a=z?path[z-1].e:-1,b=z<path.length?path[z].e:-1,face=z?path[z-1].to:R.start,key=[a,b,face].join(':');
    if(!groups.has(key))groups.set(key,{a,b,face,sels:[]});groups.get(key).sels.push(selectors[j][i]);
   }
  }
  for(let {a,b,face,sels} of groups.values()){
   let t=fresh();transitionCount++;
   for(let s of sels)add(-s,t);
   add(-t,...sels);
   for(let f=p;f<m;f++)if(f!==e&&cid(e,f)!==undefined){
    let clause=[-t];
    if(a>=0)clause.push(-before(e,a,f));
    if(b>=0)clause.push(-before(e,f,b));
    clause.push(crossFaces.get(cid(e,f))[face]);add(...clause);faceClauses++;
   }
  }
 }
 // Forced proper-chord intersections with fixed boundary positions. When
 // two interior B fragments have four distinct A-face boundary darts and
 // alternate, their unique B crossing lies in both gaps.
 let chordGroups=[],chordClauses=0, chTypes=0;
 for(let j=0;j<q;j++){
  let groups=new Map();
  for(let i=0;i<pathTypes[j].length;i++){
   let path=pathTypes[j][i].path;
   for(let z=1;z<path.length;z++){
    let x=path[z-1],y=path[z],key=[x.toD,y.fromD].join(':');
    if(!groups.has(key))groups.set(key,{face:x.to,a:x.e,b:y.e,u:x.toD,v:y.fromD,sels:[]});
    groups.get(key).sels.push(selectors[j][i]);
   }
  }
  let byFace=Array.from({length:F},()=>[]);
  for(let type of groups.values()){
   let t=fresh();type.t=t;chTypes++;
   for(let s of type.sels)add(-s,t);add(-t,...type.sels);
   byFace[type.face].push(type);
  }
  chordGroups.push(byFace);
 }
 let between=(x,a,b)=>(a<x&&x<b)||(b<x&&x<a);
 for(let j=0;j<q;j++)for(let k=j+1;k<q;k++){
  let e=p+j,f=p+k;if(cid(e,f)===undefined)continue;
  for(let face=0;face<F;face++)for(let T of chordGroups[j][face])for(let W of chordGroups[k][face]){
   // Distinct darts guarantee crossing positions along face boundary segments
   // separated regardless of within-segment mixed crossing order.
   if(new Set([T.u,T.v,W.u,W.v]).size!==4)continue;
   let u=D.pos[T.u],v=D.pos[T.v],x=D.pos[W.u],y=D.pos[W.v];
   if(between(u,x,y)===between(v,x,y))continue;
   for(let z of [before(e,T.a,f),before(e,f,T.b),before(f,W.a,e),before(f,e,W.b)]){add(-T.t,-W.t,z);chordClauses++}
  }
 }
 C.chTypes=chTypes;C.chordClauses=chordClauses;
 C.numAdj=numAdj;C.orderClauses=orderClauses;C.transitionCount=transitionCount;C.faceClauses=faceClauses;
 // Extend no-removal to paths including the root as endpoint. For p+q=24 all shorter
 // figures are excluded by the literature, so these constraints are safe.
 let xorMemo=new Map;function xor(a,b){if(!a)return b;if(!b)return a;if(a===b)return 0;if(a===-b)throw Error("unexpected complementary base literals");let key=[a,b].sort((x,y)=>x-y).join(",");let t=xorMemo.get(key);if(!t){t=fresh();xorMemo.set(key,t);add(-a,-b,-t);add(a,b,-t);add(a,-b,t);add(-a,b,t)}return t}
 if(minimal){
   let ends=Array.from({length:m},(_,i)=>i<p?[i,(i+1)%p]:[i===p?0:i-1,i===m-1?0:i]);
   for(let[lo,hi]of [[0,p],[p,m]])for(let i of [lo,hi-3]){
    let k=i+2, u=ends[i][0],v=ends[k][1],F=[];
    for(let f=0;f<m;f++)if(f<i||f>k){
     let a=cid(i,f)===undefined?0:before(i,f,k),b=cid(k,f)===undefined?0:before(k,i,f);
     if(ends[f].includes(u)||ends[f].includes(v)){if(a)F.push(a);if(b)F.push(b)}
     else {let z=xor(a,b);if(!z)throw Error("unexpected missing both");F.push(-z)}
    }clauses.push(F)
   }
 }
 C.nv=nv;C.routeCounts=routeCounts;return C;
}

/* Pairwise route-compatibility relaxation. For fixed routes, relative orders at each
   shared A-segment are the only unknown boundary positions. Proper arcs in any
   A-face cross at least once iff their endpoints alternate; more than one forced
   crossing contradicts an independent B-pair. Adjacent B-edges join at a vertex
   to make a proper arc in that face, requiring zero alternating chord pairs.
   Other free terminal arcs are ignored (sound necessary condition). */
function routeCompatibility(D,R,S,adj=false,rootR=0,rootS=0){
 if(adj&&R.end!==S.start)return false;
 let sa=new Map(R.path.map(x=>[x.e,x.k])),same=[];
 for(let x of S.path)if(sa.get(x.e)===x.k)same.push(x.e);
 let index=new Map(same.map((x,i)=>[x,i])),root= D.root,rootF= D.pos.length-12;
 function port(x,from,who){let d=from?x.fromD:x.toD,s=from?x.s:1-x.s;return {v:D.pos[d],s,i:index.get(x.e)??-1,who}}
 const rootPort={v:D.pos[rootF]-.5,s:0,i:-1,who:0};
 function chords(T,who,rt){
  let C=[];for(let k=1;k<T.path.length;k++)C.push([T.path[k-1].to,port(T.path[k-1],false,who),port(T.path[k],true,who)]);
  if(rt===1)C.push([root,rootPort,port(T.path[0],true,who)]);
  if(rt===2)C.push([root,port(T.path.at(-1),false,who),rootPort]);
  return C
 }
 let A=chords(R,0,rootR),B=chords(S,1,rootS),tests=[];
 for(let a of A)for(let b of B)if(a[0]===b[0]&&!(rootR===2&&rootS===1&&a.includes(rootPort)&&b.includes(rootPort)))tests.push([a,b]);
 if(adj&&!(rootR===2&&rootS===1)){let J=[R.end,port(R.path.at(-1),false,0),port(S.path[0],true,1)];for(let c of [...A,...B])if(c[0]===J[0])tests.push([c,J]);}
 function position(t,mask){if(t.i<0)return t.v+.5;let bit=(mask>>t.i&1)^t.who^(1-t.s);return t.v+(bit?.75:.25)}
 const between=(x,a,b)=>(a<x&&x<b)||(b<x&&x<a);
 // A root terminal port is intended to be just before the first root dart.
 // Position must remain distinct from the interior of that dart.
 function alternate(a,b,mask){let x=position(a[1],mask),y=position(a[2],mask),u=position(b[1],mask),v=position(b[2],mask);return between(x,u,v)!==between(y,u,v)}
 for(let m=0;m<(1<<same.length);m++){let n=0;for(let [a,b]of tests){if(alternate(a,b,m)&&++n>(adj?0:1))break}if(n<=(adj?0:1))return true}
 return false
}

function routeMasks(D,R,S,adj=false,rootR=0,rootS=0){
 if(adj&&R.end!==S.start)return {same:[],masks:[]};
 let sa=new Map(R.path.map(x=>[x.e,x.k])),same=[];
 for(let x of S.path)if(sa.get(x.e)===x.k)same.push(x.e);
 let index=new Map(same.map((x,i)=>[x,i])),root= D.root,rootF= D.pos.length-12;
 function port(x,from,who){let d=from?x.fromD:x.toD,s=from?x.s:1-x.s;return {v:D.pos[d],s,i:index.get(x.e)??-1,who}}
 const rootPort={v:D.pos[rootF]-.5,s:0,i:-1,who:0};
 function chords(T,who,rt){
  let C=[];for(let k=1;k<T.path.length;k++)C.push([T.path[k-1].to,port(T.path[k-1],false,who),port(T.path[k],true,who)]);
  if(rt===1)C.push([root,rootPort,port(T.path[0],true,who)]);
  if(rt===2)C.push([root,port(T.path.at(-1),false,who),rootPort]);
  return C
 }
 let A=chords(R,0,rootR),B=chords(S,1,rootS),tests=[];
 for(let a of A)for(let b of B)if(a[0]===b[0]&&!(rootR===2&&rootS===1&&a.includes(rootPort)&&b.includes(rootPort)))tests.push([a,b]);
 if(adj&&!(rootR===2&&rootS===1)){let J=[R.end,port(R.path.at(-1),false,0),port(S.path[0],true,1)];for(let c of [...A,...B])if(c[0]===J[0])tests.push([c,J]);}
 function position(t,mask){if(t.i<0)return t.v+.5;let bit=(mask>>t.i&1)^t.who^(1-t.s);return t.v+(bit?.75:.25)}
 const between=(x,a,b)=>(a<x&&x<b)||(b<x&&x<a);
 // A root terminal port is intended to be just before the first root dart.
 // Position must remain distinct from the interior of that dart.
 function alternate(a,b,mask){let x=position(a[1],mask),y=position(a[2],mask),u=position(b[1],mask),v=position(b[2],mask);return between(x,u,v)!==between(y,u,v)}
 let masks=[];for(let m=0;m<(1<<same.length);m++){let n=0;for(let [a,b]of tests){if(alternate(a,b,m)&&++n>(adj?0:1))break}if(n<=(adj?0:1))masks.push(m)}
 return {same,masks}
}


if(typeof module!=="undefined")module.exports={c6Patterns,c6Dual,strengthenC6,routeCompatibility,routeMasks};

if(require.main===module){
 let [mode,q,pattern,opt]=process.argv.slice(2),M=model(6,+q),P=c6Patterns()[+pattern];if(!P)throw Error("pattern 0..15");
 let minimal=!!opt?.includes("minimal"), C=fourStrandCNF(M,minimal,true,false,6,false,0,true);
 strengthenC6(M,C,P,minimal);
 if(opt?.includes("core2"))require("./frontier_extra_constraints.js").core2(M,C);
 if(mode==="stats")console.log(JSON.stringify({nv:C.nv,clauses:C.clauses.length,pattern:+pattern,routeCounts:C.routeCounts,numAdj:C.numAdj,orderClauses:C.orderClauses,transitionCount:C.transitionCount,faceClauses:C.faceClauses,chTypes:C.chTypes,chordClauses:C.chordClauses}));
 else if(mode==="dimacs")process.stdout.write(emitDIMACS(C));else throw Error("stats|dimacs q pattern [minimal-core2]");
}
