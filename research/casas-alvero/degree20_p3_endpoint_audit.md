# Characteristic-three two-endpoint formula audit

**Status:** exact finite calculation, with a kernel-checked Lean implementation. This is a correction to the endpoint criterion, not a degree-20 or unrestricted Casas–Alvero proof.

For (f(X)=X^a(X-1)^b), write (H_k f(x)) for the coefficient of (T^k) in (f(x+T)). Expanding at the two roots gives

[
f(T)=T^a(T-1)^b,qquad f(1+T)=(1+T)^aT^b.
]

Consequently, in characteristic three,

[
H_kf(0)=
egin{cases}
0,&k<a,\
(-1)^{b-k+a}inom b{k-a},&kge a,
end{cases}
quad
H_kf(1)=
egin{cases}
0,&k<b,\
inom a{k-b},&kge b.
end{cases}
]

The common-root condition at order (k) is that at least one of these two values vanish. The unshifted test using (inom ak) and (inom bk) does not represent these endpoint expansions.

For ((a,b)=(11,9)), order (k=11) gives
[
H_{11}f(0)=(-1)^9inom90=2,qquad
H_{11}f(1)=inom{11}{2}=55=1pmod3.
]
Thus the reduction (X^{11}(X-1)^9) is not Hasse–CA.

For ((a,b)=(2,18)), the corrected exact check verifies every proper order (1le kle19) vanishes at at least one endpoint. This is only a surviving modular reduction; it is not a characteristic-zero counterexample.

The implementation is in `Leinster/CasasAlvero/P3CentroidSieve.lean` and `degree20_p3_endpoint_check.py`. The Lean file is imported by the aggregate `Leinster.CasasAlvero` module, so the normal `lake build Leinster` checks it. The Python verifier is run by the full-library GitHub Actions job.

## Scope still open

The centroid partition sieve eliminates six of the seven listed p=17 multiplicity profiles via the ((11,9)) reduction. The remaining profile ((1,1,2,5,5,6)) admits the ((2,18)) residue reduction, so this particular characteristic-three sieve does not eliminate it. The p-adic transfer hypotheses and upstream p=17 survivor census remain separate dependencies; neither this note nor these formal certificates prove degree 20.
