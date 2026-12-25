#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u64 gcd64(u64 a, u64 b) {
  while (b) {
    u64 r = a % b;
    a = b;
    b = r;
  }
  return a;
}

int main() {
  // Test the B=C_r, ell=3, p0=7 Frobenius-factor family with u<=10^8.
  // Parity forces r=1 (mod 4), and sigma(u) odd forces u to be a square.
  const int N = 100'000'000;

  // For r != 29, gcd(42r,29(r+1)) divides 42, so the reduced
  // denominator b >= 29(r+1)/42. Thus b<=N forces r<=42N/29.
  // The exceptional prime r=29 is also inside this bound.
  const int RMAX = (int)(42LL * N / 29) + 100;

  vector<uint32_t> spf(N + 1);
  iota(spf.begin(), spf.end(), 0);
  for (int p = 2; 1LL * p * p <= N; ++p)
    if (spf[p] == (uint32_t)p)
      for (long long j = 1LL * p * p; j <= N; j += p)
        if (spf[j] == (uint32_t)j) spf[j] = p;

  vector<bool> prime(RMAX + 1, true);
  prime[0] = prime[1] = false;
  for (int p = 2; 1LL * p * p <= RMAX; ++p)
    if (prime[p])
      for (long long j = 1LL * p * p; j <= RMAX; j += p)
        prime[(size_t)j] = false;

  u64 testedR = 0, eligible = 0, testedU = 0, hits = 0;
  for (int r = 5; r <= RMAX; ++r) {
    if (!prime[r] || r % 4 != 1 || r == 7) continue;
    ++testedR;

    // sigma(u)/u = 42r/(29(r+1)); reduce this fraction first.
    u64 A = 42ULL * r, B = 29ULL * (r + 1);
    u64 g = gcd64(A, B), a = A / g, b = B / g;

    // Since b|u and gcd(u,21r)=1, these are necessary.
    if (b > (u64)N || b % 2 == 0 || gcd64(b, 21ULL * r) != 1)
      continue;

    // R is the least positive integer with b | R^2.
    u64 x = b, R = 1;
    while (x > 1) {
      u64 p = spf[x], pw = 1;
      int e = 0;
      while (x % p == 0) {
        x /= p;
        pw *= p;
        ++e;
      }
      for (int j = 0; j < (e + 1) / 2; ++j) R *= p;
    }
    if ((u128)R * R > N || gcd64(R, 21ULL * r) != 1) continue;
    ++eligible;

    u64 kmax = (u64)sqrt((long double)N) / R;
    while ((u128)(kmax + 1) * (kmax + 1) * R * R <= N) ++kmax;
    while ((u128)kmax * kmax * R * R > N) --kmax;

    // Every square u<=N with b|u is u=(Rk)^2; u odd forces k odd.
    for (u64 k = 1; k <= kmax; k += 2) {
      u64 y = R * k, n = y * y;
      if (gcd64(n, 21ULL * r) != 1) continue;
      ++testedU;

      // Compute sigma(n) exactly from the smallest-prime-factor table.
      u64 z = n, sn = 1;
      while (z > 1) {
        u64 p = spf[z], pw = 1, term = 1;
        while (z % p == 0) {
          z /= p;
          pw *= p;
          term += pw;
        }
        sn *= term;
      }

      if ((u128)sn * b == (u128)a * n) {
        ++hits;
        cout << "HIT r=" << r << " u=" << n
             << " ratio=" << a << "/" << b
             << " sigma=" << sn << "\n";
      }
    }
  }

  cerr << "RMAX=" << RMAX
       << " prime_r=" << testedR
       << " eligible_r=" << eligible
       << " tested_square_corrections=" << testedU
       << " hits=" << hits << "\n";
}
