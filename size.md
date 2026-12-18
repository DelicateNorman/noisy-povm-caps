# What the finite restriction changes

For the rank-one yes test take $E_1=P$, $E_2=I-P$ and $H_1=P-pI$, $H_2=0$. Then
$$
 V=\eta(1-p)/d,\qquad d\int f\,d\mu=(1-p)^d .
$$
This recovers the projective upper bound. Equality is impossible for a finite universal parent. Indeed write its nonzero elements $g_j\xi_j$ with $\xi_j$ states and $\sum g_j=d$. For all $P$,
$$
 \eta(1-p)/d\le\sum_j g_j[\mathrm{tr}(P\xi_j)-p]_+ .
$$
The average of the right side is at most $(1-p)^d$, by convexity and the pure-state integral. At equality continuity forces pointwise equality. Off the finitely many tie sets, each of measure zero since $p>1/2$ and each nonconstant quadratic expectation has an atomless law, responses must be zero or one. (Use the uniform simplex law of squared coordinates in an eigenbasis.) Finitely many subset sums cannot produce the infinitely many distinct $\eta D_p(P)$.

For any positive efficiency, the normalized yes effect is a convex combination of parent states. Some state has overlap at least $h=p+(1-p)/d>1/2$ with $P$. Its largest eigenvalue $l$ exceeds $1/2$. If its top ray has overlap $y$ with $P$, then $ly+(1-l)(1-y)\ge h$, forcing $y\ge h$. Thus caps of mass $(1-h)^{d-1}$ cover, requiring at least
$$
                   [d/((d-1)(1-p))]^{d-1}
$$
parent outcomes. Conversely take cutoff $t=(1+p)/2$ in (6), then use p. 8 with $b=b(t)$. Since $1-p/b\ge(1-p)/2$, at most $[8d/(1-p)]^{d-1}$ outcomes suffice at $\eta(t)\ge2^{-d}d(1-p)^{d-1}$. This matches the growth exponent as $p$ tends to one at fixed $d$ and a constant fraction of the upper efficiency. It does not prove (1).
