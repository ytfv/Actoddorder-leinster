// Exact bounded search for (C_q x C_q) ⋊ C_{p^t} with scalar action.
// The action has exact odd-prime order p. Checks total orders <= 38,886,939.
#include <bits/stdc++.h>
using namespace std;
int main() {
  constexpr uint64_t LIMIT=38886939ULL;
  const int M=int(LIMIT/3);
  vector<uint32_t> spf(M+1), sigma(M+1), pp(M+1), ps(M+1);
  vector<int> primes; primes.reserve(900000);
  sigma[1]=pp[1]=ps[1]=1;
  for(int n=2;n<=M;++n) {
    if(!spf[n]) {spf[n]=n;primes.push_back(n);pp[n]=n;ps[n]=n+1;sigma[n]=n+1;}
    for(int p:primes) {
      uint64_t v=uint64_t(n)*uint64_t(p);
      if(v>uint64_t(M)||p>int(spf[n])) break;
      spf[v]=p;
      if(p==int(spf[n])) {pp[v]=pp[n]*uint32_t(p);ps[v]=ps[n]+pp[v];sigma[v]=sigma[n/pp[n]]*ps[v];break;}
      pp[v]=uint32_t(p);ps[v]=uint32_t(p+1);sigma[v]=sigma[n]*uint32_t(p+1);
    }
  }
  vector<tuple<int,int,int,int,uint64_t,uint64_t,uint64_t>> hits;
  for(int q:primes) {
    if(q<7||uint64_t(q)*uint64_t(q)*3>LIMIT) continue;
    uint64_t q2=uint64_t(q)*uint64_t(q);
    uint64_t S=1+uint64_t(q)+2*q2;
    int x=q-1; vector<int> actions;
    while(x>1) {int p=int(spf[x]);if(p!=2)actions.push_back(p);while(x%p==0)x/=p;}
    for(int p:actions) {
      uint64_t z=p;
      for(int t=1;t<=32;++t) {
        uint64_t core=z*q2;if(core>LIMIT)break;
        uint64_t maxN=LIMIT/core, geom=(z-1)/uint64_t(p-1);
        uint64_t num0=2*core,den0=S*geom+core;
        uint64_t g=gcd(num0,den0),a=num0/g,b=den0/g;
        for(uint64_t k=1,n=b;n<=maxN;++k,n+=b) {
          if(!(n&1U)||n%uint64_t(p)==0)continue;
          if(uint64_t(sigma[n])==a*k)
            hits.emplace_back(p,q,t,int(n),core*n,a,b);
        }
        if(z>LIMIT/uint64_t(p))break;
        z*=uint64_t(p);
      }
    }
  }
  sort(hits.begin(),hits.end());
  cerr<<"Exact hits: "<<hits.size()<<'\n';
  for(const auto &[p,q,t,n,order,a,b]:hits)
    cout<<"p="<<p<<" q="<<q<<" rank=2 t="<<t<<" n="<<n<<" order="<<order<<" target="<<a<<'/'<<b<<'\n';
}
