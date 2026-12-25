#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u128 upow(u64 p, int e) {
  u128 x = 1;
  while (e--) x *= p;
  return x;
}

static u128 gcd128(u128 a, u128 b) {
  while (b) {
    u128 r = a % b;
    a = b;
    b = r;
  }
  return a;
}

static u128 gaussian(u64 q, int n, int k) {
  if (k < 0 || k > n) return 0;
  vector<u128> previous(1, 1);
  for (int i = 1; i <= n; ++i) {
    vector<u128> current(i + 1);
    current[0] = current[i] = 1;
    for (int j = 1; j < i; ++j)
      current[j] = previous[j] + upow(q, i - j) * previous[j - 1];
    previous.swap(current);
  }
  return previous[k];
}

// Birkhoff's formula, summed with subgroup orders, for one abelian
// q-group of type lambda.
static u128 subgroup_sum_type(u64 q, const vector<int>& lambda) {
  vector<int> conjugate;
  for (int j = 1; j <= lambda[0]; ++j) {
    int count = 0;
    for (int x : lambda)
      if (x >= j) ++count;
    conjugate.push_back(count);
  }

  u128 total = 0;
  vector<int> mu(conjugate.size());
  function<void(int, int)> rec = [&](int i, int previous) {
    if (i == (int)conjugate.size()) {
      u128 count = 1;
      int rank = 0;
      for (int j = 0; j < (int)conjugate.size(); ++j) {
        int next = (j + 1 < (int)conjugate.size() ? mu[j + 1] : 0);
        count *= upow(q, next * (conjugate[j] - mu[j]));
        count *= gaussian(q, conjugate[j] - next, mu[j] - next);
        rank += mu[j];
      }
      total += count * upow(q, rank);
      return;
    }
    for (int value = min(conjugate[i], previous); value >= 0; --value) {
      mu[i] = value;
      rec(i + 1, value);
    }
  };
  rec(0, conjugate.empty() ? 0 : conjugate[0]);
  return total;
}

static void generate_partitions(int n, int max_part, vector<int>& current,
                                vector<u128>& sums, u64 q) {
  if (n == 0) {
    sums.push_back(subgroup_sum_type(q, current));
    return;
  }
  for (int x = min(n, max_part); x >= 1; --x) {
    current.push_back(x);
    generate_partitions(n - x, x, current, sums, q);
    current.pop_back();
  }
}

struct Core {
  u64 order;
  u128 normal_sum;
  vector<pair<int, int>> support;
  int action_prime;
};

static bool disjoint_support(const Core& a, const Core& b) {
  size_t i = 0, j = 0;
  while (i < a.support.size() && j < b.support.size()) {
    if (a.support[i].first == b.support[j].first) return false;
    if (a.support[i].first < b.support[j].first) ++i;
    else ++j;
  }
  return true;
}

static bool correction_coprime(u64 n, const Core& a, const Core& b) {
  return n % (u64)a.action_prime != 0 &&
         n % (u64)b.action_prime != 0;
}

