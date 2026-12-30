// Exact BigInt projective endpoint-pair search and witness verification.
// Run: node research/springer-1979-star-endpoint-collision.js
// Lowercase generator letters denote inverses. No numerical arithmetic.
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
const norm=a=>{let d=a.reduce(gcd);if(a.find(x=>x!==0n)<0n)d=-d;return a.map(x=>x/d)};
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const adj=a=>[a[3],-a[1],-a[2],a[0]],det=a=>a[0]*a[3]-a[1]*a[2],key=a=>a.join(",");
const gs=[[1n,-3n,1n,1n],[303n,-2709n,673n,1173n],[-2913n,79443n,-1063n,10293n],[11n,-111n,1n,-1n]].flatMap(a=>[norm(a),norm(adj(a))]);
const L="AaBbCcDd";
const wm=w=>[...w].reduce((a,c)=>norm(mul(a,gs[L.indexOf(c)])),[1n,0n,0n,1n]);
const conj=(w,s)=>{let g=wm(w);return norm(mul(mul(g,wm(s)),adj(g)))};
const act=(m,v)=>norm([m[0]*v[0]+m[1]*v[1],m[2]*v[0]+m[3]*v[1]]);
const seeds=[{v:[9n,1n],u:[1n,1n],s:"AD"},{v:[87n,13n],u:[21n,71n],s:"Bc"}];
let ep=new Map(),pairs=new Set(),front=[],found=null,dup=0;
const add=(v,u,s,w,l)=>{let k=key(v),t=key(u),pk=k<t?k+"|"+t:t+"|"+k;if(pairs.has(pk)){dup++;return null}
  for(let [x,y] of [[k,t],[t,k]]){let old=ep.get(x);if(old&&old.y!==y){found={line:x,partner:y,old,seed:s,conjugator:w};return null}}
  pairs.add(pk);ep.set(k,{y:t,s,w});ep.set(t,{y:k,s,w});return{v,u,s,w,l};
};
for(let z of seeds){let a=add(z.v,z.u,z.s,"",-1);if(a)front.push(a)}
for(let d=1;d<=6&&!found;d++){let nf=[];for(let n of front){for(let j=0;j<8;j++){if(n.l>=0&&(j>>1)===(n.l>>1))continue;
  let v=act(gs[j],n.v),u=act(gs[j],n.u),z=add(v,u,n.s,L[j]+n.w,j);
  if(z)nf.push(z);if(found)break}if(found)break}front=nf;
  console.log({d,front:front.length,pairs:pairs.size,dup,found});
}
if(!found)throw Error("expected collision not found");
let a=conj(found.conjugator,found.seed),b=conj(found.old.w,found.old.s);
let u=norm(mul(mul(mul(a,b),adj(a)),adj(b)));
let v=found.line.split(",").map(BigInt),v1=found.partner.split(",").map(BigInt),v2=found.old.y.split(",").map(BigInt);
if(key(act(a,v))!==key(v)||key(act(b,v))!==key(v)||key(act(a,v1))!==key(v1)||key(act(b,v2))!==key(v2)||key(v1)===key(v2))throw Error("endpoint certificate failed");
let t=u[0]+u[3],d=t/2n;
if(t*t!==4n*det(u)||(!u[1]&&!u[2]&&u[0]===u[3]))throw Error("not a nontrivial projective parabolic");
console.log({found,a:a.map(String),b:b.map(String),projectiveCommutator:u.map(String),denominator:String(d),discriminant:String(t*t-4n*det(u))});
// Both a,b preserve a rational line, so their actual determinant-one
// commutator has eigenvalue +1 on that line and is u/d, not -u/d.
