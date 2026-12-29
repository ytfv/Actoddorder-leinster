#!/usr/bin/env python3
"""Exact diagonal elimination for B=A+diag(d), over GF(2).

Input JSON: {"A": [[0, ...], ...], "a": [0, ...]}.
Output is either a diagonal d with direct verification of B^2=B and Ba=0,
or a small, independently checkable obstruction certificate.

Run:
    python3 idempotent_diagonal_elimination.py --self-test

The self-test exhaustively compares this algorithm with brute-force diagonal
search for every symmetric zero-diagonal A and every even-weight a through
matrix order five.
"""
from __future__ import annotations

import argparse
import json
import sys
from itertools import combinations


def parity(values):
    return (values if isinstance(values, int) else sum(values)) & 1


def dot_parity(x, y):
    return parity(a * b for a, b in zip(x, y))


def direct_check(A, a, d):
    n = len(A)
    B = [[A[i][j] ^ (d[i] if i == j else 0)
          for j in range(n)] for i in range(n)]
    B2 = [[dot_parity(B[i], [B[k][j] for k in range(n)])
           for j in range(n)] for i in range(n)]
    Ba = [dot_parity(B[i], a) for i in range(n)]
    return B, B2 == B and not any(Ba)


def _tree_path(i, j, parent, parent_label):
    """Return tree path i..j and the edge labels in that order."""
    ci, li = [i], []
    x = i
    while parent[x] is not None:
        li.append(parent_label[x])
        x = parent[x]
        ci.append(x)
    cj, lj = [j], []
    x = j
    while parent[x] is not None:
        lj.append(parent_label[x])
        x = parent[x]
        cj.append(x)
    where_i = {v: k for k, v in enumerate(ci)}
    lca_j = next(k for k, v in enumerate(cj) if v in where_i)
    lca = cj[lca_j]
    i_end = where_i[lca]
    nodes = ci[:i_end + 1] + list(reversed(cj[:lca_j]))
    labels = li[:i_end] + list(reversed(lj[:lca_j]))
    return nodes, labels


def analyze(A, a):
    n = len(A)
    if len(a) != n or any(len(row) != n for row in A):
        raise ValueError("A must be n-by-n and a must have length n")
    A = [[int(x) & 1 for x in row] for row in A]
    a = [int(x) & 1 for x in a]
    for i in range(n):
        if A[i][i]:
            raise ValueError("A must have zero diagonal")
        for j in range(n):
            if A[i][j] != A[j][i]:
                raise ValueError("A must be symmetric")

    # Diagonal entries of (A+diag(d))^2=(A+diag(d)) force A*1=0.
    for i in range(n):
        neighbors = [j for j in range(n) if A[i][j]]
        if len(neighbors) & 1:
            return {
                "ok": False, "reason": "odd_interlacement_degree",
                "certificate": {"vertex": i, "neighbors": neighbors}
            }

    # (A+diag(d))*a=0 pins d_i on supp(a), and forces (Aa)_i=0 off supp(a).
    fixed = {}
    for i in range(n):
        mixed_neighbors = [j for j in range(n) if A[i][j] and a[j]]
        value = len(mixed_neighbors) & 1
        if a[i]:
            fixed[i] = value
        elif value:
            return {
                "ok": False, "reason": "self_mixed_parity",
                "certificate": {"vertex": i, "mixed_neighbors": mixed_neighbors}
            }

    # For i != j, (B^2)_ij=A_i.A_j+A_ij(d_i+d_j).
    # Nonedges need even common-neighbor parity; edges prescribe
    # d_i+d_j=1+(A^2)_ij.
    constraints = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            common = [k for k in range(n) if A[i][k] and A[j][k]]
            if not A[i][j]:
                if len(common) & 1:
                    return {
                        "ok": False, "reason": "odd_common_neighbors_on_nonedge",
                        "certificate": {"i": i, "j": j, "common_neighbors": common}
                    }
            else:
                label = 1 ^ (len(common) & 1)
                constraints[i].append((j, label))
                constraints[j].append((i, label))

    # Solve the signed graph equations by a spanning forest.
    d = [None] * n
    parent = [None] * n
    parent_label = [0] * n
    for root in range(n):
        if d[root] is not None:
            continue
        d[root] = 0
        stack = [root]
        component = []
        while stack:
            i = stack.pop()
            component.append(i)
            for j, label in constraints[i]:
                required = d[i] ^ label
                if d[j] is None:
                    d[j] = required
                    parent[j] = i
                    parent_label[j] = label
                    stack.append(j)
                elif d[j] != required:
                    path, path_labels = _tree_path(i, j, parent, parent_label)
                    cycle = path + [i]
                    cycle_labels = path_labels + [label]
                    return {
                        "ok": False, "reason": "odd_signed_cycle",
                        "certificate": {
                            "closed_cycle": cycle,
                            "edge_labels": cycle_labels,
                            "xor_of_edge_labels": parity(cycle_labels)
                        }
                    }

        implied_root_values = {fixed[i] ^ d[i] for i in component if i in fixed}
        if len(implied_root_values) > 1:
            pins = [i for i in component if i in fixed]
            u, v = next((u, v) for u, v in combinations(pins, 2)
                        if (fixed[u] ^ d[u]) != (fixed[v] ^ d[v]))
            path, path_labels = _tree_path(u, v, parent, parent_label)
            return {
                "ok": False, "reason": "mixed_pins_conflict",
                "certificate": {
                    "pin_vertices": [u, v],
                    "pin_values": [fixed[u], fixed[v]],
                    "path": path,
                    "path_label_xor": parity(path_labels)
                }
            }
        if implied_root_values:
            flip = next(iter(implied_root_values))
            for i in component:
                d[i] ^= flip

    d = [int(x) for x in d]
    B, verified = direct_check(A, a, d)
    if not verified:
        raise AssertionError("derived diagonal failed direct matrix verification")
    return {
        "ok": True, "diagonal": d, "B": B,
        "verification": "directly checked B^2=B and Ba=0"
    }


