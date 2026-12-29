
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]))}
const bank=(s,b)=>3*s+(b?2:0),corner=s=>3*s+1;
function alt(a,b,c,d){if(a>b)[a,b]=[b,a];return (a<c&&c<b)!==(a<d&&d<b)}
function gen(start,end){let vis=[0,1,2,3].filter(s=>s!==start&&s!==end),out=[];for(let p of perms(vis))for(let k=0;k<2**vis.length;k++){let entry=p.map((s,i)=>bank(s,k>>i&1)),exit=p.map((s,i)=>bank(s,1-(k>>i&1))),ch=[];for(let i=0;i<p.length-1;i++)ch.push([exit[i],entry[i+1]]);if(start>=0)ch.unshift([corner(start),entry[0]]);if(end>=0)ch.push([exit.at(-1),corner(end)]);let ok=true;for(let i=0;i<ch.length;i++)for(let j=i+1;j<ch.length;j++)if(alt(...ch[i],...ch[j]))ok=false;if(ok)out.push({start,end,p,k,ch,begin:start<0?entry[0]:null,finish:end<0?exit.at(-1):null})}return out}
function compatible(f,g,adj){let shared=f.p.filter(s=>g.p.includes(s)),F=f.ch.map(c=>c.map(x=>2*x)),G=g.ch.map(c=>c.map(x=>2*x+1));for(let bit=0;bit<2**shared.length;bit++){let pos=Array(24).fill(-1),n=0;for(let s=0;s<4;s++){let ix=shared.indexOf(s),ord=ix<0?[0,1]:(bit>>ix&1)?[1,0]:[0,1];for(let color of ord){if((color===0?f:g).p.includes(s))pos[2*bank(s,0)+color]=n++}if(f.start===s||f.end===s)pos[2*corner(s)]=n++;if(g.start===s||g.end===s)pos[2*corner(s)+1]=n++;for(let color of ord.slice().reverse()){if((color===0?f:g).p.includes(s))pos[2*bank(s,1)+color]=n++}}
let cnt=0;for(let a of F)for(let b of G)if(alt(pos[a[0]],pos[a[1]],pos[b[0]],pos[b[1]]))cnt++;if(adj?cnt:cnt>1)continue;if(adj){let a=pos[2*f.finish],b=pos[2*g.begin+1],ok=true;for(let ch of F.concat(G))if(alt(a,b,pos[ch[0]],pos[ch[1]])){ok=false;break}if(!ok)continue}return true}return false}

let I=gen(-1,-1),A=gen(0,-1),B=gen(-1,1),C=gen(2,-1),D=gen(-1,3),V=[...I,...A,...B,...C,...D];
if(I.length!==64||A.length!==8||B.length!==8||C.length!==8||D.length!==8)throw Error("type count");
let s=[64,72,81,88],p=[s[0],0,0,s[1]],q=[s[2],35,0,s[3]],all=[...p,...q];for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++)if(!compatible(V[all[i]],V[all[j]],false))throw Error("pair");
for(let W of [p,q])for(let i=0;i<W.length-1;i++)if(!compatible(V[W[i]],V[W[i+1]],true))throw Error("adjacent");
console.log("Verified explicit abstract C6 wedge C6 countermodel to pairwise four-spoke relaxation");
