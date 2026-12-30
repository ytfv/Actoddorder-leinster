function audit(){
const n=6, pairs=[],id=Array.from({length:n},()=>Array(n).fill(-1)),adj=Array.from({length:n},()=>[]);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(j!==i+1&&!(i===0&&j===n-1)){let c=pairs.length;id[i][j]=id[j][i]=c;pairs.push([i,j]);adj[i].push(j);adj[j].push(i);}
const C=pairs.length,nd=4*C+2*n,V=C+n,E=nd/2;
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(y=>[x,...y])):[[]];
const opts=adj.map(perms);let planar=0,evenWords=0,category={},witness={};
for(let word=0;word<6**6;word++){
 let w=word,ord=[],first=Array(C).fill(-1),last=Array(C).fill(-1);
 for(let i=0;i<n;i++){ord.push(opts[i][w%6]);w=Math.floor(w/6);}
 let t=0;for(let i=0;i<n;i++)for(let j of ord[i]){let k=id[i][j];if(first[k]<0)first[k]=t;else last[k]=t;t++;}
 if(first.some((x,k)=>(last[k]-x)%2===0))continue;evenWords++;
 let rev=Array(nd),rot=Array(nd),segments=[];
 for(let i=0;i<n;i++){rot[4*C+2*i]=4*C+2*i+1;rot[4*C+2*i+1]=4*C+2*i;}
 for(let i=0;i<n;i++){
  let prev=4*C+2*i;
  for(let j of ord[i]){let h=4*id[i][j]+Number(i>j),arr=h+2;rev[prev]=arr;rev[arr]=prev;if(prev<4*C)segments.push({dart:prev,from:Math.floor(prev/4),to:Math.floor(arr/4),label:i});prev=h;}
  let arr=4*C+2*((i+1)%n)+1;rev[prev]=arr;rev[arr]=prev;
 }
 for(let signs=0;signs<1<<C;signs++){
  for(let k=0;k<C;k++){let [a,b,c,d]=[4*k,4*k+1,4*k+2,4*k+3];if((signs>>k)&1)[b,d]=[d,b];rot[a]=b;rot[b]=c;rot[c]=d;rot[d]=a;}
  let faceOf=Array(nd).fill(-1),F=0;
  for(let h=0;h<nd;h++)if(faceOf[h]<0){let x=h;do{if(faceOf[x]>=0)throw Error('bad cycle');faceOf[x]=F;x=rot[rev[x]];}while(x!==h);F++;}
  if(V-E+F!==2)continue;planar++;
  let dsu=Array.from({length:F},(_,i)=>i),find=x=>dsu[x]===x?x:dsu[x]=find(dsu[x]);
  for(let i=0;i<n;i++)dsu[find(faceOf[4*C+2*i])]=find(faceOf[4*C+2*i+1]);
  let masks=Array(F).fill(0);for(let i=0;i<n;i++)masks[find(faceOf[4*C+2*i])]|=1<<i;
  let cols=Array(C).fill(0);for(let k=0;k<C;k++)for(let j=0;j<4;j++)cols[k]^=1<<find(faceOf[4*k+j]);let targets=[];let occ=masks.map((v,i)=>v?i:-1).filter(i=>i>=0);for(let k=1;k<occ.length;k++)targets.push((1<<occ[0])^(1<<occ[k]));let min=100,examples=[];for(let s=0;s<1<<C;s++){let count=s.toString(2).replaceAll("0","").length;if(count>min)continue;let span=new Set([0]);for(let k=0;k<C;k++)if(s>>k&1)for(let x of [...span])span.add(x^cols[k]);if(targets.every(t=>span.has(t))){if(count<min)examples=[];min=count;examples.push(s);}}let valid=[];for(let s=0;s<1<<C;s++){let span=new Set([0]);for(let k=0;k<C;k++)if(s>>k&1)for(let x of [...span])span.add(x^cols[k]);if(targets.every(t=>span.has(t)))valid.push(s);}let minimal=valid.filter(s=>!valid.some(t=>t!==s&&(s&t)===t));let key=minimal.join(",");if(key!=="18,21,42,45,67,69,70,81,105,130,133,144,168,196,280,290,293,296,304,329,332,356,392")throw Error("support mismatch "+key);witness[key]??={word,signs,cols,targets,minimal};category[key]=(category[key]||0)+1;
 }
}
return {evenWords,planar,category,witness};
}
console.log(JSON.stringify(audit()));
