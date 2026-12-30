// Abstract amalgam Γ=D∞ *_{<d^3>=<ar>} (C2*C3). Run node ... 21.
function abstractCosets(n){
  // E letters a=0, r=1, r^-1=2. D normalized [m,e] = d^m b^e.
  const eCache=new Map();
  function eMul(w,z){let out=w.split("");for(const c of z){let p=out.at(-1);if(p===undefined||p==="0"&&c!=="0"||p!=="0"&&c==="0"){out.push(c);continue}out.pop();if(p!=="0"){let k=(Number(p)+Number(c))%3;if(k)out.push(String(k));}}return out.join("")}
  function tWord(k){return k>=0?"01".repeat(k):"20".repeat(-k)}
  function eNormal(w){let o=eCache.get(w);if(o)return o;let best=w,kbest=0,L=w.length;for(let k=-L-1;k<=L+1;k++){let v=eMul(w,tWord(k));if(v.length<best.length||v.length===best.length&&v<best){best=v;kbest=k}}o=[best,-kbest];eCache.set(w,o);return o}
  function dMul(x,y){return [x[0]+(x[1]?-1:1)*y[0],x[1]^y[1]]}
  function dNorm([m,e]){let r=((m%3)+3)%3;return [[r,e],(m-r)/3*(e?-1:1)]}
  function eqId(s){return s[0]==="E"?s[1]==="":s[1][0]===0&&s[1][1]===0}
  function mul(s,t){return s[0]==="E"?["E",eMul(s[1],t[1])]:["D",dMul(s[1],t[1])]}
  function norm(s){let [v,k]=s[0]==="E"?eNormal(s[1]):dNorm(s[1]);return [[s[0],v],k]}
  function edge(k,type){return type==="E"?["E",tWord(k)]:["D",[3*k,0]]}
  // A list of reduced transversal syllables ending in E represents a right coset by D.
  function prepend(s,tail){if(eqId(s))return tail;if(tail.length===0&&s[0]==="D")return tail;
    if(tail.length&&tail[0][0]===s[0]){s=mul(s,tail[0]);tail=tail.slice(1);}
    let [r,k]=norm(s);if(k&&tail.length)tail=prepend(edge(k,tail[0][0]),tail);
    if(eqId(r))return tail;if(!tail.length&&r[0]==="D")return tail;
    if(tail.length&&tail[0][0]===r[0])return prepend(r,tail);
    return [r,...tail];
  }
  // d=b c, so c=b d=d^-1 b.
  const gens=[["E","0"],["D",[0,1]],["D",[-1,1]]];
  function key(t){return t.map(s=>s[0]==="E"?"E"+s[1]:"D"+s[1].join("")).join("|")}
  function parse(x){return x?x.split("|").map(s=>s[0]==="E"?["E",s.slice(1)]:["D",[Number(s[1]),Number(s[2])]]):[]}
  let front=[""],seen=new Set([""]),hist=[1];
  for(let d=1;d<=n;d++){let next=[];for(const s of front){const x=parse(s);for(const g of gens){let w=prepend(g,x),k=key(w);if(!seen.has(k)){seen.add(k);next.push(k)}}}hist.push(next.length);front=next}
  return {hist,total:seen.size,cache:eCache.size};
}
console.log(JSON.stringify(abstractCosets(Number(process.argv[2]||21)),null,2));
