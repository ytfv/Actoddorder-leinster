# Explicit unipotent in the k=3 self-conjugate cube candidate

The concrete rational group <g,a,b> from springer-1979-agent-construct3-equal-trace-self-commutator.md is **NOT NIU**. The following is an exact short-word certificate, not a numerical trace approximation.

Recall

 g=[[-263/72,1469/432],[-1049/156,431/72]],
 a=[[-43811/732,211913/4392],[-158111/1586,58817/732]],
 b=[[587/36,-2873/216],[1565/78,-587/36]],

with determinant one and A=aga^-1=[[7/6,13/36],[1,7/6]]. The relation g³=[aga^-1,bgb^-1] was already verified.

Put

 T=g b a g a^-1=g b A
  =[[13/4,-39/8],[105/26,-23/4]],
 h1=g³ b
   =[[17/36,13/24],[-25/78,7/4]],
 h2=b g b
   =[[13/6,-13/4],[43/13,-9/2]].

T has trace -5/2, determinant one, hence distinct rational eigenvalues -1/2,-2. Its two eigenlines in slope coordinate second/first are 10/13 and 14/13, as direct multiplication shows.

The conjugator h1 maps the corresponding vectors (13,10) and (13,14) to (104/9,40/3) and (247/18,61/3), of slopes 15/13 and 366/247. The conjugator h2 maps them to (-13/3,-2) and (-52/3,-20), of slopes 6/13 and 15/13. Therefore

 T1=h1 T h1^-1=[[43/9,-247/54],[305/39,-131/18]],
 T2=h2 T h2^-1=[[1/2,-13/6],[15/13,-3]]

have exactly one shared rational eigenline, namely slope 15/13, and distinct other eigenlines. They cannot commute (regular semisimple commuting matrices have the same eigenlines), and triangularize in the shared-line basis. Their commutator is therefore a nonidentity unipotent.

More explicitly, exact rational multiplication gives the certificate

 U=[T1,T2]=[[38/3,-91/9],[175/13,-32/3]].

Its trace is 38/3-32/3=2, determinant is (-1216/9)-(-1225/9)=1, and e.g. upper-right entry -91/9 is nonzero. Thus U is genuinely nonidentity and unipotent. All entries and determinants above were verified using exact integer/rational arithmetic; alternatively the shared-line proof establishes the same conclusion without computing U.

This settles the NIU status of this PARTICULAR cube-relation example negatively. It does not give a unipotent in a generic group satisfying a self-conjugate cube relation, nor in the actual Springer group. The example remains an ambient rational witness that cube relations differ from the impossible nonidentity self-commutator relation (k=1); its previously established local nondiscreteness at every place is compatible with containing U.
