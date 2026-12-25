#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

int main() {
  // Search square corrections u=k^2 <= 4*10^14 for the cyclic-prime
  // Frobenius test with ell=3 and p0=7.
  constexpr u64 K = 20'000'000;
  vector<uint32_t> spf(K + 1);
  iota(spf.begin(), spf.end(), 0);
  for (u64 p = 2; p * p <= K; ++p)
    if (spf[p] == p)
      for (u64 j = p * p; j <= K; j += p)
        if (spf[j] == j) spf[j] = p;

  u64 checked = 0, integral_r = 0, exceptional_checked = 0;
  u64 exceptional_hits = 0, admissible_integer_hits = 0;

  for (u64 k = 1; k <= K; ++k) {
    // u must be coprime to ell*p0 = 21.
    if (k % 3 == 0 || k % 7 == 0) continue;

    u64 x = k;
    u128 sig = 1;
    while (x > 1) {
      u64 p = spf[x];
      int e = 0;
      do { x /= p; ++e; } while (x % p == 0);
      u128 pe = 1;
      for (int i = 0; i < 2 * e + 1; ++i) pe *= p;
      sig *= (pe - 1) / (p - 1);
    }

    const u128 u = (u128)k * k;
    ++checked;

    // Exceptional r=29: the equation reduces to sigma(u)/u = 7/5.
    if (k % 29 != 0) {
      ++exceptional_checked;
      if (5 * sig == 7 * u) ++exceptional_hits;
    }

    // For prime r != 29:
    // sigma(u)/u = 42r/(29(r+1)), hence
    // r = 29*sigma(u)/(42u - 29*sigma(u)).
    if (42 * u > 29 * sig) {
      const u128 denominator = 42 * u - 29 * sig;
      const u128 numerator = 29 * sig;
      if (numerator % denominator == 0) {
        const u128 r128 = numerator / denominator;
        ++integral_r;
        if (r128 > 1 && r128 <= numeric_limits<u64>::max()) {
          const u64 r = (u64)r128;
          // Enforce the coprimality conditions before the prime test.
          if (r % 3 != 0 && r % 7 != 0 && r % 29 != 0 && k % r != 0)
            ++admissible_integer_hits;
        }
      }
    }
  }

  cout << "k_checked=" << checked
       << " integral_r=" << integral_r
       << " admissible_integer_r=" << admissible_integer_hits
       << " exceptional_r29_checked=" << exceptional_checked
       << " exceptional_r29_hits=" << exceptional_hits << "\n";
}
