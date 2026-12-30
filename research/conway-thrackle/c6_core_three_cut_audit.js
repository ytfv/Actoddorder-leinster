function audit(){
const n=6, pairs=[],id=Array.from({length:n},()=>Array(n).fill(-1)),adj=Array.from({length:n},()=>[]);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(j!==i+1&&!(i===0&&j===n-1)){let c=pairs.length;id[i][j]=id[j][i]=c;pairs.push([i,j]);adj[i].push(j);adj[j].push(i);}
const C=pairs.length,nd=4*C+2*n,V=C+n,E=nd/2;
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(y=>[x,...y])):[[]];
const opts=adj.map(perms);let planar=0,evenWords=0,category={},witness={},cutPatterns={};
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
  let degree=Array(C).fill(0);for(let s of segments){degree[s.from]++;degree[s.to]++;s.faces=[find(faceOf[s.dart]),find(faceOf[rev[s.dart]])].sort((a,b)=>a-b);if(s.faces[0]===s.faces[1])throw Error('bridge');}
  let can=(ss)=>{let faces=ss[0].faces;if(ss.some(s=>s.faces.join()!=faces.join()))throw Error('series faces mismatch');let vm=masks[faces[0]]|masks[faces[1]],em=ss.reduce((a,s)=>a|(1<<s.label),0),uncovered=0;for(let i=0;i<n;i++)if(!(vm&((1<<i)|(1<<((i+1)%n)))))uncovered|=1<<i;return {ok:(uncovered&~em)===0,vm,em,uncovered};};
  let single=0,double=0;for(let s of segments){let z=can([s]);if(z.ok){single++;witness.single??={word,signs,s,z};}}
  for(let c=0;c<C;c++)if(degree[c]===2){let ss=segments.filter(s=>s.from===c||s.to===c);if(ss.length!==2)throw Error('bad degree');let z=can(ss);if(z.ok){double++;witness.double??={word,signs,c,ss,z};}}
  let cc=(D)=>{let g=Array.from({length:C},()=>[]);for(let s of segments)if(!D.includes(s)){g[s.from].push(s.to);g[s.to].push(s.from);}let seen=new Set(),cs=[];for(let i=0;i<C;i++)if(!seen.has(i)){let st=[i];seen.add(i);for(let j=0;j<st.length;j++)for(let z of g[st[j]])if(!seen.has(z)){seen.add(z);st.push(z);}cs.push(st);}return cs;};
let cuts={};for(let i=0;i<segments.length;i++)for(let j=i+1;j<segments.length;j++)for(let k=j+1;k<segments.length;k++){let s=segments[i],t=segments[j],u=segments[k];let cc3=cc([s,t,u]);if(cc3.length<2||cc([s,t]).length>1||cc([s,u]).length>1||cc([t,u]).length>1)continue;let key=cc3.map(x=>x.length).sort((a,b)=>a-b).join(",")+":labels="+new Set([s.label,t.label,u.label]).size;cuts[key]=(cuts[key]||0)+1;}
let cp=JSON.stringify(cuts);cutPatterns[cp]=(cutPatterns[cp]||0)+1;
let key=single+','+double;category[key]=(category[key]||0)+1;
 }
}
return {evenWords,planar,category,cutPatterns};
}
console.log(JSON.stringify(audit()));
