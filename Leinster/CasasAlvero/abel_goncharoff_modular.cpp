#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using u64 = uint64_t;

// Both moduli are prime. Their product is about 2.147e18.
// For degrees 2 through 9 this is strictly larger than 2*C_n.
constexpr uint32_t P1 = 2147483647U; // 2^31 - 1 (Mersenne prime)
constexpr uint32_t P2 = 1000000007U;

inline uint32_t mulm(uint32_t a, uint32_t b, uint32_t p) {
    return static_cast<uint64_t>(a) * b % p;
}
inline uint32_t addm(uint32_t a, uint32_t b, uint32_t p) {
    uint32_t x = a + b;
    return x >= p ? x - p : x;
}
inline uint32_t subm(uint32_t a, uint32_t b, uint32_t p) {
    return a >= b ? a - b : a + p - b;
}
uint32_t powm(uint32_t a, uint64_t e, uint32_t p) {
    uint32_t r = 1;
    while (e) {
        if (e & 1) r = mulm(r, a, p);
        a = mulm(a, a, p);
        e >>= 1;
    }
    return r;
}

struct Mat {
    uint32_t a[10][10]{};
    uint32_t det = 1;
    uint32_t pivot = 1;
    bool active = true;
    int sign = 1;
};

// Build the integer Jacobian matrix modulo p. The divisions by k+1 in the
// iterated-integral recurrence are multiplication by inverses modulo p.
void buildmat(int n, const int w[10], uint32_t p,
              const uint32_t invsmall[12], Mat &M) {
    int m = n - 1;
    uint32_t alpha[10] = {};
    alpha[1] = 1;
    alpha[2] = 0;
    for (int k = 3; k <= n; ++k) alpha[k] = k - 1;

    uint32_t f[12] = {}, fg[12][10] = {};
    uint32_t fact = 1;
    for (int i = 2; i <= n + 1; ++i) fact = mulm(fact, i, p);
    f[0] = fact;
    int flen = 1;

    for (int i = n; i >= 0; --i) {
        uint32_t gamma = 0;
        int dcol = -1;
        if (i > 0) {
            int lab = w[i - 1];
            gamma = alpha[lab];
            if (lab >= 2) dcol = lab - 2;
        }
        uint32_t gp[12];
        gp[0] = 1;
        for (int k = 1; k <= n + 1; ++k)
            gp[k] = mulm(gp[k - 1], gamma, p);

        uint32_t nf[12] = {}, ng[12][10] = {};
        for (int k = 0; k < flen; ++k) {
            uint32_t id = invsmall[k + 1];
            nf[k + 1] = mulm(f[k], id, p);
            nf[0] = subm(nf[0], mulm(mulm(f[k], gp[k + 1], p), id, p), p);
            for (int j = 0; j < m; ++j) {
                ng[k + 1][j] = mulm(fg[k][j], id, p);
                uint32_t term = mulm(mulm(fg[k][j], gp[k + 1], p), id, p);
                if (j == dcol) term = addm(term, mulm(f[k], gp[k], p), p);
                ng[0][j] = subm(ng[0][j], term, p);
            }
        }
        for (int k = 0; k < flen + 1; ++k) {
            f[k] = nf[k];
            for (int j = 0; j < m; ++j) fg[k][j] = ng[k][j];
        }
        ++flen;
    }

    uint32_t pc[12] = {}, pg[12][10] = {};
    pc[0] = 1;
    int plen = 1;
    for (int k = 1; k <= n; ++k) {
        uint32_t a = alpha[k], np[12] = {}, npg[12][10] = {};
        for (int j = 0; j < plen; ++j) {
            np[j] = subm(np[j], mulm(a, pc[j], p), p);
            np[j + 1] = addm(np[j + 1], pc[j], p);
            for (int r = 0; r < m; ++r) {
                uint32_t da = (k == r + 2) ? 1 : 0;
                uint32_t term = addm(mulm(da, pc[j], p), mulm(a, pg[j][r], p), p);
                npg[j][r] = subm(npg[j][r], term, p);
                npg[j + 1][r] = addm(npg[j + 1][r], pg[j][r], p);
            }
        }
        for (int j = 0; j < plen + 1; ++j) {
            pc[j] = np[j];
            for (int r = 0; r < m; ++r) pg[j][r] = npg[j][r];
        }
        ++plen;
    }

    for (int i = 0; i < n; ++i) {
        M.a[i][0] = subm(f[i + 1], pc[i], p);
        for (int j = 0; j < m; ++j)
            M.a[i][j + 1] = subm(fg[i + 1][j], pg[i][j], p);
    }
}

