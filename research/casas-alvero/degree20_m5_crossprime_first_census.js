// Standalone exact m=5 first-label census, node or V8.
// No assumptions about ramification; necessary masks only.
const M=5,N=1<<(19-M);
const C=Array.from({length:21},(_,n)=>Array(n+1).fill(1));for(let n=2;n<=20;n++)for(let k=1;k<n;k++)C[n][k]=C[n-1][k-1]+C[n-1][k];
const mod=(x,p)=>(x%p+p)%p;
let base=[];for(let J=0;J<N;J++){let b=Array(21).fill(0);b[20]=1;b[19]=18;const bit=i=>(J>>(i-M))&1;for(let i=18;i>=M;i--)if(bit(i))b[i]=mod(-b.slice(i+1).reduce((a,x,k)=>a+C[20-i][k+1]*x,0),19);let E=-1;for(let i=M;i<=18;i++)E+=(C[20][i]/19)*b[i];if(E%19||bit(10)&&(bit(5)||bit(15)))continue;let r=M;while(!b[r])r++;base.push({J,r});}
const P=17,Q=289,add=new Uint16Array(Q*Q),mul=new Uint16Array(Q*Q),neg=new Uint16Array(Q);for(let a=0;a<Q;a++){let a0=a%P,a1=a/P|0;neg[a]=mod(-a0,P)+P*mod(-a1,P);for(let b=0;b<Q;b++){let b0=b%P,b1=b/P|0;add[a*Q+b]=mod(a0+b0,P)+P*mod(a1+b1,P);mul[a*Q+b]=mod(a0*b0+3*a1*b1,P)+P*mod(a0*b1+a1*b0,P);}}
const p17=[["triple",[0,1],1,1,false],["exterior+",[0,161,1,32],161,0,true],["exterior-",[0,144,287,1],144,0,true],["cube",[0,1,42,263],0,0,false],["double+",[0,1,15],0,1,false],["double-",[0,8,1],0,8,false]];
const W=Array.from({length:21},(_,i)=>i<M?0:mod((C[20][i]-(i>=17?C[3][i-17]:0))/17,17));
const closure=T=>{for(let i=0;i<19-M;i++)for(let j=0;j<N;j++)if(!(j&(1<<i))&&T[j|(1<<i)])T[j]=1;return T};
let reports=[],union=new Set();for(let [type,roots,c,h18,simple] of p17){let b=new Uint16Array(21),table={};b[20]=1;b[19]=neg[c];for(let i=18;i>=M;i--){table[i]={};for(let y of roots){let p=1,T=[];for(let j=i+1;j<=20;j++){p=mul[p*Q+y];T[j]=mul[p*Q+mod(C[20-i][j-i],17)];}table[i][y]=T;}}
function val(i,y){let t=0,T=table[i][y];for(let j=i+1;j<=20;j++)t=add[t*Q+mul[T[j]*Q+b[j]]];return neg[t];}
b[18]=val(18,h18);b[17]=val(17,1);let E=0,mark=0;for(let i=17;i<=20;i++){E=add[E*Q+mul[b[i]*Q+W[i]]];if(i===17&&c===1)mark|=1<<(i-M);if(i===18&&c===h18)mark|=1<<(i-M);}
let T=new Uint8Array(N),labels=0;function dfs(i,e,J){if(i<M){if(!e){T[J]=1;labels++;}return;}for(let y of roots){b[i]=val(i,y);dfs(i-1,add[e*Q+mul[b[i]*Q+W[i]]],J|(y===c?1<<(i-M):0));}}dfs(16,E,mark);let exact=T.reduce((a,b)=>a+b,0);if(!simple)closure(T);let surv=base.filter(x=>T[x.J]);for(let x of surv)union.add(x.J);reports.push({type,labels,exact,survivors:surv.map(x=>x.J)});}
const m=x=>mod(x,5),pow=Array.from({length:5},(_,a)=>Array.from({length:21},(_,k)=>{let z=1;for(let i=0;i<k;i++)z=m(z*a);return z})),inv=[0,1,3,2,4],T0=new Uint8Array(N),T1=new Uint8Array(N),stats=[];
for(let [root,d,type] of [[[0,1,2],1,"U1"],[[0,1,3],3,"U2"],[[0,1,4],0,"U3"]]){let total=0,eq=0;for(let c of root)for(let s10 of root.filter(x=>x!==d)){let t=m(s10-d),b=new Uint8Array(21),T={};b[20]=1;b[19]=m(-c);for(let i=18;i>=M;i--){T[i]={};for(let y of root)T[i][y]=Array.from({length:21},(_,j)=>j>i?m(C[20-i][j-i]*pow[y][j-i]):0);}
function wt(l,i,y){let k=5*l;if(i<k)return 0;return m((C[20-k][i-k]-(i%5===0?C[4-l][i/5-l]:0))/5*pow[y][i-k]);}
let weights=Array.from({length:21},(_,i)=>m(-4*wt(1,i,d)+8*t*t*wt(3,i,d)-6*wt(2,i,s10)-inv[t]*(wt(0,i,d)-wt(0,i,s10))));
function dfs(i,J,e){if(i<M){total++;T0[J]=1;if(!e){eq++;T1[J]=1;}return;}for(let y of (i===5||i===15?[d]:i===10?[s10]:root)){let z=0;for(let j=i+1;j<=20;j++)z+=T[i][y][j]*b[j];b[i]=m(-z);dfs(i-1,J|(y===c?1<<(i-M):0),m(e+weights[i]*b[i]));}}
dfs(18,0,m(-t*t*t+weights[20]+weights[19]*b[19]));}stats.push({type,total,eq});}
closure(T0);closure(T1);
let ok=base.filter(x=>union.has(x.J)&&T0[x.J]&&(!((x.J&1)&&(x.J&(1<<(15-M))))||T1[x.J]));
console.log(JSON.stringify({base:base.length,p17:reports.map(x=>({...x,survivors:x.survivors.length})),stats,remaining:ok.length,byr:Array.from({length:20-M},(_,i)=>[i+M,ok.filter(x=>x.r===i+M).length]),J:ok.map(x=>x.J)}));
