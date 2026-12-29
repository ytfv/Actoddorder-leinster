/* X1152 #4239 https://elliptic-rank.icarm.cloud/curve/4239
Acknowledgment to ICARM and NSF DMS 2425401. Formula also in x1152_sieve.py.
Run node agent_X1152_sections4239.cjs --sections > output.jsonl
or use --certificate | tail -1 > input.json then python certify_points.py input.json
No descent. No assumption of specialization injectivity.
Enumerate quartic X by its first five values over F_p and sextic Z by
seven values up to sign. Lift with the 13 by 12 Jacobian, dropping
singular and obstructed solutions. Reconstruction only accepted when
Z^2=4X^3+A X^2+B X+C at 13 integers, hence identically by degree.
Indices are zero-based. Rows are prime and root of this completed cubic.
At a root use its derivative for the Kummer character. A denominator
divisible by p reduces to infinity. Echelon pivot columns give independent
points since reduction orders have gcd one (good odd primes). Thus also
independent over Q(T). The remaining sections are not claimed independent.
Minimal absolute discriminant from standard Weierstrass changes, with
unresolved large common factors skipped. Among 64 smallest choose most
integral X on original model for line search. No predictive rank guarantee.
Compare log(Np/p) on common good primes 5..3001 only. No rank jump found.
Recorded output:
{"sectionCount":225,"pool":3701,"best":{"t":"-35114","s":"31031","D":"937820827336295562388572545557042607812231334351975238705072813780309285107167051947793268552898856854184134243824659448708620250342194087919078400000000","n":137},"candidate":{"t":"-35114","s":"31031","a":["1508743900240828","-662972769106013107297925832960","-274226266017176150207182109136857011900800000","93951948584628760404817641397368589601324263515617034240000","0"],"delta":"-344805195854248829206205551078773678039003757540221393991881872330252455031023236471535415528871963790021129885026558301628261683659076400753959003031061301323012400742400000000","integral":137,"orders":[[11,18],[19,25]],"rows":[[11,7],[47,1],[47,13],[53,38],[59,6],[59,8],[61,1],[61,11],[67,11],[67,24],[73,31],[73,59],[79,50],[83,30],[83,46],[97,11],[97,41]],"indices":[0,1,2,3,4,5,6,7,8,9,10,13,14,17,18,21,38],"score":10.238363137367163},"control":{"t":"-2868768","s":"362209","a":["4704301551421308640","-5395103755441287413924594783621847900","-5046935150341081895461761127585314219924292947243513600","4549729562723076496054156636779471176726944394894044833105860048202585600","0"],"delta":"5768119879315909043083515563684986165404820940785930206959634868743316093162925840762182440286328332205448946307615200292637646820018181311129018767385171475753914020595848904146818335909066575317648617769025929216000000","integral":120,"orders":[[7,13],[19,27]],"rows":[[29,0],[29,19],[47,43],[61,2],[61,40],[67,10],[67,18],[71,25],[71,47],[83,9],[97,11],[101,56],[107,65],[113,35],[113,90],[137,31],[157,120]],"indices":[0,1,2,3,4,5,6,7,8,9,10,13,14,17,18,21,38],"score":13.164751928739857},"common":414,"trials":140425,"hits":[]}
Candidate input for certify_points.py:
{"a_invariants":["1508743900240828","-662972769106013107297925832960","-274226266017176150207182109136857011900800000","93951948584628760404817641397368589601324263515617034240000","0"],"x_coordinates":["176299310290019215050468259200/1","231364955264137266781743152640/1","-115497723633103733223961033536/1","7240100813728891239234548486400/49","269364864031324507220692766688/1","536552939208528946096412383125/1","428489319294930009619044496000/9","297051181470532214365862320000/9","-151732270911227077801734262272/1","-3801342056521950673504770220320/121","101108121212723504849576987520/1","651627902232779413017569519520000/2809","146651578675366353482462912000/1","961718918579349747931920944859840/3481","220574792546519000964137093888/1","240459908749291339119396000000/1","2519779688859807772671296562560/1"]}
Independent section interpolation data in pivot order:
[[[["84673961280","1"],["-78056620000","1"],["565174532160","1"],["3513788446056","1"],["10910859292256","1"]],[["25854320274035712","1"],["-24435310331240000","1"],["-995052025094400","1"],["-1521493896874611408","1"],["-10692466009075558400","1"],["-41436969374688738048","1"],["-119480347117444809600","1"]]],[[["3112189381536","49"],["-10639796334795","196"],["18275205974880","49"],["592482303817965","196"],["10732247223456","1"]],[["-4027820267887714944","343"],["29105141850175709305","1372"],["-63150177102484391040","343"],["-2304823165695858399075","1372"],["-10476779989203756800","1"],["-66338016855738667594071","1372"],["-58390824046542988141440","343"]]],[[["171016157248","9"],["-208152712544","9"],["355356333440","1"],["20539910914600","9"],["66958746404704","9"]],[["-227096278694838272","27"],["-199296503567886400","27"],["-211529729484003840","1"],["-119117057218434506000","27"],["-741472149177629900800","27"],["-105323077707205645056","1"],["-8315420617264896548480","27"]]],[[["2340828575808","49"],["8676876609375","49"],["1986953502720","1"],["360801257412915","49"],["914216365475424","49"]],[["-1474783273555679232","343"],["-67994060507206475000","343"],["-4419863257736110080","1"],["-8600588132228007636600","343"],["-28658765817782564372480","343"],["-206222855499834096264","1"],["-142711599541684666982400","343"]]],[[["874475894976","25"],["7942662784","1"],["-5966185025376","25"],["-53001601495416","25"],["-8045167569824","1"]],[["-584725225108004352","125"],["-9800144152242560","1"],["7952883692521832064","125"],["-186155455360841806896","125"],["-16582451153481973760","1"],["-10290251128364138175552","125"],["-282504999139468754688","1"]]],[[["14959555692","1"],["-230850000","1"],["438936068445","1"],["3439067363235","1"],["13145175918336","1"]],[["8963328944311776","1"],["-1562687350900000","1"],["44979607175873370","1"],["-1306503797434302600","1"],["-25262374437349920640","1"],["-157821751120402008864","1"],["-621950725778017052250","1"]]],[[["23753095424","1"],["-145127300000","9"],["1227339473920","9"],["838689326244","1"],["23421919606624","9"]],[["-7494022031630592","1"],["-9251231961800000","27"],["-12056267690005073920","27"],["-8546105246595834456","1"],["-1454292379802846904320","27"],["-5725499452596839086864","27"],["-636935562242423808000","1"]]],[[["167956447872","1"],["-982124900000","9"],["11658942561280","9"],["8235548891460","1"],["237543157497184","9"]],[["-105168019542123264","1"],["30985130142200000","27"],["52745277975613296640","27"],["31811051905082980200","1"],["5004335999048223918080","27"],["18763630236847296353392","27"],["2018330818266561984000","1"]]],[[["187858960032","1"],["17749943168","1"],["387857756160","1"],["3449986109640","1"],["12519827166176","1"]],[["128552132497782144","1"],["17750535604926592","1"],["159347685495398400","1"],["-1333887985466038800","1"],["-19931526180873781760","1"],["-102255541039479332736","1"],["-350330589189966839808","1"]]],[[["3687626534208","121"],["111204766999440","121"],["1115179838538528","121"],["36189985628160","1"],["11842094764942176","121"]],[["7785084711238493184","1331"],["2503203439895116942880","1331"],["71311065506870407542912","1331"],["407216376097306272000","1"],["2390684374153540592691200","1331"],["5829703421361023100864","1"],["20638082772467078853980160","1331"]]],[[["58060097088","1"],["-33720596160","1"],["597530928960","1"],["3311596963800","1"],["10073482099296","1"]],[["-8712511726731264","1"],["13271679896250880","1"],["-128697661095494400","1"],["1125772491027538800","1"],["11571611613064222720","1"],["51412135112340769536","1"],["161281761446110919040","1"]]],[[["207199086050880","2809"],["-263981444685625","2809"],["1672126378094592","2809"],["9930966690664635","2809"],["29957117383401824","2809"]],[["2705470426892293994496","148877"],["-3128599870275280570000","148877"],["18318303008635659853824","148877"],["237319459926072475736400","148877"],["1556535207799122496225280","148877"],["6662164290955426780447536","148877"],["21530144429363235174912000","148877"]]],[[["840408027712","9"],["-864414137480","9"],["579019432320","1"],["33597093874036","9"],["104639126641504","9"]],[["877945994346985472","27"],["-540159182207250320","27"],["-78045095331141120","1"],["-64470042800779999768","27"],["-366395689316776448000","27"],["-46085384780791032864","1"],["-3218119547891253452800","27"]]],[[["101101921848384","3481"],["86193122883880","3481"],["-640838449961280","3481"],["-7263291185641260","3481"],["-28615290755869664","3481"]],[["1277846330116533829632","205379"],["4837635400574297548240","205379"],["-66960599112643648538880","205379"],["-506930643725975179464600","205379"],["-1093703328167004287532800","205379"],["510877989808029903483072","205379"],["11227519866707616930232320","205379"]]],[[["61902103200","1"],["613862959688","1"],["6767040573440","1"],["26373471120360","1"],["70307846049056","1"]],[["10814306955426432","1"],["-1058051253012223952","1"],["-33151877036630876160","1"],["-246389227793687336400","1"],["-1056925051176970976000","1"],["-3348500919411648639408","1"],["-8729612041149673270272","1"]]],[[["45559390272","1"],["149260750975","1"],["1694953451520","1"],["6391048610835","1"],["16517194071136","1"]],[["-3783483029182464","1"],["-160042396706912800","1"],["-3306688426656276480","1"],["-18091237567129675200","1"],["-59185268833685463040","1"],["-144934136733634555104","1"],["-292446243772558848000","1"]]],[[["12732417888","1"],["4556656880","1"],["702127756160","1"],["8101505412000","1"],["35422285258976","1"]],[["-9160192181828736","1"],["-6950650883731360","1"],["364504648784601600","1"],["30748031429787302400","1"],["327203124705516899840","1"],["1731632811032683990464","1"],["6318693159935233351680","1"]]]]
*/
function model(t,s=1n){
let L=466548n*t*t-828066n*t*s+32416n*s*s
let P=-478380n*t*t-1076788n*t*s+103008n*s*s
let Q=82612n*t*t-180205n*t*s+81622n*s*s
let D=-26666192028n*t**4n-91335649060n*t**3n*s+11566653808n*t*t*s*s+239872553168n*t*s**3n-53374213248n*s**4n
let E=-47423161625n*t**4n+118525002574n*t**3n*s-104259187849n*t*t*s*s+76235905664n*t*s**3n-24372268764n*s**4n
let B=P*E+Q*D+P*Q*(L-P-Q)
return [L,D+E,B,D*E,0n]}
function cubic(t,x){let [a,b,c,d]=model(t);return (a*x+c)**2n+4n*x*(x*x+b*x+d)}
function recover(p){
const mod=x=>(x%p+p)%p
let roots=Array.from({length:p},(_,i)=>Array.from({length:p},(_,j)=>j).filter(j=>j*j%p===i))
let tab=roots.map((_,i)=>roots.map((_,j)=>roots[mod(Number(cubic(BigInt(i),BigInt(j))%BigInt(p)))]))
function interp(n){
 return Array.from({length:p},(_,i)=>Array.from({length:n},(_,j)=>{
 let v=1
 for(let k=0;k<n;k++)if(k!==j)v=mod(v*(i-k)*roots.findIndex((_,h)=>mod(h*(j-k))===1))
 return v}))
}
let I=interp(5),J=interp(7),sol=[]
function dot(a,b){let v=0;for(let i=0;i<a.length;i++)v+=a[i]*b[i];return mod(v)}
function walk(x){
 if(x.length<5){for(let j=0;j<p;j++)if(tab[x.length][j].length)walk([...x,j]);return}
 for(let i=5;i<p;i++){let j=dot(I[i],x);if(!tab[i][j].length)return;x.push(j)}
 function check(y){
 if(y.length<7){for(let h of tab[y.length][x[y.length]]){check([...y,h]);if(h&&!y.some(Boolean))break}return}
 for(let i=7;i<p;i++){let v=dot(J[i],y);if(!tab[i][x[i]].includes(v))return}
 sol.push([x.slice(0,5),y])
 }
 check([])
}
walk([])
const P=BigInt(p),nodes=Array.from({length:13},(_,i)=>BigInt(i))
function weights(n){return nodes.map(i=>nodes.slice(0,n).map(j=>{
 let a=1n,b=1n;for(let k of nodes.slice(0,n))if(k!==j){a*=i-k;b*=j-k}return a/b
}))}
let U=weights(5),V=weights(7)
function val(w,v){return w.reduce((s,a,i)=>s+a*v[i],0n)}
function rat(x,m){
 let a=m,b=(x%m+m)%m,u=0n,v=1n
 while(2n*b*b>m){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
 return v<0n?[-b,-v]:[b,v]
}
function lift([xx,yy]){
 let x=xx.map(BigInt),y=yy.map(BigInt)
 let mat=nodes.map((t,i)=>{
 let [a,b,c,d]=model(t),z=val(U[i],x),h=val(V[i],y)
 let g=2n*a*(a*z+c)+4n*(3n*z*z+2n*b*z+d)
 return [...U[i].map(w=>w*g),...V[i].map(w=>-2n*h*w),...nodes.map(k=>BigInt(k===t))].map(w=>mod(Number(w%P)))
 })
 for(let j=0;j<12;j++){
 let k=mat.findIndex((r,i)=>i>=j&&r[j]);if(k<0)return
 ;[mat[j],mat[k]]=[mat[k],mat[j]]
 let inv=roots.findIndex((_,h)=>mod(h*mat[j][j])===1)
 mat[j]=mat[j].map(w=>mod(w*inv))
 mat=mat.map((r,i)=>i===j?r:r.map((w,l)=>mod(w-r[j]*mat[j][l])))
 }
 let m=P
 for(let l=1;l<45;l++){
 let b=nodes.map((t,i)=>mod(Number(((val(V[i],y)**2n-cubic(t,val(U[i],x)))/m)%P)))
 let z=mat.map(r=>BigInt(dot(r.slice(12),b)))
 if(z[12])return
 x=x.map((w,i)=>w+m*z[i]);y=y.map((w,i)=>w+m*z[i+5]);m*=P
 }
 let rx=x.map(w=>rat(w,m)),ry=y.map(w=>rat(w,m))
 let d=[...rx,...ry].reduce((a,[,b])=>a*b,1n)
 let X=rx.map(([a,b])=>a*d/b),Y=ry.map(([a,b])=>a*d/b)
 if(nodes.every((t,i)=>{
 let [a,b,c,e]=model(t),w=val(U[i],X),h=val(V[i],Y)
 return d*h*h===d*(a*w+c*d)**2n+4n*w*(w*w+b*w*d+e*d*d)
 }))return [rx,ry]
}
let sections=sol.map(lift).filter(Boolean)
return sections}
let sections=[...new Map([37,41,43,29].flatMap(recover).map(q=>[JSON.stringify(q[0],(_,v)=>StringIfBig(v)),q])).values()]
function StringIfBig(v){return typeof v==="bigint"?String(v):v}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function frac(a,b){let g=gcd(a,b);return [a/g,b/g]}
function spec(v,t,s){
 let n=v.length,h=0n,d=1n
 for(let i=0;i<n;i++){
 let [a,b]=v[i].map(BigInt)
 for(let j=0;j<n;j++)if(i!==j){a*=t-BigInt(j)*s;b*=BigInt(i-j)}
 if(b<0n){a=-a;b=-b}
 ;[h,d]=frac(h*b+a*d,d*b)
 }
 return [h,d]
}
function data(t,s){
 let a=model(t,s),[l,b,c,d]=a,A=l*l+4n*b,B=2n*l*c+4n*d,C=c*c
 let delta=(A*A*B*B-16n*B**3n-4n*A**3n*C-432n*C*C+72n*A*B*C)/16n
 return {a,A,B,C,delta}
}
let primes=[]
for(let p=5;p<=3001;p+=2)if(!primes.some(q=>p%q===0)&&p%3)primes.push(p)
function analyze(t,s){
 let {a,A,B,C,delta}=data(t,s)
 let points=sections.map(([x,y])=>{
 let [u,v]=spec(x,t,s),[w,h]=spec(y,t,s)
 if(w*w*v**3n!==h*h*(4n*u**3n+A*u*u*v+B*u*v*v+C*v**3n))throw Error('point')
 return [[u,v],frac(w*v-h*(a[0]*u+a[2]*v),2n*h*v)]
 })
 let basis=[],orders=[],g=0n,counts=[],rows=[]
 for(let p of primes){
 let P=BigInt(p)
 if(delta%P===0n){counts.push(0);continue}
 let [b,c,d]=[A,B,C].map(z=>Number((z%P+P)%P))
 let leg=new Int8Array(p).fill(-1);for(let j=1;j<p;j++)leg[j*j%p]=1;leg[0]=0
 let N=p+1
 for(let j=0;j<p;j++){
 let f=(((4*j+b)*j+c)*j+d)%p;N+=leg[f]
 if(f||p>401)continue
 let r=0n
 points.forEach(([[u,v]],i)=>{
 let z=(u-BigInt(j)*v)*v%P
 if(!z&&v%P)z=BigInt((12*j*j+2*b*j+c)%p)
 if(leg[Number((z+P)%P)]===-1)r|=1n<<BigInt(i)
 })
 for(let i=0;r;i++)if((r>>BigInt(i))&1n){
 if(basis[i])r^=basis[i]
 else{basis[i]=r;rows.push([p,j]);break}
 }
 }
 counts.push(N)
 if(g!==gcd(g,BigInt(N))){g=gcd(g,BigInt(N));orders.push([p,N])}
 }
 return {t,s,a,delta,integral:points.filter(q=>q[0][1]===1n).length,orders,rows,indices:basis.flatMap((r,i)=>[i]),counts}
}
// Minimize by integral changes at 2 and 3, then c4,c6 criterion for p>=5.
function minimal(t,s){
 let {a,A,B,C,delta}=data(t,s)
 if(!delta)return
 for(let p of [2n,3n]){
 outer:while(delta%p**12n===0n){
 let [l,b,c,d,e]=a
 for(let h=0n;h<p;h++)for(let r=0n;r<p*p;r++)for(let k=0n;k<p**3n;k++){
 let z=[l+2n*h,b-h*l+3n*r-h*h,c+r*l+2n*k,d-h*c+2n*r*b-(k+r*h)*l+3n*r*r-2n*h*k,e+r*d+r*r*b+r**3n-k*c-r*k*l-k*k]
 let w=[p,p*p,p**3n,p**4n,p**6n]
 if(z.every((v,i)=>v%w[i]===0n)){a=z.map((v,i)=>v/w[i]);delta/=p**12n;continue outer}
 }
 break
 }
 }
 let g=gcd(A*A-12n*B,-(A**3n)+18n*A*B-216n*C)
 for(let p of [2n,3n])while(g%p===0n)g/=p
 for(let p=5n;p**4n<=g;p+=2n){
 if(p>1000n)return
 if(g%p)continue
 let c=A*A-12n*B,d=-(A**3n)+18n*A*B-216n*C
 while(c%p**4n===0n&&d%p**6n===0n){delta/=p**12n;c/=p**4n;d/=p**6n}
 while(g%p===0n)g/=p
 }
 return delta<0n?-delta:delta
}
let pool=[]
for(let j=0n;j<6000n;j++){
 let t=-30101n-j,s=31013n+j%37n
 if(gcd(t,s)!==1n)continue
 let D=minimal(t,s)
 if(D)pool.push({t,s,D})
}
pool.sort((a,b)=>a.D<b.D?-1:a.D>b.D?1:0)
let shortlist=pool.slice(0,64)
for(let q of shortlist)q.n=sections.filter(([x])=>spec(x,q.t,q.s)[1]===1n).length
shortlist.sort((a,b)=>b.n-a.n)
let best=shortlist[0],candidate=analyze(best.t,best.s),control=analyze(-2868768n,362209n)
let common=0
for(let q of [candidate,control])q.score=0
primes.forEach((p,i)=>{
 if(candidate.counts[i]&&control.counts[i]){
 common++
 for(let q of [candidate,control])q.score+=Math.log(q.counts[i]/p)
 }
})
for(let q of [candidate,control])delete q.counts
// Completed-square line Z=Z0+m(X-X0). Test residual quadratic.
function sqrt(n){
 if(n<0n)return
 if(n<2n)return n
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2))
 while(true){let y=(x+n/x)/2n;if(y>=x)return x*x===n?x:undefined;x=y}
}
let trials=0,hits=[]
{
 let {t,s}=best,{A,B}=data(t,s)
 for(let [X,Y] of sections){
 let [x,v]=spec(X,t,s),[y,h]=spec(Y,t,s)
 if(v!==1n||h!==1n||!y)continue
 let g=12n*x*x+2n*A*x+B
 for(let j=-512n;j<=512n;j++){
 let m=g/(2n*y)+j,b=12n*x+A-m*m,c=g-2n*y*m
 trials++
 let z=sqrt(b*b-16n*c)
 if(z!==undefined)hits.push([x,m,z])
 }
 }
}
const encode=v=>JSON.stringify(v,(_,z)=>typeof z==='bigint'?String(z):z)
let result={sectionCount:sections.length,pool:pool.length,best,candidate,control,common,trials,hits}
console.log(encode(result))
// --sections emits pairs of arrays of rational [numerator,denominator]
// values at T=0,...,4 for x, T=0,...,6 for Z=2y+Lx+B.
if(typeof process!=='undefined'&&process.argv.includes('--sections'))console.log(encode(sections))
if(typeof process!=='undefined'&&process.argv.includes('--certificate')){
 let {t,s,a,indices}=candidate
 console.log(encode({a_invariants:a,x_coordinates:indices.map(i=>spec(sections[i][0],t,s).join('/'))}))
}
