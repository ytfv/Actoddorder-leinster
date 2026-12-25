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

int main(int argc, char** argv) {
  constexpr u64 N = 100'000'000'000'000ULL;
  constexpr u64 K = 10'000'000;
  const int P0MAX = argc > 1 ? stoi(argv[1]) : 2000;
  const int ELLMAX = argc > 2 ? stoi(argv[2]) : 101;

  vector<uint32_t> spf(K + 1);
  iota(spf.begin(), spf.end(), 0);
  for (u64 p = 2; p * p <= K; ++p)
    if (spf[p] == p)
      for (u64 j = p * p; j <= K; j += p)
        if (spf[j] == j) spf[j] = p;

  vector<bool> isPrime(max(P0MAX, ELLMAX) + 1, true);
  isPrime[0] = isPrime[1] = false;
  for (u64 p = 2; p * p <= (u64)max(P0MAX, ELLMAX); ++p)
    if (isPrime[p])
      for (u64 j = p * p; j <= (u64)max(P0MAX, ELLMAX); j += p) isPrime[j] = false;

  vector<u64> ellPrimes;
  for (u64 ell = 3; ell <= (u64)ELLMAX; ++ell)
    if (isPrime[ell]) ellPrimes.push_back(ell);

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
        if (k % r == 0) continue;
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
          const u128 denominator = 2 * ell * n - (ell + 1) * sigmaN;
          if (denominator == 0 || denominator > sigmaN) continue;
          if (sigmaN % denominator != 0) continue;
          const u128 p0Wide = sigmaN / denominator;
          if (p0Wide < 2 || p0Wide > (u64)P0MAX) continue;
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

  cerr << "ell_max=" << ELLMAX << " p0_max=" << P0MAX
       << " correction_n_max=" << N
       << " odd_exponents_e_ge_5_e1mod4"
       << " tested_r_e_k=" << testedRExponentK
       << " parameter_checks=" << parameterChecks
       << " hits=" << hits << "\n";
}
