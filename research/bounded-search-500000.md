# Bounded ZM tower search

Search the candidate family from candidate-proof.md: squarefree m with every prime divisor 1 mod 3, t >= 1, odd cyclic correction n coprime to 3. The equation is

sigma(n)/n * (1 + sigma(m)/(2*m) * (1 - 1/3^t)) = 2.

For 1 <= m,n <= 500000 and 1 <= t <= 10, the only hit was (m,t,n) = (1729,3,833). This is a bounded search, not an infinitude or uniqueness theorem. It assumes the structural formula in candidate-proof.md. The search was run using exact integer arithmetic (all intermediate integers in the executed bounds are below 2^53).

Reproducible Python (standard library):

```python
from math import gcd
from collections import defaultdict
N = 500000
sigma = [0] * (N+1)
spf = [0] * (N+1)
for i in range(1,N+1):
    for j in range(i,N+1,i):
        sigma[j] += i
for p in range(2,N+1):
    if spf[p] == 0:
        for j in range(p,N+1,p):
            if spf[j] == 0:
                spf[j] = p
def key(a,b):
    d = gcd(a,b)
    return (a//d,b//d)
by_ratio = defaultdict(list)
for m in range(7,N+1,2):
    x = m
    while x > 1:
        p = spf[x]
        if p % 3 != 1 or x % (p*p) == 0:
            break
        x //= p
    if x == 1:
        by_ratio[key(sigma[m],m)].append(m)
hits = []
for n in range(1,N+1,2):
    if n % 3 == 0 or sigma[n] >= 2*n:
        continue
    for t in range(1,11):
        p = 3**t
        target = key(2*(2*n-sigma[n])*p, sigma[n]*(p-1))
        for m in by_ratio.get(target,[]):
            hits.append((m,t,n))
print(hits)
```

Output: [(1729, 3, 833)].

This does not cover m=1 (the trivial core), other action orders, or correction factors divisible by 3. The next search should vary the action order or derive an unbounded parametric solution rather than infer impossibility from this bound.
