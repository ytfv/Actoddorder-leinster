#include <bits/stdc++.h>
using namespace std;using u64=uint64_t;using u128=__uint128_t;
static u64 mulmod(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static bool isPrime64(u64 n){if(n<2)return false;for(u64 p:{2ULL,3ULL,5ULL,7ULL,11ULL,13ULL,17ULL,19ULL,23ULL,29ULL,31ULL,37ULL})if(n%p==0)return n==p;u64 d=n-1,s=0;while(!(d&1)){d>>=1;++s;}for(u64 a:{2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}){if(a%n==0)continue;u64 x=powmod(a%n,d,n);if(x==1||x==n-1)continue;bool comp=true;for(u64 j=1;j<s;++j){x=mulmod(x,x,n);if(x==n-1){comp=false;break;}}if(comp)return false;}return true;}
static string s128(u128 x){if(!x)return "0";string s;while(x){s.push_back('0'+x%10);x/=10;}reverse(s.begin(),s.end());return s;}
static u64 sigma_u64(u64 n){u64 x=n,res=1;for(u64 p=2;p*p<=x;++p)if(x%p==0){u64 term=1,pw=1;while(x%p==0){x/=p;pw*=p;term+=pw;}res*=term;}if(x>1)res*=1+x;return res;}
int main(int argc,char**argv){const u64 K=argc>1?stoull(argv[1]):1'000'000;const u64 PMAX=argc>2?stoull(argv[2]):2000;const u64 MMAX=argc>3?stoull(argv[3]):1000;
 vector<uint32_t>spf(K+1);iota(spf.begin(),spf.end(),0);for(u64 p=2;p*p<=K;++p)if(spf[p]==p)for(u64 j=p*p;j<=K;j+=p)if(spf[j]==j)spf[j]=p;
 vector<bool>prime(PMAX+1,true);prime[0]=prime[1]=false;for(u64 p=2;p*p<=PMAX;++p)if(prime[p])for(u64 j=p*p;j<=PMAX;j+=p)prime[j]=false;
 struct Pair{u64 m,p,sm,C;};vector<Pair>pairs;
 for(u64 m=3;m<=MMAX;m+=2){u64 sm=sigma_u64(m);if(sm%2==1)continue;for(u64 p=3;p<=PMAX;++p)if(prime[p]&&(p-1)%m==0)pairs.push_back({m,p,sm,1+p*sm});}
 u64 checked=0,integral=0,hits=0;
 for(u64 k=1;k<=K;k+=2){u64 x=k;u128 sig=1;while(x>1){u64 p=spf[x];int e=0;do{x/=p;++e;}while(x%p==0);u128 pe=1;for(int j=0;j<2*e+1;++j)pe*=p;sig*=(pe-1)/(p-1);}u128 u=(u128)k*k;
  for(auto z:pairs){if(gcd(k,z.m)!=1||k%z.p==0)continue;++checked;u128 den=2*z.p*z.m*u-(u128)z.C*sig;if(den==0||den>z.C*sig||(u128)z.C*sig%den)continue;u128 rw=(u128)z.C*sig/den;if(rw<=1||rw>numeric_limits<u64>::max())continue;++integral;u64 r=(u64)rw;cout<<"INTEGER m="<<z.m<<" p="<<z.p<<" r="<<r<<" k="<<k<<"\n";if(r%4!=1||r==z.p||gcd(r,z.m)!=1||k%r==0||!isPrime64(r))continue;++hits;cout<<"HIT m="<<z.m<<" p="<<z.p<<" sigma_m="<<z.sm<<" r="<<r<<" k="<<k<<" u="<<s128(u)<<" sigma_u="<<s128(sig)<<"\n";}
 }
 cerr<<"m_max="<<MMAX<<" p_max="<<PMAX<<" k_max="<<K<<" parameter_pairs="<<pairs.size()<<" checks="<<checked<<" integral="<<integral<<" hits="<<hits<<"\n";
}
