#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u128 gcd128(u128 a, u128 b) {
  while (b) { u128 r = a % b; a = b; b = r; }
  return a;
}

struct Core {
  u64 order;
  u64 normal_sum;
  int action_prime;
  int kernel_prime;
  int exponent;
};

static bool disjoint(const Core& a, const Core& b) {
  return a.action_prime != b.action_prime &&
         a.action_prime != b.kernel_prime &&
         a.kernel_prime != b.action_prime &&
         a.kernel_prime != b.kernel_prime;
}

int main() {
  constexpr u64 LIMIT = 38886939ULL;
  // Every other core has order at least 21.
  constexpr u64 CORE_LIMIT = LIMIT / (21ULL * 21ULL);
  constexpr u64 CORRECTION_LIMIT = LIMIT / (21ULL * 21ULL * 21ULL);

  vector<int> spf(CORE_LIMIT + 1);
  for (int i = 0; i <= (int)CORE_LIMIT; ++i) spf[i] = i;
  for (int p = 2; 1LL * p * p <= CORE_LIMIT; ++p)
    if (spf[p] == p)
      for (long long j = 1LL * p * p; j <= CORE_LIMIT; j += p)
        if (spf[j] == j) spf[j] = p;

  vector<Core> cores;
  for (int q = 3; q <= (int)CORE_LIMIT; ++q) {
    if (spf[q] != q) continue;
    int x = q - 1;
    while (x > 1) {
      int p = spf[x];
      x /= p;
      while (x % p == 0) x /= p;
      if (p == 2) continue;
      u64 z = p;
      for (int t = 1; z <= CORE_LIMIT / (u64)q; ++t) {
        const u64 order = z * (u64)q;
        const u64 geometric = (z - 1) / (u64)(p - 1);
        const u64 D = (u64)(q + 1) * geometric + order;
        if (D < 2 * order)
          cores.push_back({order, D, p, q, t});
        if (z > CORE_LIMIT / (u64)p) break;
        z *= (u64)p;
      }
    }
  }

  sort(cores.begin(), cores.end(), [](const Core& a, const Core& b) {
    return tie(a.order, a.action_prime, a.kernel_prime, a.exponent) <
           tie(b.order, b.action_prime, b.kernel_prime, b.exponent);
  });

  vector<u64> sigma(CORRECTION_LIMIT + 1);
  for (u64 d = 1; d <= CORRECTION_LIMIT; ++d)
    for (u64 n = d; n <= CORRECTION_LIMIT; n += d) sigma[n] += d;

  u64 pair_count = 0, triple_count = 0, denominator_too_large = 0;
  u64 target_below_one = 0, correction_tests = 0, hits = 0;
  for (size_t i = 0; i < cores.size(); ++i) {
    const Core& a = cores[i];
    if (a.order > LIMIT / (21ULL * 21ULL)) break;
    for (size_t j = i + 1; j < cores.size(); ++j) {
      const Core& b = cores[j];
      const u64 ab = a.order * b.order;
      if (ab > LIMIT / 21ULL) break;
      if (!disjoint(a, b)) continue;
      ++pair_count;
      for (size_t k = j + 1; k < cores.size(); ++k) {
        const Core& c = cores[k];
        const u64 P = ab * c.order;
        if (P > LIMIT) break;
        if (!disjoint(a, c) || !disjoint(b, c)) continue;
        ++triple_count;

        const u64 max_n = LIMIT / P;
        u128 numerator = u128(2) * P;
        u128 denominator = u128(a.normal_sum) * b.normal_sum * c.normal_sum;
        const u128 g = gcd128(numerator, denominator);
        numerator /= g;
        denominator /= g;
        if (denominator > max_n) {
          ++denominator_too_large;
          continue;
        }
        if (numerator < denominator) {
          ++target_below_one;
          continue;
        }
        const u64 A = (u64)numerator, B = (u64)denominator;
        for (u64 mult = 1, n = B; n <= max_n; ++mult, n += B) {
          if (!(n & 1U) || n % a.action_prime == 0 ||
              n % a.kernel_prime == 0 || n % b.action_prime == 0 ||
              n % b.kernel_prime == 0 || n % c.action_prime == 0 ||
              n % c.kernel_prime == 0)
            continue;
          ++correction_tests;
          if (sigma[n] == A * mult) {
            ++hits;
            cout << "order=" << P * n << " core_orders=" << a.order << ","
                 << b.order << "," << c.order << " correction=" << n << "\n";
          }
        }
      }
    }
  }

  cerr << "cores=" << cores.size() << " pairs=" << pair_count
       << " triples=" << triple_count
       << " reduced_denominator_too_large=" << denominator_too_large
       << " target_below_one=" << target_below_one
       << " correction_tests=" << correction_tests
       << " hits=" << hits << "\n";
}
