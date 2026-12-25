#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static string str128(u128 x) {
  if (x == 0) return "0";
  string s;
  while (x) { s.push_back(char('0' + x % 10)); x /= 10; }
  reverse(s.begin(), s.end());
  return s;
}

int main() {
  constexpr u64 N = 100'000'000'000'000ULL; // correction order bound 10^14
  constexpr u64 K = 10'000'000;             // k^2 factor bound
  constexpr int P0MAX = 2000;

  vector<uint32_t> spf(K + 1);
  iota(spf.begin(), spf.end(), 0);
  for (u64 p = 2; p * p <= K; ++p)
    if (spf[p] == p)
      for (u64 j = p * p; j <= K; j += p)
        if (spf[j] == j) spf[j] = p;

  vector<bool> isPrime(P0MAX + 1, true);
  isPrime[0] = isPrime[1] = false;
  for (u64 p = 2; p * p <= P0MAX; ++p)
    if (isPrime[p])
      for (u64 j = p * p; j <= P0MAX; j += p) isPrime[j] = false;

  const vector<u64> ellPrimes = {
    3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101
  };

  u64 testedRExponentK = 0, parameterChecks = 0, hits = 0;
  for (u64 r = 3; r <= 158; ++r) {
    if (!isPrime[r]) continue;
    // The 2-adic condition forces the unique odd exponent e to satisfy e=1 mod 4.
    // The e=1 case is handled by search_frobenius_parameter_family.cpp.
    for (u64 e = 5;; e += 4) {
      u128 rPower = 1;
      for (u64 j = 0; j < e; ++j) rPower *= r;
      if (rPower > N) break;

      u128 sigmaRPower = 1, term = 1;
      for (u64 j = 1; j <= e; ++j) {
        term *= r;
        sigmaRPower += term;
      }

      u64 kMax = (u64)sqrt((long double)(N / rPower));
      while ((u128)(kMax + 1) * (kMax + 1) * rPower <= N) ++kMax;
      while ((u128)kMax * kMax * rPower > N) --kMax;

      for (u64 k = 1; k <= kMax; k += 2) {
        if (k % r == 0) continue; // gcd(k,r)=1
        u64 x = k;
        u128 sigmaKSquare = 1;
        while (x > 1) {
          u64 p = spf[x];
          int a = 0;
          do { x /= p; ++a; } while (x % p == 0);
          u128 pPower = 1;
          for (int j = 0; j < 2 * a + 1; ++j) pPower *= p;
          sigmaKSquare *= (pPower - 1) / (p - 1);
        }

        const u128 n = rPower * k * k;
        const u128 sigmaN = sigmaRPower * sigmaKSquare;
        ++testedRExponentK;

        for (u64 ell : ellPrimes) {
          if (r == ell || k % ell == 0) continue;
          ++parameterChecks;

          // Solve ((ell+1)p0+1)*sigma(n) = 2*ell*p0*n for p0.
          const u128 denominator = 2 * ell * n - (ell + 1) * sigmaN;
          if (denominator == 0 || denominator > sigmaN) continue;
          if (sigmaN % denominator != 0) continue;
          const u128 p0Wide = sigmaN / denominator;
          if (p0Wide < 2 || p0Wide > P0MAX) continue;
          const u64 p0 = (u64)p0Wide;
          if (!isPrime[p0] || p0 % ell != 1 || p0 == r || k % p0 == 0) continue;

          ++hits;
          cout << "HIT ell=" << ell << " p0=" << p0 << " r=" << r
               << " e=" << e << " k=" << k << " n=" << str128(n)
               << " sigma=" << str128(sigmaN) << "\n";
        }
      }
    }
  }

  cerr << "ell_primes=25 p0_max=" << P0MAX
       << " correction_n_max=" << N
       << " odd_exponents_e_ge_5_e1mod4"
       << " tested_r_e_k=" << testedRExponentK
       << " parameter_checks=" << parameterChecks
       << " hits=" << hits << "\n";
}