// Gaussian elimination for a batch of matrices. At each pivot stage, all
// nonzero pivots are inverted together (one modular inversion per batch).
void eliminate_batch(std::vector<Mat> &ms, int n, uint32_t p) {
    size_t B = ms.size();
    std::vector<uint32_t> pref(B + 1), invp(B);
    for (int k = 0; k < n; ++k) {
        pref[0] = 1;
        for (size_t i = 0; i < B; ++i) {
            auto &M = ms[i];
            if (M.active) {
                int r = k;
                while (r < n && M.a[r][k] == 0) ++r;
                if (r == n) {
                    M.active = false;
                    M.det = 0;
                    M.pivot = 1;
                } else {
                    if (r != k) {
                        for (int j = 0; j < n; ++j) std::swap(M.a[r][j], M.a[k][j]);
                        M.sign = -M.sign;
                    }
                    M.pivot = M.a[k][k];
                    M.det = mulm(M.det, M.pivot, p);
                }
            }
            pref[i + 1] = mulm(pref[i], M.active ? M.pivot : 1, p);
        }

        uint32_t invtotal = powm(pref[B], p - 2, p);
        for (size_t ii = B; ii-- > 0;) {
            auto &M = ms[ii];
            uint32_t piv = M.active ? M.pivot : 1;
            invp[ii] = mulm(invtotal, pref[ii], p);
            invtotal = mulm(invtotal, piv, p);
        }

        for (size_t i = 0; i < B; ++i) {
            auto &M = ms[i];
            if (!M.active || k == n - 1) continue;
            uint32_t ip = invp[i];
            for (int r = k + 1; r < n; ++r) {
                if (M.a[r][k] == 0) continue;
                uint32_t f = mulm(M.a[r][k], ip, p);
                for (int c = k + 1; c < n; ++c)
                    M.a[r][c] = subm(M.a[r][c], mulm(f, M.a[k][c], p), p);
                M.a[r][k] = 0;
            }
        }
    }
    for (auto &M : ms)
        if (M.active && M.sign < 0 && M.det) M.det = p - M.det;
}

// Return the representative in [0, P1*P2) with the supplied residues.
uint64_t crt(uint32_t a, uint32_t b) {
    static const uint32_t inv = powm(P1 % P2, P2 - 2, P2);
    uint32_t t = mulm(subm(b, a % P2, P2), inv, P2);
    return static_cast<uint64_t>(a) + static_cast<uint64_t>(P1) * t;
}

// C_n = (n-1)! * product_{k=1}^{n-3} k!.
uint64_t bound(int n) {
    uint64_t x = 1;
    for (int i = 2; i <= n - 1; ++i) x *= i;
    for (int k = 1; k <= n - 3; ++k)
        for (int i = 2; i <= k; ++i) x *= i;
    return x;
}

