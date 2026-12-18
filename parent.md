# A fixed reference measurement

Write $P_z=zz^*$ for unit vectors on the complex sphere, $\mu$ for normalized Haar measure, and take parent $dP_z\,d\mu(z)$. It sums to $I$ by invariance. For Hermitian tests $H_i$ on the live outcomes put $H_0=0$ by subtracting the loss test from every test. This shifts both sides of any comparison by the same constant. Write
$$
 f(z)=\max_{i\ge0} z^* H_i z,\qquad
 V=\eta\sum_{i\ne0}\mathrm{tr}\big(H_iD_p(E_i)\big).
$$
For these effects to be simulable from the reference measurement the exact condition is
$$
                         V\le d\int f\,d\mu                    \tag{2}
$$
for all such tests. Indeed all postprocessings give a convex compact set of effect tuples. The response functions belong to the unit ball of $L^\infty(\mu)$, and nonnegativity and the sum-one condition are weak-star closed. Output matrices are weak-star continuous integrals against integrable entries, so compactness follows from Banach–Alaoglu. The support function is the right side of (2), by choosing the first maximizing label at each point, a measurable rule. Apply separation in finite dimension.

There is no loss of generality in the reference parent for this **universal** question. Suppose a common parent exists. Write it as $d\,\xi_\lambda\,d\nu(\lambda)$ with $\nu$ its trace measure divided by $d$ and $\xi_\lambda$ a state almost everywhere, using matrix entry densities. For each unitary $U$ use the rotated POVM and tests, keeping $V$ unchanged. Then
$$
 V\le d\int\max_i\mathrm{tr}(UH_iU^*\xi_\lambda)\,d\nu.
$$
Average this inequality over $U$. Convexity in the state bounds its averaged integrand by the pure-state value $\int f\,d\mu$, proving (2). No measurability in the menu of a chosen response rule was assumed. Conversely the reference parent itself suffices when all (2) hold.
