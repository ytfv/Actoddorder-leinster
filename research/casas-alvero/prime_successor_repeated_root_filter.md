# Repeated-root filter in prime-successor degree

Use the preceding normalization and bounds. Let r be a repeated root, necessarily a unit. Subtract f(r)/r from f'(r):
0=p r^p + sum_{i=2}^{p-1}(i-1)a_i r^(i-1).
Divide by p and reduce, writing d_i=bar(a_i/p)b^(i-p-1):
1+sum_{i=2}^{p-1}(i-1)d_i=0.
For every supported i>=2 the previous divided equation becomes
sum_{j=i}^{p-1} binom(j,i)d_j=-overline(binom(p+1,i)/p).
The right hand side is (-1)^(i-1)/(i(i-1)) modulo p (derive from (p+1)p(p-1)...(p-i+2)/i!). Unsupported indices have d_i=0. Supported indices may have d_i=0; do not infer the converse.

These are exact necessary finite-field equations for each support. They can be checked by descending substitution, followed by the repeated-root equation. They are not sufficient for lifting. For example p=3, support {2} gives d_2=-2=1 mod 3, so 1+d_2=2 !=0, excluding that support. For p=5, support {2,3} gives d_3=-2=3, d_2=-2-3*3=4 mod 5, and 1+d_2+2*d_3=1 mod 5, excluding that support as well.

Open: determine surviving supports uniformly and derive higher-order constraints. No general proof or Lean verification claimed.
