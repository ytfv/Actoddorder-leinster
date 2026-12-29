# Recovering Elkies's two quadratic sections

Run `node agent_alternative_trace.js` for discovery, then
`python agent_alternative_sections.py` for exact verification from this directory.
The first three output records are saved in agent_alternative_paired19.json.
The remaining 50 use the parameters in rank18_section_certificates.json.
All 50 attain lower bound 18 by the new character rows. The two nonexceptional
parameters in agent_candidate_paired.json both attain lower bound 19.
At -190/13 the 19 displayed points span rank exactly 18 by the explicit
integer relation checked with rational addition. This gives no upper bound
on the full curve. No GRH or Euler score enters these lower bounds.

Use [Elkies, sections 2 and 3](https://arxiv.org/pdf/2608.25406)
with coordinates multiplied by 4 and 8. The rows of V in the Python
script specify traces in the paper's signed basis, up to global sign.
For a height-10 section write x=N/H² and y=R/H³ with homogeneous degrees
10,15,3 by the height formula. Interpolate a line b+m x=d y with
coefficient degrees 9,5,3. Then b H³ + m N H - d R has degree 18,
so 19 distinct finite evaluations suffice. In particular H divides d,
and hence they are proportional. The other roots have sum
s=(m/d)²-x and product A-2mb/d²-xs. Their discriminant times d⁴
is polynomial of degree at most 20. Thus the 28 exact sample checks
of discriminant = constant times d² times cover suffice for the identity.
The script checks that the constant is a rational square. The trace
vectors have norm 10 by direct multiplication with G in the JS file.
The two residual intersections sum to the negative of the chosen trace.
All specialized certificates separately verify curve membership and
independence without relying on interpolation or the generic argument.

The exceptional relation uses the positive ordinates saved in the JSON.
For new fibers call verify(str(t),count) with count=1 for cover (11)
or 2 for both, avoiding poles of the chosen line representation.
