#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;
using u128 = __uint128_t;

static u128 gcd128(u128 a, u128 b) {
  while (b != 0) {
    u128 r = a % b;
    a = b;
    b = r;
  }
  return a;
}

static u64 elementary_subspace_sum(u64 p, int d) {
  vector<u128> previous(1, 1);
  for (int i = 1; i <= d; ++i) {
    vector<u128> current(i + 1);
    current[0] = current[i] = 1;
    for (int j = 1; j < i; ++j) {
      u128 qpower = 1;
      for (int h = 0; h < i - j; ++h) qpower *= p;
      current[j] = previous[j] + qpower * previous[j - 1];
    }
    previous.swap(current);
  }
  u128 answer = 0, ppower = 1;
  for (int j = 0; j <= d; ++j) {
    answer += previous[j] * ppower;
    ppower *= p;
  }
  return answer > numeric_limits<u64>::max()
      ? numeric_limits<u64>::max() : (u64)answer;
}

int main() {
  constexpr int M = 100'000'000, N = 100'000'000, T = 15;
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
  u64 eligible = 0, active = 0, tested = 0;
  for (int m = 2; m <= M; ++m) {
    int x = m;
    u128 Dv = 1;
    bool ok = true;
    while (x > 1) {
      int p = spf[x];
      if (p % 3 != 1) { ok = false; break; }
      int exponent = 0;
      while (x % p == 0) { x /= p; ++exponent; }
      u64 local_sum = elementary_subspace_sum(p, exponent);
      if (local_sum == numeric_limits<u64>::max() ||
          Dv > ((u128)6 * m * N) / local_sum) {
        ok = false; break;
      }
      Dv *= local_sum;
    }
    if (!ok) continue;
    ++eligible;

    u64 q = 3;
    for (int t = 1; t <= T; ++t, q *= 3) {
      // D(H) = D(V)*sigma(3^(t-1)) + |V|*3^t.
      // Clearing the denominator gives sigma(n)/n = a/b.
      u128 aa = (u128)4 * m * q;
      u128 bb = (u128)2 * m * q + Dv * (q - 1);
      // Reduce before applying the denominator bound. Since gcd(aa,bb)≤aa,
      // bb>aa*N safely implies that the reduced denominator exceeds N.
      if (bb > aa * (u128)N) continue;
      u128 g = gcd128(aa, bb);
      u128 ar = aa / g, br = bb / g;
      if (br > N || ar > numeric_limits<u64>::max()) continue;
      u64 a = (u64)ar, b = (u64)br;
      if (a <= b || b % 2 == 0 || b % 3 == 0) continue;
      ++active;

      // gcd(a,b)=1 and b*sigma(n)=a*n imply b | n.
      for (u64 n = b; n <= N; n += b) {
        if (!(n & 1) || n % 3 == 0) continue;
        ++tested;
        if ((u128)sigma[n] * b == (u128)a * n)
          hits.emplace_back(m, t, n, a, b, (u64)Dv);
      }
    }
  }
  cerr << "eligible=" << eligible << " active(m,t)=" << active
       << " tested=" << tested << " hits=" << hits.size() << "\n";
  for (auto [m, t, n, a, b, dv] : hits)
    cout << m << " t=" << t << " n=" << n << " target=" << a << "/" << b
         << " D(V)=" << dv << "\n";
}
