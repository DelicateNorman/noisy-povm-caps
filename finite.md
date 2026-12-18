# Finite and unrestricted efficiencies

**Claim.** For fixed $d,p$ in our range, the supremum with a finite parent is $\eta_*(p)$, regardless of the answer to (1).

First suppose the Haar parent simulates a family at efficiency $e>0$ and visibility $b>p$. Put $r=p/b$. There is a finite set of rays $P_j$ whose convex hull contains every $D_r(P_z)$. In the metric $\sqrt{1-\mathrm{tr}(P_z P_j)}$ (half trace-norm distance), take a maximal $\delta$-separated set with $\delta^2=(1-r)/d$. Indeed for any traceless Hermitian test with largest eigenvalue $L$ the smallest is at least $-(d-1)L$. A net point near a top eigenvector scores at least $L-dL\delta^2=rL$, an upper bound on the target score. Subtracting the scalar part of any test and applying separation proves inclusion. By the cap mass formula a ball of radius $\delta/2$ has measure $(\delta/2)^{2d-2}$, so the number of rays is at most $(2/\delta)^{2d-2}$.

Write $D_r(P_z)=\sum_j a_j(z)P_j$ using measurable convex weights: use the first affinely independent simplex in a fixed enumeration containing the target and its barycentric coordinates. The finite POVM with effects
$$
                         d P_j\int a_j\,d\mu
$$
sums to $I$. For each original response function, use at $j$ its mean under the conditional density proportional to $a_j$, discarding zero effects. This applies $D_r$ to every simulated matrix, thus attaining $e,p$ exactly with a finite parent.

Now mix the optimal model at $p$ with weight $1-\epsilon$ and a model at $b'>p$ of positive efficiency from p. 7 with weight $\epsilon$. The efficiency is the corresponding average and the visibility is the efficiency-weighted average, strictly above $p$ for $0<\epsilon<1$. Both use the Haar parent. Applying the construction and letting $\epsilon$ decrease to zero proves the claim. In particular all strict subthreshold efficiencies admit a finite parent by thinning.
