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
  for (int i = 0; i < e; ++i) x *= p;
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

static u128 subgroup_sum_type(u64 q, const vector<int>& lambda) {
  if (lambda.empty()) return 1;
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
                                vector<vector<int>>& out) {
  if (n == 0) { out.push_back(current); return; }
  for (int x = min(n, max_part); x >= 1; --x) {
    current.push_back(x);
    generate_partitions(n - x, x, current, out);
    current.pop_back();
  }
}

static vector<vector<int>> partitions_of(int n) {
  if (n == 0) return {{}};
  vector<vector<int>> out;
  vector<int> current;
  generate_partitions(n, n, current, out);
  return out;
}

int main() {
  constexpr int M = 1'000'000, N = 20'000'000, T = 29;
  vector<uint32_t> spf(M + 1);
  iota(spf.begin(), spf.end(), 0);
  for (int p = 2; 1LL * p * p <= M; ++p)
    if (spf[p] == p)
      for (long long j = 1LL * p * p; j <= M; j += p)
        if (spf[j] == j) spf[j] = p;

  vector<uint32_t> sigma(N + 1, 0);
  for (int d = 1; d <= N; ++d)
    for (int j = d; j <= N; j += d) sigma[j] += d;

  set<tuple<int, int, u64>> unique_hits;
  u64 eligible = 0, configurations = 0, active = 0, tested = 0;

  for (int m = 2; m <= M; ++m) {
    int x = m;
    vector<pair<int, int>> factors;
    bool ok = true;
    while (x > 1) {
      int p = spf[x], exponent = 0;
      while (x % p == 0) { x /= p; ++exponent; }
      if (p % 3 == 1 || (p > 2 && p % 3 == 2 && exponent % 2 == 0))
        factors.push_back({p, exponent});
      else { ok = false; break; }
    }
    if (!ok) continue;
    ++eligible;

    vector<vector<u128>> options;
    for (auto [p, exponent] : factors) {
      vector<u128> local;
      if (p % 3 == 1) {
        // The two nontrivial C3 eigenspaces have independent abelian
        // p-group types. Their invariant-subgroup sums multiply.
        for (int e1 = 0; e1 <= exponent; ++e1) {
          int e2 = exponent - e1;
          for (const auto& lambda1 : partitions_of(e1))
            for (const auto& lambda2 : partitions_of(e2))
              local.push_back(subgroup_sum_type(p, lambda1) *
                              subgroup_sum_type(p, lambda2));
        }
      } else {
        // For p=2 mod 3, the nontrivial irreducible C3-module is
        // quadratic. Its invariant subgroups are modules over F_(p^2).
        u64 q = (u64)p * p;
        for (const auto& lambda : partitions_of(exponent / 2))
          local.push_back(subgroup_sum_type(q, lambda));
      }
      options.push_back(move(local));
    }

    function<void(int, u128)> rec = [&](int i, u128 Dv) {
      if (Dv > (u128)6 * m * N) return;
      if (i == (int)options.size()) {
        ++configurations;
        // Since gcd(4*m*q, (2*m+Dv)*q-Dv) divides 4*m*Dv,
        // the reduced denominator b satisfies b>(q-1)/(4*m).
        // For m<=M and b<=n<=N this gives q<=4*M*N, hence T=29.
        u64 q = 3;
        for (int t = 1; t <= T; ++t, q *= 3) {
          u128 aa = (u128)4 * m * q;
          u128 bb = (u128)2 * m * q + Dv * (q - 1);
          // Since gcd(aa,bb) <= aa, bb > aa*N safely implies
          // that the reduced denominator is still greater than N.
          if (bb > aa * (u128)N) continue;
          u128 g = gcd128(aa, bb);
          u128 ar = aa / g, br = bb / g;
          if (br > N || ar > numeric_limits<u64>::max()) continue;
          u64 a = (u64)ar, b = (u64)br;
          if (a < b || b % 2 == 0 || b % 3 == 0 || sigma[b] > a) continue;
          ++active;
          for (u64 n = b; n <= N; n += b) {
            if (!(n & 1) || n % 3 == 0) continue;
            ++tested;
            if ((u128)sigma[n] * b == (u128)a * n)
              unique_hits.insert({m, t, n});
          }
        }
        return;
      }
      u128 limit = (u128)6 * m * N;
      for (u128 local_sum : options[i]) {
        if (local_sum > limit / Dv) continue;
        rec(i + 1, Dv * local_sum);
      }
    };
    rec(0, 1);
  }

  cerr << "eligible=" << eligible << " configurations=" << configurations
       << " active=" << active << " tested=" << tested
       << " unique_hits=" << unique_hits.size() << "\n";
  for (auto [m, t, n] : unique_hits)
    cout << "m=" << m << " t=" << t << " n=" << n << "\n";
}
