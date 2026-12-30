// Independent exact witnesses for finite-tree impropriety and unipotent
// elimination of the smallest-support STAR candidate. Run node this file.
const {Q,m,tr,det,inv,I,fmt,pkey,isCentral,conj,Aa:A,B,C,D,add,mul,div}=require("./springer-1979-star-torsion-folding.js");
const letters=[A,inv(A),B,inv(B),C,inv(C),D,inv(D)];
function word(w){return [...w].reduce((g,i)=>m(g,letters[Number(i)]),I)}
const P=[Q(3),Q(0),Q(5),Q(12)];
const w="1753",v="5306246060353425342171753603524352421717537124";
const W=word(w),V=word(v);
const WI=conj(P,W),VI=conj(P,V);
if(fmt(tr(W))!=="0/1"||fmt(tr(V))!=="0/1"||pkey(W)===pkey(V)||[...WI,...VI].some(q=>q[1]!==1n))throw Error("compact stabilizer witness failed");
const h=m(A,D),g1=[D,A,inv(D),A,inv(D),A].reduce(m,I),g2=[B,inv(A),inv(D),inv(A),inv(B),A].reduce(m,I);
const X=m(m(g1,h),inv(g1)),Y=m(m(g2,h),inv(g2)),Z=m(m(m(X,Y),inv(X)),inv(Y));
const eigenvector=[Q(236391),Q(781)];
function eigen(g){return [add(mul(g[0],eigenvector[0]),mul(g[1],eigenvector[1])),add(mul(g[2],eigenvector[0]),mul(g[3],eigenvector[1]))].map((x,i)=>fmt(div(x,eigenvector[i])))}
if(eigen(X).join(",")!=="-1/5,-1/5"||eigen(Y).join(",")!=="-5/1,-5/1"||fmt(det(Z))!=="1/1"||fmt(tr(Z))!=="2/1"||isCentral(Z))throw Error("unipotent witness failed");
console.log(JSON.stringify({compact:{words:[w,v],lattice:P.map(fmt),involutions:[WI.map(fmt),VI.map(fmt)],productTrace:fmt(tr(m(W,V)))},unipotent:{h:h.map(fmt),X:X.map(fmt),Y:Y.map(fmt),eigenvalues:[eigen(X),eigen(Y)],commutator:Z.map(fmt),trace:fmt(tr(Z)),det:fmt(det(Z))}},null,2));
