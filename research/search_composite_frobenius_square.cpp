#include <bits/stdc++.h>
using namespace std;using u64=uint64_t;using u128=__uint128_t;
static string s128(u128 x){if(!x)return "0";string s;while(x){s.push_back('0'+x%10);x/=10;}reverse(s.begin(),s.end());return s;}
static u64 sigma_u64(u64 n){u64 x=n,res=1;for(u64 p=2;p*p<=x;++p)if(x%p==0){u64 term=1,pw=1;while(x%p==0){x/=p;pw*=p;term+=pw;}res*=term;}if(x>1)res*=1+x;return res;}
int main(int argc,char**argv){const u64 K=argc>1?stoull(argv[1]):10'000'000;const u64 PMAX=argc>2?stoull(argv[2]):1'000'000;const u64 MMAX=argc>3?stoull(argv[3]):1000;
 vector<uint32_t>spf(K+1);iota(spf.begin(),spf.end(),0);for(u64 p=2;p*p<=K;++p)if(spf[p]==p)for(u64 j=p*p;j<=K;j+=p)if(spf[j]==j)spf[j]=p;
 vector<bool>prime(PMAX+1,true);prime[0]=prime[1]=false;for(u64 p=2;p*p<=PMAX;++p)if(prime[p])for(u64 j=p*p;j<=PMAX;j+=p)prime[j]=false;
 vector<u64>ms;for(u64 a=3;a*a<=MMAX;a+=2)ms.push_back(a*a);
 u64 integral=0,hits=0;
 for(u64 m:ms){u64 sm=sigma_u64(m);for(u64 k=1;k<=K;k+=2){if(gcd(k,m)!=1)continue;u64 x=k;u128 sk=1;while(x>1){u64 p=spf[x];int e=0;do{x/=p;++e;}while(x%p==0);u128 pe=1;for(int j=0;j<2*e+1;++j)pe*=p;sk*=(pe-1)/(p-1);}u128 n=(u128)k*k;u128 den=2*m*n-(u128)sm*sk;if(den==0||den>sk||sk%den)continue;u128 pw=sk/den;if(pw<2||pw>PMAX)continue;u64 p=(u64)pw;if(!prime[p]||p<=m||(p-1)%m!=0||k%p==0)continue;++integral;++hits;cout<<"HIT m="<<m<<" sigma_m="<<sm<<" p="<<p<<" k="<<k<<" n="<<s128(n)<<" sigma_n="<<s128(sk)<<"\n";}}
 cerr<<"m_square_count="<<ms.size()<<" m_max="<<MMAX<<" p_max="<<PMAX<<" k_max="<<K<<" integral_hits="<<integral<<" valid_hits="<<hits<<"\n";
}