def brute_force(A, a):
    n = len(A)
    for mask in range(1 << n):
        d = [(mask >> i) & 1 for i in range(n)]
        _, ok = direct_check(A, a, d)
        if ok:
            return d
    return None


def verify_failure_certificate(A, a, result):
    """Independently check each emitted obstruction using only A and a."""
    n = len(A)
    reason = result["reason"]
    cert = result["certificate"]
    if reason == "odd_interlacement_degree":
        i = cert["vertex"]
        return (parity(A[i]) == 1 and
                cert["neighbors"] == [j for j in range(n) if A[i][j]])
    if reason == "self_mixed_parity":
        i = cert["vertex"]
        expected = [j for j in range(n) if A[i][j] and a[j]]
        return (not a[i] and parity(len(expected)) == 1 and
                cert["mixed_neighbors"] == expected)
    if reason == "odd_common_neighbors_on_nonedge":
        i, j = cert["i"], cert["j"]
        expected = [k for k in range(n) if A[i][k] and A[j][k]]
        return (not A[i][j] and parity(len(expected)) == 1 and
                cert["common_neighbors"] == expected)
    if reason == "odd_signed_cycle":
        cyc, labels = cert["closed_cycle"], cert["edge_labels"]
        if len(cyc) != len(labels) + 1 or cyc[0] != cyc[-1]:
            return False
        expected = []
        for i, j in zip(cyc, cyc[1:]):
            if not A[i][j]:
                return False
            common = parity(A[i][k] * A[j][k] for k in range(n))
            expected.append(1 ^ common)
        return labels == expected and parity(labels) == 1
    if reason == "mixed_pins_conflict":
        u, v = cert["pin_vertices"]
        values = cert["pin_values"]
        path = cert["path"]
        if not a[u] or not a[v] or len(path) < 2:
            return False
        if path[0] != u or path[-1] != v:
            return False
        path_xor = 0
        for i, j in zip(path, path[1:]):
            if not A[i][j]:
                return False
            common = parity(A[i][k] * A[j][k] for k in range(n))
            path_xor ^= 1 ^ common
        expected_values = [parity(A[x][k] * a[k] for k in range(n))
                           for x in (u, v)]
        return (values == expected_values and path_xor == cert["path_label_xor"]
                and (values[0] ^ values[1]) != path_xor)
    return False


def self_test():
    comparisons = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for graph_mask in range(1 << len(pairs)):
            A = [[0] * n for _ in range(n)]
            for bit, (i, j) in enumerate(pairs):
                A[i][j] = A[j][i] = (graph_mask >> bit) & 1
            for a_mask in range(1 << n):
                a = [(a_mask >> i) & 1 for i in range(n)]
                if parity(a):
                    continue  # figure-eight root vectors have even support
                result = analyze(A, a)
                slow = brute_force(A, a) is not None
                if result["ok"] != slow:
                    raise AssertionError((n, graph_mask, a, result, slow))
                if not result["ok"] and not verify_failure_certificate(A, a, result):
                    raise AssertionError(("bad certificate", n, graph_mask, a, result))
                comparisons += 1
    print(json.dumps({
        "status": "PASS",
        "exhaustive_comparisons": comparisons,
        "largest_order": 5,
        "matrices": "all symmetric zero-diagonal GF(2) matrices",
        "root_vectors": "all even-weight vectors",
        "failure_certificates": "all independently replayed"
    }, sort_keys=True))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    data = json.load(sys.stdin)
    print(json.dumps(analyze(data["A"], data["a"]), sort_keys=True))


if __name__ == "__main__":
    main()
