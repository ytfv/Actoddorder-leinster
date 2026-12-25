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
      current[j] = previous[j] +
        upow(q, i - j) * previous[j - 1];
    previous.swap(current);
  }
  return previous[k];
}

// Birkhoff's subgroup-count formula, summed with subgroup orders.
static u128 subgroup_sum_type(u64 p, const vector<int>& lambda) {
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
        count *= upow(p, next * (conjugate[j] - mu[j]));
        count *= gaussian(p, conjugate[j] - next, mu[j] - next);
        rank += mu[j];
      }
      total += count * upow(p, rank);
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
                                vector<u128>& sums, u64 p) {
  if (n == 0) {
    sums.push_back(subgroup_sum_type(p, current));
    return;
  }
  for (int x = min(n, max_part); x >= 1; --x) {
    current.push_back(x);
    generate_partitions(n - x, x, current, sums, p);
    current.pop_back();
  }
}

int main() {
  constexpr int M = 100'000'000, N = 100'000'000, T = 34;
  vector<uint32_t> spf(M + 1);
  iota(spf.begin(), spf.end(), 0);
  for (int p = 2; 1LL * p * p <= M; ++p)
    if (spf[p] == p)
      for (long long j = 1LL * p * p; j <= M; j += p)
        if (spf[j] == j) spf[j] = p;

  vector<uint32_t> sigma(N + 1, 0);
  for (int d = 1; d <= N; ++d)
    for (int j = d; j <= N; j += d) sigma[j] += d;

  vector<tuple<int, int, u64, u64, u64, u64>> hits;
  u64 eligible = 0, configurations = 0, active = 0, tested = 0;
  for (int m = 2; m <= M; ++m) {
    int x = m;
    vector<pair<int, int>> factors;
    bool ok = true;
    while (x > 1) {
      int p = spf[x];
      if (p % 3 != 1) { ok = false; break; }
      int exponent = 0;
      while (x % p == 0) { x /= p; ++exponent; }
      factors.push_back({p, exponent});
    }
    if (!ok) continue;
    ++eligible;

    // Each partition of exponent e selects one abelian p-group of order p^e.
    vector<vector<u128>> options;
    for (auto [p, exponent] : factors) {
      vector<u128> local_sums;
      vector<int> current;
      generate_partitions(exponent, exponent, current, local_sums, p);
      options.push_back(move(local_sums));
    }

    function<void(int, u128)> rec = [&](int i, u128 Dv) {
      // For q=3^t >= 3, the reduced denominator b satisfies
      // b >= Dv*(q-1)/(4*m*q) >= Dv/(6*m).  Hence Dv>6*m*N
      // is a safe rejection for every t>=1.
      // Also g=gcd(4*m*q, (2*m+Dv)*q-Dv) divides 4*m*Dv,
      // so b > (q-1)/(4*m). Since b<=N and m<=M, t<=34
      // is exhaustive for M=N=10^8 (3^35 > 4*M*N).
      if (Dv > (u128)6 * m * N) return;
      if (i == (int)options.size()) {
        ++configurations;
        u64 q = 3;
        for (int t = 1; t <= T; ++t, q *= 3) {
          // D(H)=D(V)*sigma(3^(t-1)) + |V|*3^t.
          // Clear the factor 1/2 in sigma(3^(t-1)).
          u128 aa = (u128)4 * m * q;
          u128 bb = (u128)2 * m * q + Dv * (q - 1);
          // Since gcd(aa,bb) <= aa, bb>aa*N safely implies
          // that the reduced denominator exceeds N.  Do not test bb>N
          // before reducing: a large common factor can make b small.
          if (bb > aa * (u128)N) continue;
          u128 g = gcd128(aa, bb);
          u128 ar = aa / g, br = bb / g;
          if (br > N || ar > numeric_limits<u64>::max()) continue;
          u64 a = (u64)ar, b = (u64)br;
          if (b % 2 == 0 || b % 3 == 0 || a < b) continue;
          ++active;

          // gcd(a,b)=1 and b*sigma(n)=a*n imply b | n.
          for (u64 n = b; n <= N; n += b) {
            if (!(n & 1) || n % 3 == 0) continue;
            ++tested;
            if ((u128)sigma[n] * b == (u128)a * n)
              hits.emplace_back(m, t, n, a, b, (u64)Dv);
          }
        }
        return;
      }
      u128 limit = (u128)6 * m * N;
      for (u128 local_sum : options[i]) {
        // Prune before multiplication so Dv cannot overflow u128.
        if (local_sum > limit / Dv) continue;
        rec(i + 1, Dv * local_sum);
      }
    };
    rec(0, 1);
  }

  cerr << "eligible=" << eligible << " configurations=" << configurations
       << " active=" << active << " tested=" << tested
       << " hits=" << hits.size() << "\n";
  for (auto [m, t, n, a, b, dv] : hits)
    cout << m << " t=" << t << " n=" << n << " target=" << a << "/" << b
         << " D(V)=" << dv << "
";
}
