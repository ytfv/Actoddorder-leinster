#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u64 mulmod(u64 a, u64 b, u64 m) { return (u128)a * b % m; }
static u64 powmod(u64 a, u64 e, u64 m) {
  u64 r = 1;
  while (e) {
    if (e & 1) r = mulmod(r, a, m);
    a = mulmod(a, a, m);
    e >>= 1;
  }
  return r;
}
static bool isPrime64(u64 n) {
  if (n < 2) return false;
  for (u64 p : {2ULL,3ULL,5ULL,7ULL,11ULL,13ULL,17ULL,19ULL,23ULL,29ULL,31ULL,37ULL}) {
    if (n % p == 0) return n == p;
  }
  u64 d = n - 1, s = 0;
  while (!(d & 1)) { d >>= 1; ++s; }
  for (u64 a : {2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}) {
    if (a % n == 0) continue;
    u64 x = powmod(a % n, d, n);
    if (x == 1 || x == n - 1) continue;
    bool composite = true;
    for (u64 j = 1; j < s; ++j) {
      x = mulmod(x, x, n);
      if (x == n - 1) { composite = false; break; }
    }
    if (composite) return false;
  }
  return true;
}
static string str128(u128 x) {
  if (x == 0) return "0";
  string s;
  while (x) { s.push_back(char('0' + x % 10)); x /= 10; }
  reverse(s.begin(), s.end());
  return s;
}

int main(int argc, char** argv) {
  const u64 K = argc > 1 ? stoull(argv[1]) : 10'000'000;
  const int P0MAX = argc > 2 ? stoi(argv[2]) : 2000;
  const int ELLMAX = argc > 3 ? stoi(argv[3]) : 101;

  vector<uint32_t> spf(K + 1);
  iota(spf.begin(), spf.end(), 0);
  for (u64 p = 2; p * p <= K; ++p)
    if (spf[p] == p)
      for (u64 j = p * p; j <= K; j += p)
        if (spf[j] == j) spf[j] = p;

  vector<bool> prime(max(P0MAX, ELLMAX) + 1, true);
  prime[0] = prime[1] = false;
  for (int p = 2; p * p <= max(P0MAX, ELLMAX); ++p)
    if (prime[p])
      for (int j = p * p; j <= max(P0MAX, ELLMAX); j += p) prime[j] = false;

  vector<u64> ellPrimes;
  for (u64 ell = 3; ell <= (u64)ELLMAX; ++ell)
    if (prime[ell]) ellPrimes.push_back(ell);

  vector<pair<u64,u64>> pairs;
  for (u64 ell : ellPrimes)
    for (u64 p0 = 2; p0 <= (u64)P0MAX; ++p0)
      if (prime[p0] && p0 % ell == 1) pairs.push_back({ell,p0});

  u64 checkedK = 0, pairChecks = 0, integralCandidates = 0;
  u64 oversizeR = 0, validHits = 0;
  for (u64 k = 1; k <= K; k += 2) {
    u64 x = k;
    u128 sig = 1;
    while (x > 1) {
      u64 p = spf[x];
      int e = 0;
      do { x /= p; ++e; } while (x % p == 0);
      u128 pe = 1;
      for (int j = 0; j < 2 * e + 1; ++j) pe *= p;
      sig *= (pe - 1) / (p - 1);
    }
    const u128 u = (u128)k * k;
    ++checkedK;

    for (auto [ell,p0] : pairs) {
      if (k % ell == 0 || k % p0 == 0) continue;
      ++pairChecks;
      const u128 C = p0 + 1 + ell * p0;
      const u128 numerator = C * sig;
      const u128 denominator = 2 * ell * p0 * u - C * sig;
      if (denominator == 0 || denominator > numerator) continue;
      if (numerator % denominator != 0) continue;
      const u128 r128 = numerator / denominator;
      if (r128 <= 1) continue;
      ++integralCandidates;
      cout << "INTEGER ell=" << ell << " p0=" << p0 << " r=" << str128(r128)
           << " u=" << str128(u) << " sigma=" << str128(sig) << "\n";
      if (r128 > numeric_limits<u64>::max()) { ++oversizeR; continue; }
      const u64 r = (u64)r128;
      if (r % 4 != 1 || r == ell || r == p0 || k % r == 0) continue;
      if (!isPrime64(r)) continue;
      ++validHits;
      cout << "HIT ell=" << ell << " p0=" << p0 << " r=" << r
           << " u=" << str128(u) << " sigma=" << str128(sig) << "\n";
    }
  }
  cerr << "ell_max=" << ELLMAX << " p0_max=" << P0MAX
       << " parameter_pairs=" << pairs.size()
       << " k_checked=" << checkedK << " pair_checks=" << pairChecks
       << " integral_candidates=" << integralCandidates
       << " oversize_r=" << oversizeR << " valid_hits=" << validHits << "\n";
}
