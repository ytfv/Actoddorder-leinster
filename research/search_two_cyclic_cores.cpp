#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

struct Core {
  int actionPrime;
  int kernelPrime;
  int complementExponent;
  u64 order;
  u64 normalSubgroupSum;
};

static u128 gcd128(u128 a, u128 b) {
  while (b != 0) { u128 r = a % b; a = b; b = r; }
  return a;
}

int main() {
  constexpr u64 LIMIT = 38886939ULL;
  const int M = int(LIMIT / 21);
  const int N = int(LIMIT / (21 * 21));

  vector<uint32_t> spf(M + 1);
  for (int i = 0; i <= M; ++i) spf[i] = i;
  for (int p = 2; 1LL * p * p <= M; ++p)
    if (spf[p] == (uint32_t)p)
      for (long long j = 1LL * p * p; j <= M; j += p)
        if (spf[j] == (uint32_t)j) spf[j] = p;

  vector<int> primes;
  for (int i = 2; i <= M; ++i)
    if (spf[i] == (uint32_t)i) primes.push_back(i);

  vector<uint32_t> sigma(N + 1);
  for (int d = 1; d <= N; ++d)
    for (int j = d; j <= N; j += d) sigma[j] += d;

  vector<Core> cores;
  for (int q : primes) {
    int x = q - 1;
    vector<int> actions;
    while (x > 1) {
      int p = int(spf[x]);
      if (p != 2) actions.push_back(p);
      while (x % p == 0) x /= p;
    }
    for (int p : actions) {
      u64 z = u64(p);
      for (int t = 1; t <= 32 && z * u64(q) <= u64(M); ++t) {
        const u64 order = z * u64(q);
        const u64 geometric = (z - 1) / u64(p - 1);
        const u64 D = u64(q + 1) * geometric + order;
        if (D < 2 * order) cores.push_back({p, q, t, order, D});
        if (z > u64(M) / u64(p)) break;
        z *= u64(p);
      }
    }
  }

  sort(cores.begin(), cores.end(),
       [](const Core& a, const Core& b) { return a.order < b.order; });

  u64 coprimePairs = 0;
  int hits = 0;
  for (size_t i = 0; i < cores.size(); ++i) {
    const Core& a = cores[i];
    for (size_t j = i + 1;
         j < cores.size() && cores[j].order <= LIMIT / a.order; ++j) {
      const Core& b = cores[j];
      if (gcd(a.order, b.order) != 1) continue;
      ++coprimePairs;

      const u64 coreOrder = a.order * b.order;
      const u64 maxN = LIMIT / coreOrder;
      const u128 numerator0 = u128(2) * coreOrder;
      const u128 denominator0 = u128(a.normalSubgroupSum) * b.normalSubgroupSum;
      const u128 g = gcd128(numerator0, denominator0);
      const u128 aa = numerator0 / g, bb = denominator0 / g;
      if (bb > maxN || aa > numeric_limits<u64>::max()) continue;
      const u64 A = u64(aa), B = u64(bb);
      if (A < B) continue;

      for (u64 k = 1, n = B; n <= maxN; ++k, n += B) {
        if (!(n & 1U) || gcd(n, coreOrder) != 1) continue;
        if (u64(sigma[n]) == A * k) {
          cout << "H1=(p=" << a.actionPrime << ",q=" << a.kernelPrime
               << ",t=" << a.complementExponent << ") H2=(p="
               << b.actionPrime << ",q=" << b.kernelPrime
               << ",t=" << b.complementExponent << ") n=" << n
               << " order=" << coreOrder * n
               << " target=" << A << "/" << B << "\n";
          ++hits;
        }
      }
    }
  }

  cerr << "cores=" << cores.size() << " coprimePairs=" << coprimePairs
       << " hits=" << hits << "\n";
}
