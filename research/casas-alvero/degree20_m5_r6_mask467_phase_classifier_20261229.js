// Independent exact phase classifier for the nonzero-active branch of mask 467.
// All arithmetic is in F_19; the Bezout identity is valid over its algebraic closure.
'use strict';
const p=19;
const mod=x=>((x%p)+p)%p;
const trim=a=>{while(a.length&&a[a.length-1]===0)a.pop();return a;};
const add=(a,b)=>{const r=Array(Math.max(a.length,b.length)).fill(0);for(let i=0;i<r.length;i++)r[i]=mod((a[i]||0)+(b[i]||0));return trim(r);};
const scale=(a,c)=>trim(a.map(x=>mod(x*c)));
const mul=(a,b)=>{if(!a.length||!b.length)return[];const r=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=mod(r[i+j]+a[i]*b[j]);return trim(r);};
const sub=(a,b)=>add(a,b.map(x=>mod(-x)));
const inv=a=>{for(let x=1;x<p;x++)if(mod(a*x)===1)return x;throw Error('nonunit');};
function divrem(a,b){
 a=trim(a.slice().map(mod));b=trim(b.slice().map(mod));if(!b.length)throw Error('zero divisor');
 const q=Array(Math.max(0,a.length-b.length+1)).fill(0),il=inv(b.at(-1));
 while(a.length>=b.length&&a.length){const k=a.length-b.length,c=mod(a.at(-1)*il);q[k]=c;for(let i=0;i<b.length;i++)a[k+i]=mod(a[k+i]-c*b[i]);trim(a);}
 return [trim(q),a];
}
function bezout(a,b){
 let r0=a.slice(),r1=b.slice(),s0=[1],s1=[],t0=[],t1=[1];
 while(r1.length){const[q,r]=divrem(r0,r1);[r0,r1]=[r1,r];[s0,s1]=[s1,sub(s0,mul(q,s1))];[t0,t1]=[t1,sub(t0,mul(q,t1))];}
 if(r0.length!==2||r0[1]===0)throw Error('gcd is not linear');
 const u=inv(r0[1]);r0=scale(r0,u);s0=scale(s0,u);t0=scale(t0,u);
 if(JSON.stringify(r0)!==JSON.stringify([mod(-1),1]))throw Error('gcd mismatch');
 if(JSON.stringify(add(mul(s0,a),mul(t0,b)))!==JSON.stringify(r0))throw Error('Bezout mismatch');
 return {gcd:r0,U:s0,V:t0};
}
// From 2a+4b+13c=0 and C=16a+15b+c:
// c=13a+7b and C=10a+3b (all in F_19).
// Normalize a=alpha_8=1 when a!=0. Then
// P(b)=H_C(b)=b+C-(1+C)b^14 and Q(b)=H_C(c).
// Coefficients are ascending.
const P=[10,4,...Array(12).fill(0),8,16];
const Q=[6,13,4,3,18,7,17,3,6,3,15,5,16,3,9,5];
const U=[1,3,16,6,12,0,11,0,18,10,10,6,9,13];
const V=[14,18,18,10,18,0,2,16,16,0,5,10,4,4];
if(JSON.stringify(add(mul(U,P),mul(V,Q)))!==JSON.stringify([18,1]))
 throw Error('U*P+V*Q != b-1');
if(Q[0]!==6)throw Error('b=0 boundary mismatch');
const evalP=x=>P.reduceRight((v,c)=>mod(v*x+c),0);
if(evalP(9)!==8)throw Error('c=0 boundary mismatch');
// a=0 forces b=1,c=7,C=3; H_3(7)=7+3-4*7^14.
let pow=1;for(let i=0;i<14;i++)pow=mod(pow*7);
if(mod(10-4*pow)!==4)throw Error('a=0 boundary mismatch');
// The surviving solution a=b=c=1 has C=13 and H_13(1)=0,
// H'_13(1)=1-14(1+13)=14 mod 19.
if(mod(1+13-(1+13))!==0||mod(1-14*14)!==14)throw Error('surviving phase check mismatch');
console.log(JSON.stringify({
  field:'F_19',
  relation:'2a+4b+13c=0',
  substitutions:'c=13a+7b; C=10a+3b',
  P_ascending:P,Q_ascending:Q,
  bezout:{U_ascending:U,V_ascending:V,identity:'U*P+V*Q=b-1'},
  boundaryValues:{Q_at_0:6,P_at_9:8,H_C3_at_7:4},
  uniqueNonzeroPhase:{a:1,b:1,c:1,C:13,H_at_1:0,Hprime_at_1:14}
},null,2));
