#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u128 power(u64 p, int e) {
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
      current[j] = previous[j] + power(q, i - j) * previous[j - 1];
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
        count *= power(q, next * (conjugate[j] - mu[j]));
        count *= gaussian(q, conjugate[j] - next, mu[j] - next);
        rank += mu[j];
      }
      total += count * power(q, rank);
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
  int action_prime;
};

int main() {
  constexpr u64 LIMIT = 38886939ULL;
  // Each of the other two cores has order at least 21.
  constexpr u64 CORE_LIMIT = LIMIT / (21 * 21);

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

  // Enumerate all abelian scalar cores V semidirect C_(p^t).
  for (int p : primes) {
    if (1ULL * p * (p + 1) > CORE_LIMIT) break;

    for (u64 m = 2; m <= CORE_LIMIT / (u64)p; ++m) {
      u64 x = m;
      vector<pair<int, int>> kernel_factors;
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
        kernel_factors.push_back({q, exponent});
      }
      if (!eligible) continue;

      vector<vector<u128>> options;
      for (auto [q, exponent] : kernel_factors) {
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
            if (normal_sum < 2 * u128(order))
              cores.push_back({order, normal_sum, p});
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

  // Three cores have product at least 21^3.
  const u64 CORRECTION_LIMIT = LIMIT / (21 * 21 * 21);
  vector<u64> sigma(CORRECTION_LIMIT + 1);
  for (u64 d = 1; d <= CORRECTION_LIMIT; ++d)
    for (u64 j = d; j <= CORRECTION_LIMIT; j += d)
      sigma[j] += d;

  sort(cores.begin(), cores.end(),
       [](const Core& a, const Core& b) { return a.order < b.order; });

  u64 pairs = 0, triples = 0, corrections_tested = 0;
  u64 denominator_too_large = 0, target_at_most_one = 0, even_denominator = 0;
  vector<tuple<u64, u64, u64, u64, int, int, int>> hits;

  for (size_t i = 0; i < cores.size(); ++i) {
    const Core& a = cores[i];
    if (a.order * 21 * 21 > LIMIT) break;

    for (size_t j = i + 1;
         j < cores.size() && a.order * cores[j].order * 21 <= LIMIT; ++j) {
      const Core& b = cores[j];
      // Distinct action primes suffice here: every quotient has derived
      // subgroup an image of the abelian kernel and abelianization a
      // p-group. The derived-series argument is recorded in the research note.
      if (a.action_prime == b.action_prime) continue;
      ++pairs;

      for (size_t k = j + 1;
           k < cores.size() && a.order * b.order * cores[k].order <= LIMIT;
           ++k) {
        const Core& c = cores[k];
        if (c.action_prime == a.action_prime ||
            c.action_prime == b.action_prime)
          continue;
        ++triples;

        const u64 core_product = a.order * b.order * c.order;
        const u64 max_n = min(LIMIT / core_product, CORRECTION_LIMIT);
        u128 numerator = 2 * u128(core_product);
        u128 denominator = a.normal_sum * b.normal_sum * c.normal_sum;
        const u128 g = gcd128(numerator, denominator);
        numerator /= g;
        denominator /= g;

        if (denominator > max_n) {
          ++denominator_too_large;
          continue;
        }
        if (numerator > numeric_limits<u64>::max()) continue;

        const u64 aa = (u64)numerator;
        const u64 bb = (u64)denominator;
        if (!(bb & 1U)) {
          ++even_denominator;
          continue;
        }
        if (aa < bb) {
          ++target_at_most_one;
          continue;
        }

        // sigma(n)/n = aa/bb forces n=bb*h and sigma(n)=aa*h.
        for (u64 h = 1, n = bb; n <= max_n; ++h, n += bb) {
          // The correction must avoid the three action primes. It may
          // share primes with the abelian kernels; its common quotient
          // with a core would have to be both cyclic and p_i-primary.
          if (!(n & 1U) || n % (u64)a.action_prime == 0 ||
              n % (u64)b.action_prime == 0 ||
              n % (u64)c.action_prime == 0)
            continue;
          ++corrections_tested;
          if (sigma[n] == aa * h)
            hits.emplace_back(core_product * n, a.order, b.order, c.order,
                              a.action_prime, b.action_prime, c.action_prime);
        }
      }
    }
  }

  sort(hits.begin(), hits.end());
  cerr << "configurations=" << configurations
       << " cores=" << cores.size()
       << " pairs=" << pairs
       << " triples=" << triples
       << " corrections_tested=" << corrections_tested
       << " denominator_too_large=" << denominator_too_large
       << " target_at_most_one=" << target_at_most_one
       << " even_denominator=" << even_denominator
       << " hits=" << hits.size() << "\n";

  for (auto [order, a, b, c, p, q, r] : hits)
    cout << "order=" << order << " core_orders=" << a << "," << b << "," << c
         << " action_primes=" << p << "," << q << "," << r << "\n";
}
