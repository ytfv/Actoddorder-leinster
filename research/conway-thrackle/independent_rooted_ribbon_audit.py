#!/usr/bin/env python3
"""Independent exhaustive audit of the rooted interlacement/ribbon criterion.

This deliberately does not import or translate the repository's JS matrix solver.
It builds the interlacement matrix directly from a double-occurrence word, builds
an orientable ribbon rotation system from dart permutations, and compares the
sphere test against B^2=B, B a=0, and the augmented root scalar a^T a=0.
"""


def rooted_words(c):
    """Canonical double-occurrence words with root label c first.

    Chords are labelled in order of first appearance; root may close at any
    later position. This yields (2c+1)!! words.
    """
    out = []

    def rec(word, opened, next_label):
        if len(word) == 2 * (c + 1):
            if not opened:
                out.append(tuple(word))
            return
        for x in tuple(opened):
            new_open = list(opened)
            new_open.remove(x)
            rec(word + [x], new_open, next_label)
        if next_label < c:
            rec(word + [next_label], opened + [next_label], next_label + 1)

    rec([c], [c], 0)
    return out


def word_data(word, c):
    pos = [[] for _ in range(c + 1)]
    for t, x in enumerate(word):
        pos[x].append(t)
    A = [[0] * c for _ in range(c)]
    for i in range(c):
        x, y = pos[i]
        lo, hi = sorted((x, y))
        for j in range(c):
            if i != j:
                A[i][j] = sum(lo < z < hi for z in pos[j]) & 1
    a = [sum(lo < z < hi for z in pos[c]) & 1
         for lo, hi in [sorted(pos[i]) for i in range(c)]]
    bit = 0
    pre = [0] * len(word)
    for t, x in enumerate(word):
        pre[t] = bit
        if x != c:
            bit ^= 1
    return pos, A, a, pre


def matrix_certificate(A, a, d):
    """Check B^2=B, Ba=0, and the augmented scalar a^T a=0."""
    c = len(A)
    if sum(a) & 1:
        return False
    B = [row[:] for row in A]
    for i in range(c):
        B[i][i] ^= d[i]
    for i in range(c):
        for j in range(c):
            v = 0
            for k in range(c):
                v ^= B[i][k] & B[k][j]
            if v != B[i][j]:
                return False
    for i in range(c):
        v = 0
        for j in range(c):
            v ^= B[i][j] & a[j]
        if v:
            return False
    return True


def ribbon_faces(word, c, signs):
    """Count faces by cycles of rotation-after-edge-reversal on darts."""
    n = len(word)
    pos = [[] for _ in range(c + 1)]
    for t, x in enumerate(word):
        pos[x].append(t)

    nd = 2 * n
    alpha = [-1] * nd
    for t in range(n):
        out_t = 2 * t
        in_next = 2 * ((t + 1) % n) + 1
        alpha[out_t] = in_next
        alpha[in_next] = out_t

    rot = [-1] * nd

    def install_rotation(darts):
        for k, dart in enumerate(darts):
            rot[dart] = darts[(k + 1) % len(darts)]

    r0, r1 = pos[c]
    install_rotation([2 * r0, 2 * r1 + 1, 2 * r1, 2 * r0 + 1])

    for i in range(c):
        u, v = pos[i]
        o1, o2 = 2 * u, 2 * v
        in1, in2 = o1 + 1, o2 + 1
        if signs[i]:
            install_rotation([o1, o2, in1, in2])
        else:
            install_rotation([o1, in2, in1, o2])

    assert all(x >= 0 for x in alpha) and all(x >= 0 for x in rot)
    seen = [False] * nd
    faces = 0
    for start in range(nd):
        if seen[start]:
            continue
        faces += 1
        d = start
        while not seen[d]:
            seen[d] = True
            d = rot[alpha[d]]
        assert d == start
    return faces


def audit_one(c):
    words = rooted_words(c)
    expected_words = 1
    for k in range(1, 2 * c + 2, 2):
        expected_words *= k
    assert len(words) == expected_words, (c, len(words), expected_words)

    positive_words = planar_pairs = matrix_pairs = 0
    mismatches = []
    for word in words:
        pos, A, a, pre = word_data(word, c)
        found_planar = found_matrix = False
        for s in range(1 << c):
            signs = [(s >> i) & 1 for i in range(c)]
            d = [signs[i] ^ pre[pos[i][0]] for i in range(c)]
            matrix_ok = matrix_certificate(A, a, d)
            F = ribbon_faces(word, c, signs)
            planar = (F == c + 3)
            matrix_pairs += matrix_ok
            planar_pairs += planar
            found_planar |= planar
            found_matrix |= matrix_ok
            if planar != matrix_ok and len(mismatches) < 3:
                mismatches.append((word, signs, d, F, matrix_ok))
        positive_words += found_planar
        if found_planar != found_matrix and len(mismatches) < 3:
            mismatches.append((word, "existence mismatch"))
    return {
        "ordinary_crossings": c,
        "rooted_words": len(words),
        "planar_words": positive_words,
        "planar_rotation_assignments": planar_pairs,
        "matrix_certificate_assignments": matrix_pairs,
        "mismatches": mismatches,
    }


def root_scalar_guard():
    """Show why a^T a=0 cannot be dropped for arbitrary rooted words."""
    c, word = 1, (1, 0, 1, 0)
    pos, A, a, _ = word_data(word, c)
    d = [0]
    B = A[0][0] ^ d[0]
    faces = ribbon_faces(word, c, [0])
    return {
        "word": word,
        "A": A,
        "a": a,
        "D": d,
        "B2_and_Ba_hold_without_scalar": (B == 0 and B * a[0] == 0),
        "a_dot_a": sum(a) & 1,
        "faces": faces,
        "sphere_faces_required": c + 3,
    }


if __name__ == "__main__":
    for c in range(6):
        print(audit_one(c))
    print({"root_scalar_guard": root_scalar_guard()})
