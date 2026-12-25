#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u128 gcd128(u128 a, u128 b) {
  while (b != 0) { u128 r = a % b; a = b; b = r; }
  return a;
}

static u128 upow(u64 p, int e) {
  u128 x = 1;
  while (e--) x *= p;
  return x;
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
    for (int x : lambda) if (x >= j) ++count;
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

int main() {
  constexpr u64 LIMIT = 38886939ULL;
  const int M = int(LIMIT / 3);
  const int N = int(LIMIT / 21);

  vector<uint32_t> spf(M + 1);
  vector<int> primes;
  primes.reserve(900000);
  for (int i = 0; i <= M; ++i) spf[i] = i;
  for (int p = 2; 1LL * p * p <= M; ++p) {
    if (spf[p] == (uint32_t)p) {
      for (long long j = 1LL * p * p; j <= M; j += p)
        if (spf[j] == (uint32_t)j) spf[j] = p;
    }
  }

  vector<uint32_t> sigma(N + 1);
  for (int d = 1; d <= N; ++d)
    for (int j = d; j <= N; j += d) sigma[j] += d;

  for (int i = 2; i <= M; ++i)
    if (spf[i] == (uint32_t)i) primes.push_back(i);

  // If p acts nontrivially on a nontrivial q-primary component, then
  // q == 1 mod p and q >= p+1. Thus p(p+1) <= LIMIT.
  vector<int> actions;
  for (int p : primes)
    if (p >= 3 && u64(p) * u64(p + 1) <= LIMIT) actions.push_back(p);

  u64 eligible = 0, configurations = 0, active = 0, tested = 0;
  vector<tuple<int, int, int, u64, u64, u64, u64>> hits;

  for (int ell : actions) {
    for (int m = 2; m <= LIMIT / u64(ell); ++m) {
      int x = m;
      vector<pair<int, int>> factors;
      bool ok = true;
      while (x > 1) {
        int q = int(spf[x]);
        if (q % ell != 1) { ok = false; break; }
        int exponent = 0;
        while (x % q == 0) { x /= q; ++exponent; }
        factors.push_back({q, exponent});
      }
      if (!ok) continue;
      ++eligible;

      // For each q^e || m, every partition of e is an abelian q-group type.
      vector<vector<u128>> options;
      for (auto [q, exponent] : factors) {
        vector<u128> local_sums;
        vector<int> current;
        generate_partitions(exponent, exponent, current, local_sums, q);
        options.push_back(move(local_sums));
      }

      // Dv is the sum of subgroup orders of the abelian kernel V.
      // Since sigma(p^(t-1))/p^t >= 1/p, Dv > p*m implies
      // D(H)/|H| > 2, which no cyclic correction can reduce.
      // Retain Dv = p*m: for t=1 it makes the core itself Leinster (n=1).
      function<void(int, u128)> rec = [&](int i, u128 Dv) {
        if (Dv > u128(ell) * u64(m)) return;
        if (i == (int)options.size()) {
          ++configurations;
          u64 z = u64(ell);
          for (int t = 1; t <= 32; ++t) {
            if (z > LIMIT / u64(m)) break;
            const u64 max_n = LIMIT / (z * u64(m));
            const u128 numerator0 = u128(2) * z * u64(m) * u64(ell - 1);
            const u128 denominator0 =
                Dv * (z - 1) + u128(m) * z * u64(ell - 1);
            const u128 g = gcd128(numerator0, denominator0);
            const u128 aa = numerator0 / g;
            const u128 bb = denominator0 / g;
            if (bb <= u128(N) && aa <= numeric_limits<u64>::max()) {
              const u64 a = u64(aa), b = u64(bb);
              if ((b & 1U) && a >= b) {
                ++active;
                // Reduced target a/b forces n=b*k and sigma(n)=a*k.
                for (u64 k = 1, n = b; n <= max_n; ++k, n += b) {
                  if (!(n & 1U) || n % u64(ell) == 0) continue;
                  ++tested;
                  if (u64(sigma[n]) == a * k)
                    hits.emplace_back(ell, m, t, n, z * u64(m) * n, a, b);
                }
              }
            }
            if (z > LIMIT / u64(ell)) break;
            z *= u64(ell);
          }
          return;
        }

        const u128 remaining = u128(ell) * u64(m);
        for (u128 local_sum : options[i])
          if (local_sum <= remaining / Dv)
            rec(i + 1, Dv * local_sum);
      };
      rec(0, 1);
    }
  }

  sort(hits.begin(), hits.end());
  cerr << "eligible=" << eligible << " configurations=" << configurations
       << " active=" << active << " tested=" << tested
       << " hits=" << hits.size() << "\n";
  for (auto [ell, m, t, n, order, a, b] : hits)
    cout << "p=" << ell << " m=" << m << " t=" << t << " n=" << n
         << " order=" << order << " target=" << a << "/" << b << "\n";
}
