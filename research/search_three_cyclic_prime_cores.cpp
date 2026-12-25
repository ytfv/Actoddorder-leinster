#include <bits/stdc++.h>
using namespace std;
using u64 = uint64_t;

static u64 gcd64(u64 a, u64 b) {
  while (b) {
    u64 r = a % b;
    a = b;
    b = r;
  }
  return a;
}

struct Key {
  u64 numerator, denominator;
  bool operator==(const Key& other) const {
    return numerator == other.numerator &&
           denominator == other.denominator;
  }
};

struct KeyHash {
  size_t operator()(const Key& key) const {
    size_t a = hash<u64>{}(key.numerator);
    size_t b = hash<u64>{}(key.denominator);
    return a ^ (b + 0x9e3779b97f4a7c15ULL + (a << 6) + (a >> 2));
  }
};

struct Core {
  int p, q;
  u64 order, normal_sum;
  Key ratio; // normal_sum / order, in lowest terms
};

int main() {
  constexpr u64 LIMIT = 38886939;
  // In a pairwise-coprime triple, the other two core orders are at least
  // 21 and 55, so no individual core can exceed this bound.
  constexpr u64 CORE_LIMIT = LIMIT / (21 * 55);

  vector<bool> prime(CORE_LIMIT + 1, true);
  prime[0] = prime[1] = false;
  for (u64 p = 2; p * p <= CORE_LIMIT; ++p)
    if (prime[p])
      for (u64 j = p * p; j <= CORE_LIMIT; j += p)
        prime[j] = false;

  vector<int> primes;
  for (int p = 2; p <= (int)CORE_LIMIT; ++p)
    if (prime[p]) primes.push_back(p);

  // H(p,q) = C_q semidirect C_p, with faithful action p | q-1.
  // Its order is pq and its normal-subgroup order sum is 1+q+pq.
  vector<Core> cores;
  for (int p : primes) {
    if (p == 2) continue; // odd-order groups only
    for (int q : primes) {
      if (q <= p) continue;
      u64 order = (u64)p * q;
      if (order > CORE_LIMIT) break;
      if ((q - 1) % p != 0) continue;
      u64 normal_sum = 1 + (u64)q + order;
      u64 g = gcd64(normal_sum, order);
      cores.push_back({p, q, order, normal_sum,
                       {normal_sum / g, order / g}});
    }
  }

  unordered_map<Key, vector<int>, KeyHash> by_ratio;
  for (int i = 0; i < (int)cores.size(); ++i)
    by_ratio[cores[i].ratio].push_back(i);

  // Compute the exact minimum order product of a pairwise-coprime
  // triple in the complete core list. The core list is complete for every
  // triple below LIMIT: any disjoint pair has order product >= 21*55.
  vector<Core> ordered = cores;
  sort(ordered.begin(), ordered.end(),
       [](const Core& a, const Core& b) { return a.order < b.order; });
  u64 min_triple_product = numeric_limits<u64>::max();
  for (size_t i = 0; i + 2 < ordered.size(); ++i) {
    for (size_t j = i + 1; j + 1 < ordered.size(); ++j) {
      if (gcd64(ordered[i].order, ordered[j].order) != 1) continue;
      for (size_t k = j + 1; k < ordered.size(); ++k) {
        u64 product = ordered[i].order * ordered[j].order *
                      ordered[k].order;
        if (product >= min_triple_product) break;
        if (gcd64(ordered[i].order, ordered[k].order) == 1 &&
            gcd64(ordered[j].order, ordered[k].order) == 1)
          min_triple_product = product;
      }
    }
  }
  if (min_triple_product == numeric_limits<u64>::max()) return 2;
  const u64 correction_limit = LIMIT / min_triple_product;
  vector<u64> sigma(correction_limit + 1);
  for (u64 d = 1; d <= correction_limit; ++d)
    for (u64 n = d; n <= correction_limit; n += d)
      sigma[n] += d;

  u64 pair_checks = 0, ratio_lookups = 0;
  u64 matching_third_cores = 0, admissible_triples = 0;
  vector<tuple<int, int, int, int, u64>> hits;

  // For a correction n, sigma(n)/n = 2/(R1 R2 R3), where
  // Ri = D(Hi)/|Hi|.  Thus R1 R2 R3 = 2n/sigma(n).
  for (u64 n = 1; n <= CORRECTION_LIMIT; n += 2) {
    if (n % 3 == 0 || n % 7 == 0) continue;
    u64 target_num = 2 * n, target_den = sigma[n];
    u64 target_gcd = gcd64(target_num, target_den);
    target_num /= target_gcd;
    target_den /= target_gcd;

    for (int i = 0; i < (int)cores.size(); ++i) {
      const Core& a = cores[i];
      for (int j = i + 1; j < (int)cores.size(); ++j) {
        const Core& b = cores[j];

        // Full-order coprimality is the Goursat splitting hypothesis.
        if (gcd64(a.order, b.order) != 1) continue;
        ++pair_checks;

        // Required third ratio = target / (R_a R_b).
        u64 numerator =
            target_num * a.ratio.denominator * b.ratio.denominator;
        u64 denominator =
            target_den * a.ratio.numerator * b.ratio.numerator;
        u64 g = gcd64(numerator, denominator);
        Key required{numerator / g, denominator / g};
        ++ratio_lookups;

        auto it = by_ratio.find(required);
        if (it == by_ratio.end()) continue;

        for (int k : it->second) {
          if (k <= j) continue;
          const Core& c = cores[k];
          if (gcd64(a.order, c.order) != 1 ||
              gcd64(b.order, c.order) != 1)
            continue;
          ++matching_third_cores;

          u64 core_product = a.order * b.order * c.order;
          if (core_product > LIMIT / n) continue;
          // The correction must be coprime to the full core product.
          if (gcd64(n, core_product) != 1) continue;
          ++admissible_triples;
          hits.emplace_back(i, j, k, (int)n, core_product);
        }
      }
    }
  }

  cout << "cores=" << cores.size()
       << " core_order_bound=" << CORE_LIMIT
       << " minimum_disjoint_triple_order=" << min_triple_product
       << " correction_bound=" << correction_limit
       << " pair_checks=" << pair_checks
       << " ratio_lookups=" << ratio_lookups
       << " matching_third_cores=" << matching_third_cores
       << " admissible_triples=" << admissible_triples
       << " exact_hits=" << hits.size() << "\n";

  for (auto [i, j, k, n, core_product] : hits) {
    const Core& a = cores[i];
    const Core& b = cores[j];
    const Core& c = cores[k];
    cout << "(" << a.p << "," << a.q << ") "
         << "(" << b.p << "," << b.q << ") "
         << "(" << c.p << "," << c.q << ") "
         << "correction=" << n
         << "total_order=" << core_product * (u64)n << "\n";
  }
}
