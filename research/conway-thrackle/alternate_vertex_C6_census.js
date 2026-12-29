// Exact C6 Gauss-order census. Run: node alternate_vertex_C6_census.js
// Enumerates all orders, tests symmetric diagonal idempotence, then alternate cut projections.
function census(p){
let pairs=[],adj=Array.from({length:p},()=>[]);for(let i=0;i<p;i++)for(let j=i+1;j<p;j++)if(j-i!==1&&j-i!==p-1){let k=pairs.length;pairs.push([i,j]);adj[i].push(k);adj[j].push(k)}
let n=pairs.length;
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(z=>[x,...z]))}
let opts=adj.map(perms),counts=[0,0,0,0],sample=null;
function rec(i,w){if(i<p){for(let o of opts[i])rec(i+1,w.concat(o));return}
let first=Array(n).fill(-1),last=Array(n).fill(-1);
for(let j=0;j<w.length;j++){let c=w[j];if(first[c]<0)first[c]=j;else last[c]=j}
for(let c=0;c<n;c++)if((last[c]-first[c])%2===0)return;counts[0]++;
let rows=Array(n).fill(0);for(let c=0;c<n;c++)for(let d=c+1;d<n;d++){let q=(first[c]<first[d]&&first[d]<last[c])^(first[c]<last[d]&&last[d]<last[c]);if(q){rows[c]|=1<<d;rows[d]|=1<<c}}
const par=x=>{x^=x>>>16;x^=x>>>8;x^=x>>>4;return (0x6996>>>(x&15))&1};
let E=Array.from({length:n},()=>[]);for(let c=0;c<n;c++)for(let d=c+1;d<n;d++){let k=par(rows[c]&rows[d]);if(rows[c]>>d&1){E[c].push([d,k^1]);E[d].push([c,k^1])}else if(k)return}counts[1]++;
let D=Array(n).fill(-1),comps=[];
for(let c=0;c<n;c++)if(D[c]<0){let queue=[c];D[c]=0;for(let j=0;j<queue.length;j++){let a=queue[j];for(let [b,v] of E[a]){if(D[b]<0){D[b]=D[a]^v;queue.push(b)}else if(D[b]!== (D[a]^v))return}}comps.push(queue)}
counts[2]++;
let states=[];for(let i=2;i<p;i+=2){let s=0;for(let k=0;k<n;k++)if(pairs[k][0]<i&&i<=pairs[k][1])s|=1<<k;states.push(s)}
for(let mask=0;mask<1<<comps.length;mask++){let d=D.slice();for(let j=0;j<comps.length;j++)if(mask>>j&1)for(let k of comps[j])d[k]^=1;
let ok0=true,ok1=true;for(let s of states){let r=0;for(let k=0;k<n;k++)if(par((rows[k]^(d[k]<<k))&s))r|=1<<k;ok0&&=r===0;ok1&&=r===s}if(ok0||ok1){counts[3]++;if(!sample)sample={pairs,w,d,rows,states,ok0,ok1}}}
}
rec(0,[]);return{p,counts,sample}
}
const result=census(6);console.log(JSON.stringify(result));
if(JSON.stringify(result.counts)!==JSON.stringify([256,8,8,0]))throw Error('census mismatch');
