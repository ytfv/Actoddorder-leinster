// node springer-1979-odd-split-axis-search.js [wordDepth=17] [orbitDepth=17]
// Exact primitive integer projective matrices; no floating point except bit-length.
// All nonempty reduced words through 17 and all conjugates of F axis through 17.
const wordDepth=Number(process.argv[2]||17),orbitDepth=Number(process.argv[3]||17);
const q=46655n,a=216n,gs=[[a*q,-q*q,q*q+a*a,-a*q],[0n,1n,-1n,0n],[0n,36n,-1n,0n]];
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a}
function norm(v){let d=v.reduce(gcd,0n);if(!d)throw Error("zero vector");if(v.find(x=>x)<0n)d=-d;return v.map(x=>x/d)}
function prod(g,h){return norm([g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]])}
function sq(n){if(n<0n)return null;if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x*x===n?x:null;x=y}}
function key(v){return norm(v).join("/")}
function pair(x,y){return [x,y].sort().join("|")}
function act(g,v){return norm([g[0]*v[0]+g[1]*v[1],g[2]*v[0]+g[3]*v[1]])}
let seen=new Map(),pairs=new Map(),pool=[],counts=[];
function add(v,w,txt,layer){const k=key(v),l=key(w),a=seen.get(k),b=seen.get(l);
 if(a&&a.other!==l)throw Error(JSON.stringify({kind:"collision",point:k,old:a,new:{word:txt,other:l}}));
 if(b&&b.other!==k)throw Error(JSON.stringify({kind:"collision",point:l,old:b,new:{word:txt,other:k}}));
 if(a||b)return;
 seen.set(k,{other:l,word:txt});seen.set(l,{other:k,word:txt});pairs.set(pair(k,l),txt);layer.push([v,w,txt]);}
add([1n,0n],[0n,1n],"",pool);
for(let d=1;d<=orbitDepth;d++){let next=[];for(const [v,w,txt] of pool)for(let j=0;j<3;j++)add(act(gs[j],v),act(gs[j],w),"ABC"[j]+txt,next);pool=next;counts.push(next.length);console.log({d,count:next.length,total:seen.size});}
let seeds=new Map(),seenWords=new Map(),n=0,split=0,powerCounts={},bad=[];
function processWord(h,w){let [a,b,c,d]=h,t=a+d,disc=(a-d)**2n+4n*b*c;
 if(disc===0n){if(b||c||a!==d)throw Error(JSON.stringify({kind:"direct unipotent",word:w,matrix:h.map(String)}));return}
 let D=sq(disc);if(D===null)return;let pts=[t+D,t-D].map(l=>{let v=[2n*b,l-2n*a];if(v[0]===0n&&v[1]===0n)v=[l-2n*d,2n*c];return key(v)});
 let x=pts[0],y=pts[1];split++;let oldx=seenWords.get(x),oldy=seenWords.get(y);
 if(oldx&&oldx.other!==y)throw Error(JSON.stringify({kind:"word collision",w,point:x,old:oldx,other:y}));
 if(oldy&&oldy.other!==x)throw Error(JSON.stringify({kind:"word collision",w,point:y,old:oldy,other:x}));
 seenWords.set(x,{other:y,w});seenWords.set(y,{other:x,w});
 let p=pair(x,y);seeds.set(p,{pts,w});if(!pairs.has(p))bad.push({kind:"not F conjugate pair",word:w,pts});
 let [u,v]=norm([t+D,t-D]);if(u<0n)u=-u;if(v<0n)v=-v;if(u<v)[u,v]=[v,u];let k=0;while(u%36n===0n){u/=36n;k++}
 if(u!==1n||v!==1n)bad.push({kind:"not F ratio",word:w,ratio:norm([t+D,t-D]).map(String)});
 else powerCounts[k]=(powerCounts[k]||0)+1;
}
function visit(h,w,last,k){if(k===0)return;for(let j=0;j<3;j++)if(j!==last){let x=prod(gs[j],h),ww="ABC"[j]+w;n++;processWord(x,ww);visit(x,ww,j,k-1)}}
visit([1n,0n,0n,1n],"",-1,wordDepth);
console.log({n,split,seeds:seeds.size,powerCounts,badN:bad.length,bad:bad.slice(0,20),orbitCounts:counts,orbitPairs:pairs.size});
if(!bad.length)console.log("All bounded split words conjugate projectively to a power of F; no bounded noncentral repeated eigenvalue and no F-axis collision.");
