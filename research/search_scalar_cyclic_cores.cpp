// Exact bounded search for scalar semidirect cores C_m ⋊ C_{p^t}.
// The action has exact odd-prime order p and is fixed-point-free on C_m.
// Checks all total orders <= 38,886,939 using exact integer arithmetic.
#include <bits/stdc++.h>
using namespace std;
int main() {
  constexpr uint64_t LIMIT = 38886939ULL;
  const int M = int(LIMIT / 3);
  vector<uint32_t> spf(M+1), sigma(M+1), pp(M+1), ps(M+1);
  vector<int> primes; primes.reserve(900000);
  sigma[1] = pp[1] = ps[1] = 1;
  for (int n=2; n<=M; ++n) {
    if (!spf[n]) { spf[n]=n; primes.push_back(n); pp[n]=n; ps[n]=n+1; sigma[n]=n+1; }
    for (int p: primes) {
      uint64_t v=uint64_t(n)*uint64_t(p);
      if (v>uint64_t(M) || p>int(spf[n])) break;
      spf[v]=p;
      if (p==int(spf[n])) {
        pp[v]=pp[n]*uint32_t(p);
        ps[v]=ps[n]+pp[v];
        sigma[v]=sigma[n/pp[n]]*ps[v];
        break;
      }
      pp[v]=uint32_t(p); ps[v]=uint32_t(p+1);
      sigma[v]=sigma[n]*uint32_t(p+1);
    }
  }
  vector<tuple<int,int,int,int,uint64_t,uint64_t,uint64_t>> hits;
  for (int m=2; m<=M; ++m) {
    vector<int> qs; int x=m;
    while (x>1) { int q=int(spf[x]); qs.push_back(q); while (x%q==0) x/=q; }
    int y=qs.front()-1; vector<int> actions;
    while (y>1) { int p=int(spf[y]); if (p!=2 && uint64_t(p)*uint64_t(qs.front())<=LIMIT) actions.push_back(p); while (y%p==0) y/=p; }
    for (int p: actions) {
      bool ok=true; for (int q:qs) if (q%p!=1) {ok=false; break;}
      if (!ok) continue;
      uint64_t z=p;
      for (int t=1; t<=32; ++t) {
        uint64_t maxN=LIMIT/(z*uint64_t(m)); if (!maxN) break;
        uint64_t geom=(z-1)/uint64_t(p-1);
        uint64_t num0=2*z*uint64_t(m);
        uint64_t den0=geom*uint64_t(sigma[m])+z*uint64_t(m);
        uint64_t g=gcd(num0,den0), a=num0/g, b=den0/g;
        for (uint64_t k=1,n=b; n<=maxN; ++k,n+=b) {
          if (!(n&1U) || n%uint64_t(p)==0) continue;
          if (uint64_t(sigma[n])==a*k)
            hits.emplace_back(p,m,t,int(n),z*uint64_t(m)*n,a,b);
        }
        if (z>LIMIT/uint64_t(p)) break;
        z*=uint64_t(p);
      }
    }
  }
  sort(hits.begin(),hits.end());
  cerr << "Exact hits: " << hits.size() << '\n';
  for (const auto &[p,m,t,n,order,a,b]:hits)
    cout << "p="<<p<<" m="<<m<<" t="<<t<<" n="<<n<<" order="<<order<<" target="<<a<<'/'<<b<<'\n';
}
