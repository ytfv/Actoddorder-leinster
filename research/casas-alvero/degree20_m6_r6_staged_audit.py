#!/usr/bin/env python3
"""Staged exact audit of the degree-20, multiplicity-six, r=6 branch.

Requires numpy. Uses:
  * the exact two-prime witness-pattern sieve;
  * exact sparse centroid polynomials over F_19;
  * scaled-root labels in {0} union mu_13;
  * exact cyclotomic evaluation by 13 coefficient buckets.

The only support-5/6 quadratic cases are treated by their explicit
zero-sum coefficient partitions. The program asserts that every branch
is eliminated; a stalled or high-degree branch is reported as unresolved.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from math import comb

import numpy as np

from degree20_multiplicity_sieve import (
    coefficients_from_witnesses,
    five_adic_labels,
    sieve,
)
from degree20_m6_linear_test import e_polynomial


P = 19
M = 6
J5 = (6, 7, 10, 12, 13, 16)
J6 = (6, 7, 10, 13, 16)


def newly_supported_variables(support, assignment):
    """Return support variables not already fixed to zero or a root class."""
    return tuple(k for k in support if k not in assignment)


def lowest_form(E):
    if not E:
        return None, {}
    degree = min(sum(m) for m in E)
    return degree, {m: c for m, c in E.items() if sum(m) == degree}


def lowest_linear_form(variables, E):
    degree, F = lowest_form(E)
    if degree != 1:
        raise AssertionError(f"expected linear initial form, got degree {degree}")
    form = {}
    for monomial, coefficient in F.items():
        j = monomial.index(1)
        form[variables[j]] = coefficient % P
    if len(form) > 5:
        raise AssertionError("linear support unexpectedly exceeds five")
    return form


def substitute_assignment(variables, E, assignment):
    """Set zero-labelled variables to zero and merge equal nonzero roots."""
    position = {k: j for j, k in enumerate(variables)}
    groups = defaultdict(list)
    for k, value in assignment.items():
        if value is not None:
            groups[value].append(k)
    representative = {
        k: min(group)
        for group in groups.values()
        for k in group
    }
    out = {}
    for monomial, coefficient in E.items():
        if any(monomial[position[k]] for k, value in assignment.items() if value is None):
            continue
        target = [0] * len(variables)
        for j, exponent in enumerate(monomial):
            if exponent:
                k = variables[j]
                k = representative.get(k, k)
                target[position[k]] += exponent
        target = tuple(target)
        out[target] = (out.get(target, 0) + coefficient) % P
    return {m: c for m, c in out.items() if c}


def normalize_assignment(assignment):
    nonzero = [v for v in assignment.values() if v is not None]
    if not nonzero:
        return dict(assignment)
    shift = nonzero[0]
    return {
        k: (None if v is None else (v - shift) % 13)
        for k, v in assignment.items()
    }


def compatible_assignment(label, assignment):
    for k, value in assignment.items():
        if value is None and label[k] != 0:
            return False
    keys = list(assignment)
    for i, k in enumerate(keys):
        if assignment[k] is None:
            continue
        for ell in keys[i + 1:]:
            if assignment[ell] is not None and assignment[k] == assignment[ell]:
                if label[k] != label[ell]:
                    return False
    return True


def zero_sum_partitions(indices, coefficients, labels):
    """All partitions into same-label blocks whose coefficient sum is 0 mod 19."""
    if not indices:
        yield ()
        return
    first = min(indices)
    rest = [i for i in indices if i != first]
    blocks = []
    for mask in range(1 << len(rest)):
        block = (first,) + tuple(rest[j] for j in range(len(rest)) if (mask >> j) & 1)
        if len(block) < 2:
            continue
        if len({labels[i] for i in block}) != 1:
            continue
        if sum(coefficients[i] for i in block) % P == 0:
            blocks.append(block)
    for block in blocks:
        remaining = tuple(i for i in indices if i not in block)
        for tail in zero_sum_partitions(remaining, coefficients, labels):
            yield (block,) + tail


def first_form_assignments(support, coefficients, label):
    """Enumerate all zero/13th-root assignments solving the linear form."""
    mandatory = {i for i in support if label[i] != 0}
    optional = sorted(i for i in support if label[i] == 0)
    for mask in range(1 << len(optional)):
        nonzero = sorted(
            mandatory | {i for j, i in enumerate(optional) if (mask >> j) & 1}
        )
        for partition in zero_sum_partitions(nonzero, coefficients, label):
            for exponents in itertools.permutations(range(13), len(partition)):
                assignment = {i: None for i in support}
                for block, exponent in zip(partition, exponents):
                    for i in block:
                        assignment[i] = exponent
                yield assignment


def vectorized_partial_form(variables, F, base_assignment, new_variables, label):
    """Exact evaluation over F_19[zeta]/Phi_13 using exponent buckets."""
    domains = [
        ([-1] + list(range(13))) if label[k] == 0 else list(range(13))
        for k in new_variables
    ]
    rows = np.array(list(itertools.product(*domains)), dtype=np.int16)
    valid = np.ones(len(rows), dtype=bool)

    all_variables = list(base_assignment) + list(new_variables)

    def values_of(k):
        if k in base_assignment:
            value = base_assignment[k]
            return np.full(len(rows), -1 if value is None else value, dtype=np.int16)
        return rows[:, new_variables.index(k)]

    for i, k in enumerate(all_variables):
        left = values_of(k)
        for ell in all_variables[i + 1:]:
            right = values_of(ell)
            if label[k] != label[ell]:
                valid &= ~((left >= 0) & (right >= 0) & (left == right))

    buckets = np.zeros((len(rows), 13), dtype=np.int16)
    for monomial, coefficient in F.items():
        exponent = np.zeros(len(rows), dtype=np.int16)
        zero = np.zeros(len(rows), dtype=bool)
        for j, power in enumerate(monomial):
            if not power:
                continue
            value = values_of(variables[j])
            zero |= value < 0
            exponent = (exponent + np.where(value < 0, 0, power * value)) % 13
        active = np.nonzero(valid & ~zero)[0]
        buckets[active, exponent[active]] = (
            buckets[active, exponent[active]] + coefficient
        ) % P

    vanishes = valid & np.all(buckets == buckets[:, [0]], axis=1)
    return [tuple(int(v) for v in row) for row in rows[vanishes]]


def zero_sum_coefficient_subsets(coefficients):
    """All nonempty subsets whose coefficient sum is zero modulo 19."""
    indices = range(len(coefficients))
    return [
        subset
        for size in range(1, len(coefficients) + 1)
        for subset in itertools.combinations(indices, size)
        if sum(coefficients[i] for i in subset) % P == 0
    ]


def special_high_support(J, label):
    """Exact assignments solving either exceptional quadratic over F_19[zeta]."""
    out = []
    if J == J5:
        # Terms have coefficients (3, 8, 15, 11, 10):
        # 3*y8*y9, 8*y8^2, 15*y11^2, 11*y14^2, 10*y17^2.
        # The only nonempty zero-sum term subset is (8,11), i.e. indices (1,3).
        if zero_sum_coefficient_subsets((3, 8, 15, 11, 10)) != [(1, 3)]:
            raise AssertionError("unexpected support-five coefficient subsets")
        # Either every monomial vanishes, or terms 8*y8^2 and 11*y14^2
        # share one exponent; then y8=y14 and the other monomials force
        # y9=y11=y17=0.
        if all(label[k] == 0 for k in (8, 11, 14, 17)):
            out.append({8: None, 11: None, 14: None, 17: None})
        if label[9] == label[11] == label[17] == 0 and label[8] == label[14]:
            out.append({9: None, 11: None, 17: None, 8: 0, 14: 0})
        return out

    if J == J6:
        # Terms have coefficients (3,8,15,13,3,14):
        # 3*y8*y9, 8*y8^2, 15*y11^2, 13*y17*y18, 3*y17^2, 14*y14^2.
        # The only nonempty zero-sum term subsets are (0,3,4), (0,1,3,5),
        # and (1,3,4,5). The first two are impossible: their simultaneous
        # nonzero requirements force a term outside the subset to be nonzero.
        if zero_sum_coefficient_subsets((3, 8, 15, 13, 3, 14)) != [
            (0, 3, 4), (0, 1, 3, 5), (1, 3, 4, 5)
        ]:
            raise AssertionError("unexpected support-six coefficient subsets")
        # Thus either all monomials vanish (y8=y11=y14=y17=0), or the
        # last subset is the unique nonzero exponent class. In the latter
        # case y9=y11=0 and y8=y14=y17=y18.
        if all(label[k] == 0 for k in (8, 11, 14, 17)):
            out.append({8: None, 11: None, 14: None, 17: None})
        if label[9] == 0 and label[11] == 0 and label[8] == label[14] == label[17] == label[18]:
            out.append({
                9: None, 11: None, 8: 0, 14: 0, 17: 0, 18: 0,
            })
        return out

    raise AssertionError(f"unexpected large-support case {J}")


def constant_term_quotient(J):
    witnesses = {k: int(k in J) for k in range(M, 19)}
    b = coefficients_from_witnesses(M, witnesses, -1, None)
    total = sum(comb(20, i) * b[i] for i in range(M, 21))
    if total % (19**2):
        raise AssertionError("J did not pass the 19^2 centroid sieve")
    return total // (19**2)


def run_audit():
    base = sieve(M)
    J_sets = [
        tuple(row["J"])
        for row in base["kept_sets"]
        if row["first_unit_index"] == M and row["J"] and row["J"][0] == M
    ]
    if len(J_sets) != 182:
        raise AssertionError(f"expected 182 r=6 sets, got {len(J_sets)}")

    raw_labels = five_adic_labels(M)
    labels_by_J = {}
    for J in J_sets:
        labels_by_J[J] = [
            (c0, tuple(s))
            for c0, s in raw_labels
            if all(s[k - M] == c0 for k in J)
        ]

    polynomials = {J: e_polynomial(J) for J in J_sets}
    initial = defaultdict(set)
    passing_cases = set()
    passing_pairs = 0
    first_assignments = 0

    for J in J_sets:
        variables, E = polynomials[J]
        form = lowest_linear_form(variables, E)
        for c0, st in labels_by_J[J]:
            label = {k: st[k - M] for k in range(M, 19)}
            plus = sum(a for k, a in form.items() if label[k] == 1) % P
            minus = sum(a for k, a in form.items() if label[k] == -1) % P
            if plus or minus:
                continue
            passing_cases.add(J)
            passing_pairs += 1
            for assignment in first_form_assignments(tuple(form), form, label):
                assignment = normalize_assignment(assignment)
                initial[(J, tuple(sorted(assignment.items())))].add((c0, st))
                first_assignments += 1

    if (len(passing_cases), passing_pairs, first_assignments) != (107, 9349, 15832):
        raise AssertionError("first-form counts do not match the audited baseline")

    state_map = initial
    stage_log = []
    unresolved = []

    for stage in range(1, 12):
        children = defaultdict(set)
        summary = Counter()

        for (J, assignment_tuple), label_set in state_map.items():
            assignment = dict(assignment_tuple)
            variables, E = polynomials[J]
            E_after = substitute_assignment(variables, E, assignment)

            if not E_after:
                if constant_term_quotient(J) % P:
                    summary["constant_contradiction"] += 1
                else:
                    summary["constant_unresolved"] += 1
                    unresolved.append((J, assignment, "constant"))
                continue

            degree, F = lowest_form(E_after)
            if degree is None or degree >= 13:
                summary["degree_at_least_13"] += 1
                unresolved.append((J, assignment, "degree>=13"))
                continue

            support = tuple(
                variables[j]
                for j in range(len(variables))
                if any(monomial[j] for monomial in F)
            )
            # Every key in assignment is already fixed: None means exact zero,
            # and an integer means a fixed nonzero 13th-root exponent. Do not
            # reintroduce assigned-zero variables as fresh coordinates.
            new_variables = newly_supported_variables(support, assignment)
            key_variables = sorted(set(assignment) | set(support))
            patterns = defaultdict(list)

            for c0, st in label_set:
                label = {k: st[k - M] for k in range(M, 19)}
                if not compatible_assignment(label, assignment):
                    continue
                patterns[tuple(label[k] for k in key_variables)].append((c0, st, label))

            summary["label_patterns"] += len(patterns)
            for label_pattern, entries in patterns.items():
                c0, st, label = entries[0]
                if len(support) > 4:
                    if stage != 1:
                        raise AssertionError("large-support exception occurred after first stage")
                    additions = special_high_support(J, label)
                else:
                    additions = [
                        {
                            k: (None if v == -1 else v)
                            for k, v in zip(
                                new_variables,
                                values,
                            )
                        }
                        for values in vectorized_partial_form(
                            variables, F, assignment, new_variables, label
                        )
                    ]

                additions = [
                    addition for addition in additions
                    if compatible_assignment(label, {**assignment, **addition})
                ]
                if not additions:
                    summary["eliminated_patterns"] += 1
                    continue

                summary["surviving_patterns"] += 1
                summary["child_assignments"] += len(additions)
                pattern_labels = {(c0, st) for c0, st, _ in entries}
                for addition in additions:
                    child_assignment = normalize_assignment({**assignment, **addition})
                    if tuple(sorted(child_assignment.items())) == assignment_tuple:
                        summary["stalled"] += 1
                        unresolved.append((J, child_assignment, "stalled"))
                        continue
                    children[(J, tuple(sorted(child_assignment.items())))].update(pattern_labels)

        stage_log.append({
            "stage": stage,
            "input_states": len(state_map),
            "output_states": len(children),
            **dict(summary),
        })
        state_map = children
        if not state_map:
            break

    return {
        "r6_sets": len(J_sets),
        "compatible_label_case_pairs_before_linear_test": sum(len(v) for v in labels_by_J.values()),
        "linear_passing_cases": len(passing_cases),
        "linear_passing_label_case_pairs": passing_pairs,
        "linear_eliminated_cases": len(J_sets) - len(passing_cases),
        "first_assignments_before_global_scaling": first_assignments,
        "initial_unique_states": len(initial),
        "stages": stage_log,
        "remaining_states": len(state_map),
        "unresolved_branches": len(unresolved),
        "unresolved_examples": [
            {"J": list(J), "assignment": {str(k): v for k, v in ass.items()}, "reason": reason}
            for J, ass, reason in unresolved[:10]
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", help="write the complete audit trace")
    args = parser.parse_args()
    result = run_audit()
    print(json.dumps(result, indent=2))
    if result["remaining_states"] or result["unresolved_branches"]:
        raise SystemExit("audit incomplete: unresolved branches remain")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
        print("wrote", args.json)


if __name__ == "__main__":
    main()
