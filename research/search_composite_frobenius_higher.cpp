#include <bits/stdc++.h>
using namespace std;using u64=uint64_t;using u128=__uint128_t;
static string s128(u128 x){if(!x)return "0";string s;while(x){s.push_back('0'+x%10);x/=10;}reverse(s.begin(),s.end());return s;}
static u64 sigma_u64(u64 n){u64 x=n,res=1;for(u64 p=2;p*p<=x;++p)if(x%p==0){u64 term=1,pw=1;while(x%p==0){x/=p;pw*=p;term+=pw;}res*=term;}if(x>1)res*=1+x;return res;}
int main(int argc,char**argv){constexpr u64 N=100'000'000'000'000ULL,K=10'000'000;const u64 MMAX=argc>1?stoull(argv[1]):1000;const u64 PMAX=argc>2?stoull(argv[2]):2000;
 vector<uint32_t>spf(K+1);iota(spf.begin(),spf.end(),0);for(u64 p=2;p*p<=K;++p)if(spf[p]==p)for(u64 j=p*p;j<=K;j+=p)if(spf[j]==j)spf[j]=p;
 vector<bool>isPrime(PMAX+1,true);isPrime[0]=isPrime[1]=false;for(u64 p=2;p*p<=PMAX;++p)if(isPrime[p])for(u64 j=p*p;j<=PMAX;j+=p)isPrime[j]=false;
 struct M{u64 m,sm;};vector<M>ms;for(u64 m=3;m<=MMAX;m+=2){u64 sm=sigma_u64(m);if(sm%2==0){u64 a=sqrt((long double)m);if(a*a!=m)ms.push_back({m,sm});}}
 u64 tested=0,checks=0,hits=0;
 for(u64 r=3;r<=158;++r){if(!isPrime[r])continue;for(u64 e=5;;e+=4){u128 rp=1;for(u64 j=0;j<e;++j)rp*=r;if(rp>N)break;u128 sr=1,term=1;for(u64 j=1;j<=e;++j){term*=r;sr+=term;}u64 kmax=(u64)sqrt((long double)(N/rp));while((u128)(kmax+1)*(kmax+1)*rp<=N)++kmax;while((u128)kmax*kmax*rp>N)--kmax;
 for(u64 k=1;k<=kmax;k+=2){if(k%r==0)continue;u64 x=k;u128 sk=1;while(x>1){u64 q=spf[x];int a=0;do{x/=q;++a;}while(x%q==0);u128 qp=1;for(int j=0;j<2*a+1;++j)qp*=q;sk*=(qp-1)/(q-1);}u128 n=rp*k*k,sig=sr*sk;++tested;
 for(auto z:ms){if(gcd(r,z.m)!=1||gcd(k,z.m)!=1)continue;++checks;u128 den=2*z.m*n-(u128)z.sm*sig;if(den==0||den>sig||sig%den)continue;u128 pw=sig/den;if(pw<2||pw>PMAX)continue;u64 p=(u64)pw;if(!isPrime[p]||(p-1)%z.m!=0||p==r||k%p==0)continue;++hits;cout<<"HIT m="<<z.m<<" sigma_m="<<z.sm<<" p="<<p<<" r="<<r<<" e="<<e<<" k="<<k<<" n="<<s128(n)<<" sigma_n="<<s128(sig)<<"\n";}
 }
 }}
 cerr<<"m_max="<<MMAX<<" p_max="<<PMAX<<" n_max="<<N<<" tested_r_e_k="<<tested<<" parameter_checks="<<checks<<" hits="<<hits<<"\n";
}