// Compute Delta_word modulo p for the consecutive base-n encoded words
// whose integer codes lie in [start, start+count).
std::vector<uint32_t> runprime(int n, uint64_t start, uint64_t count, uint32_t p) {
    uint32_t invsmall[12];
    for (int k = 1; k <= n + 1; ++k) invsmall[k] = powm(k, p - 2, p);
    std::vector<uint32_t> res(count);
    const size_t BS = 4096;
    for (uint64_t off = 0; off < count; off += BS) {
        size_t B = std::min<uint64_t>(BS, count - off);
        std::vector<Mat> ms(B);
        for (size_t i = 0; i < B; ++i) {
            uint64_t x = start + off + i;
            int w[10];
            w[0] = 1;
            for (int j = 1; j < n; ++j) {
                w[j] = x % n + 1;
                x /= n;
            }
            buildmat(n, w, p, invsmall, ms[i]);
        }
        eliminate_batch(ms, n, p);
        for (size_t i = 0; i < B; ++i) res[off + i] = ms[i].det;
    }
    return res;
}

int main(int argc, char **argv) {
    if (argc > 1 && std::string(argv[1]) == "--help") {
        std::cout << "usage: abel_goncharoff_modular N [START [COUNT]]\n"
                  << "N=2,...,9; words are j=(1,j_2,...,j_N), encoded in base N.\n"
                  << "For N=9, use chunks (for example COUNT=1000000).\n";
        return 0;
    }
    const int n = argc > 1 ? std::stoi(argv[1]) : 8;
    if (n < 2 || n > 9) {
        std::cerr << "N must lie between 2 and 9\n";
        return 1;
    }

    uint64_t total = 1;
    for (int i = 0; i < n - 1; ++i) total *= n;
    const uint64_t start = argc > 2 ? std::stoull(argv[2]) : 0;
    const uint64_t count = argc > 3 ? std::stoull(argv[3]) : total - start;
    if (start > total || count == 0 || count > total - start) {
        std::cerr << "invalid START/COUNT range\n";
        return 1;
    }

    const uint64_t C = bound(n);
    const uint64_t modulus = static_cast<uint64_t>(P1) * P2;
    if (modulus <= 2 * C) {
        std::cerr << "CRT modulus is not large enough for this degree\n";
        return 2;
    }

    const auto residues1 = runprime(n, start, count, P1);
    const auto residues2 = runprime(n, start, count, P2);

    uint64_t certified = 0;
    uint64_t ambiguous = 0;
    uint64_t min_centered_abs = ~uint64_t(0);
    std::vector<uint64_t> ambiguous_codes;
    std::vector<uint64_t> equality_candidates;

    for (uint64_t offset = 0; offset < count; ++offset) {
        const uint64_t code = start + offset;
        const uint64_t residue = crt(residues1[offset], residues2[offset]);
        const int64_t centered = residue > modulus / 2
            ? static_cast<int64_t>(residue - modulus)
            : static_cast<int64_t>(residue);
        const uint64_t magnitude = centered < 0
            ? static_cast<uint64_t>(-(centered + 1)) + 1
            : static_cast<uint64_t>(centered);

        if (magnitude >= C) {
            ++certified;
        } else {
            ++ambiguous;
            ambiguous_codes.push_back(code);
        }
        if (magnitude == C) equality_candidates.push_back(code);
        min_centered_abs = std::min(min_centered_abs, magnitude);
    }

    std::cout << "n=" << n << " start=" << start << " count=" << count
              << " total=" << total << " C_n=" << C
              << " CRT_modulus=" << modulus
              << " certified=" << certified
              << " ambiguous=" << ambiguous
              << " min_centered_residue_abs=" << min_centered_abs << "\n";

    for (uint64_t code : ambiguous_codes) {
        uint64_t x = code;
        std::cout << "ambiguous code=" << code << " word=1";
        for (int j = 1; j < n; ++j) {
            std::cout << (x % n + 1);
            x /= n;
        }
        std::cout << " residues=" << residues1[code - start]
                  << "," << residues2[code - start] << "\n";
    }

    std::cout << "centered_equality_candidates=" << equality_candidates.size() << "\n";
    for (uint64_t code : equality_candidates) {
        uint64_t x = code;
        std::cout << "equality_candidate code=" << code << " word=1";
        for (int j = 1; j < n; ++j) {
            std::cout << (x % n + 1);
            x /= n;
        }
        std::cout << "\n";
    }
}