int main() {
  constexpr u64 LIMIT = 38886939ULL;
  // Every core has order at least 3, so either core in a pair has
  // order at most LIMIT/3.
  constexpr u64 CORE_LIMIT = LIMIT / 3;

  vector<int> spf(CORE_LIMIT + 1);
  for (int i = 0; i <= (int)CORE_LIMIT; ++i) spf[i] = i;
  for (int p = 2; 1LL * p * p <= CORE_LIMIT; ++p) {
    if (spf[p] == p) {
      for (long long j = 1LL * p * p; j <= CORE_LIMIT; j += p)
        if (spf[j] == j) spf[j] = p;
    }
  }

  vector<int> primes;
  for (int i = 3; i <= (int)CORE_LIMIT; ++i)
    if (spf[i] == i) primes.push_back(i);

  vector<Core> cores;
  u64 configurations = 0;

  // Enumerate all scalar fixed-point-free cores V semidirect C_(p^t),
  // where V is any finite abelian group and every q|V has q == 1 mod p.
  for (int p : primes) {
    if (1ULL * p * (p + 1) > CORE_LIMIT) break;

    for (u64 m = 2; m <= CORE_LIMIT / (u64)p; ++m) {
      u64 x = m;
      vector<pair<int, int>> kernel_support;
      bool eligible = true;
      while (x > 1) {
        int q = spf[x];
        if (q % p != 1) {
          eligible = false;
          break;
        }
        int exponent = 0;
        while (x % (u64)q == 0) {
          x /= (u64)q;
          ++exponent;
        }
        kernel_support.push_back({q, exponent});
      }
      if (!eligible) continue;

      vector<vector<u128>> options;
      for (auto [q, exponent] : kernel_support) {
        vector<u128> local_sums;
        vector<int> current;
        generate_partitions(exponent, exponent, current, local_sums, q);
        options.push_back(move(local_sums));
      }

      function<void(int, u128)> choose_types = [&](int i, u128 dv) {
        if (i == (int)options.size()) {
          ++configurations;
          u64 z = p;
          for (int t = 1; t <= 32 && z <= CORE_LIMIT / m; ++t) {
            u64 order = z * m;
            u128 normal_sum = dv * ((z - 1) / (p - 1)) + u128(z) * m;
            if (normal_sum < 2 * u128(order)) {
              auto support = kernel_support;
              support.push_back({p, 1});
              sort(support.begin(), support.end());
              cores.push_back({order, normal_sum, move(support), p});
            }
            if (z > CORE_LIMIT / (u64)p) break;
            z *= (u64)p;
          }
          return;
        }

        const u128 cap = u128(p) * m;
        for (u128 local_sum : options[i])
          if (local_sum <= cap / dv)
            choose_types(i + 1, dv * local_sum);
      };
      choose_types(0, 1);
    }
  }

  // A pair of cores has order at least 3*3, so no correction exceeds
  // LIMIT/9. Compute sigma exactly by a divisor sieve.
  const u64 CORRECTION_LIMIT = LIMIT / 9;
  vector<u64> sigma(CORRECTION_LIMIT + 1);
  for (u64 d = 1; d <= CORRECTION_LIMIT; ++d)
    for (u64 j = d; j <= CORRECTION_LIMIT; j += d)
      sigma[j] += d;

  sort(cores.begin(), cores.end(),
       [](const Core& a, const Core& b) { return a.order < b.order; });

  u64 pairs = 0, corrections_tested = 0;
  vector<tuple<u64, u64, u64, int, int>> hits;

  for (size_t i = 0; i < cores.size(); ++i) {
    const Core& a = cores[i];
    if (a.order * 3 > LIMIT) break;

    for (size_t j = i + 1;
         j < cores.size() && a.order * cores[j].order <= LIMIT; ++j) {
      const Core& b = cores[j];
      // The derived-subgroup argument proves that distinct action primes
      // force every common quotient to be trivial; kernel supports may overlap.
      if (a.action_prime == b.action_prime) continue;
      ++pairs;

      const u64 core_product = a.order * b.order;
      u64 max_n = LIMIT / core_product;
      max_n = min(max_n, CORRECTION_LIMIT);

      u128 numerator = 2 * u128(core_product);
      u128 denominator = a.normal_sum * b.normal_sum;
      const u128 g = gcd128(numerator, denominator);
      numerator /= g;
      denominator /= g;

      if (denominator > max_n ||
          numerator > numeric_limits<u64>::max())
        continue;

      const u64 aa = (u64)numerator;
      const u64 bb = (u64)denominator;
      if (!(bb & 1U) || aa < bb) continue;

      // sigma(n)/n = aa/bb forces n=bb*k and sigma(n)=aa*k.
      for (u64 k = 1, n = bb; n <= max_n; ++k, n += bb) {
        if (!(n & 1U) || !correction_coprime(n, a, b)) continue;
        ++corrections_tested;
        if (sigma[n] == aa * k)
          hits.emplace_back(core_product * n, a.order, b.order,
                            a.action_prime, b.action_prime);
      }
    }
  }

  sort(hits.begin(), hits.end());
  cerr << "configurations=" << configurations
       << " cores=" << cores.size()
       << " coprime_pairs=" << pairs
       << " corrections_tested=" << corrections_tested
       << " hits=" << hits.size() << "\n";

  for (auto [order, a, b, p, q] : hits)
    cout << "order=" << order << " core_orders=" << a << "," << b
         << " action_primes=" << p << "," << q << "\n";
}
