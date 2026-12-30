
/* Additional necessary frontier constraints, applied to existing CNF object.
 * core2: at least two mixed crossings interior to both retained crossing cores.
 * rootMinimal: no eligible 3-edge removal with the root at an endpoint, in a minimal figure.
 */
function frontierExtra(M,C,core2Enabled=true,rootMinimalEnabled=true){
 const {p,q,m,c}=M,T=2147483647;let nv=C.nv,clauses=C.clauses, memo=new Map;
 const neg=x=>x===0?T:x===T?0:-x;
 function clause(a){let z=new Set;for(let x of a){if(x===T||z.has(neg(x)))return;if(x!==0)z.add(x)}clauses.push([...z])}
 function andg(a,b){if(a===0||b===0||a===neg(b))return 0;if(a===T)return b;if(b===T)return a;if(a===b)return a;let key=Math.min(a,b)+","+Math.max(a,b),u=memo.get(key);if(!u){u=++nv;memo.set(key,u);clause([-u,a]);clause([-u,b]);clause([u,neg(a),neg(b)])}return u}
 const org=(a,b)=>neg(andg(neg(a),neg(b))),or=a=>a.reduce(org,0),xor=(a,b)=>org(andg(a,neg(b)),andg(neg(a),b));
 let crossID=new Map(M.cross.map(([e,f],i)=>[e*m+f,i])),cid=(e,f)=>crossID.get(Math.min(e,f)*m+Math.max(e,f));
 function before(e,f,g){if(f===g)throw Error("same crossing");let a=cid(e,f),b=cid(e,g);if(a===undefined||b===undefined)throw Error("missing crossing");let v=M.orders[e].get(Math.min(a,b)*c+Math.max(a,b));if(!v)throw Error("comparison");return a<b?v:-v}
 if(core2Enabled){
   function inCore(e,f,lo,hi){let u=[],v=[];for(let g=lo;g<hi;g++)if(cid(e,g)!==undefined){u.push(before(e,g,f));v.push(before(e,f,g))}return andg(or(u),or(v))}
   let hits=[];for(let [e,f]of M.cross)if(e<p&&f>=p)hits.push(andg(inCore(e,f,0,p),inCore(f,e,p,m)));
   // At least two true (one alone would be a common edge cut obstruction).
   let one=0,two=0;for(let h of hits){two=org(two,andg(one,h));one=org(one,h)}clause([two])
 }
 if(rootMinimalEnabled){
  let ends=Array.from({length:m},(_,i)=>i<p?[i,(i+1)%p]:[i===p?0:i-1,i===m-1?0:i]);
  for(let[lo,hi]of [[0,p],[p,m]])for(let i of [lo,hi-3]){
   let k=i+2,u=ends[i][0],v=ends[k][1],F=[];
   for(let f=0;f<m;f++)if(f<i||f>k){let a=cid(i,f)===undefined?0:before(i,f,k),b=cid(k,f)===undefined?0:before(k,i,f);
    if(ends[f].includes(u)||ends[f].includes(v))F.push(a,b);else F.push(neg(xor(a,b)))}clause(F)
  }
 }
 C.nv=nv;return C
}
const core2=(M,C)=>frontierExtra(M,C,true,false);
module.exports={frontierExtra,core2};
if(require.main===module){let {model}=require("./interlacement_exact_model.js"),{fourStrandCNF,emitDIMACS}=require("./four_strand_compact_sat.js"),[mode,p,q,opt]=process.argv.slice(2),M=model(+p,+q),minimal=opt?.includes("minimal"),C=fourStrandCNF(M,minimal,true,false,6,false,0,true);frontierExtra(M,C,true,minimal);if(mode==="stats")console.log(JSON.stringify({nv:C.nv,clauses:C.clauses.length}));else if(mode==="dimacs")process.stdout.write(emitDIMACS(C));else throw Error("stats|dimacs p q [minimal]")}
