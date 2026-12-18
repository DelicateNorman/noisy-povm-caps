# A rational certificate for any failure

Suppose (1) fails. At $\eta=d(1-p)^{d-1}$ take strict separation on pp. 2–3. By (5), choose $k$ and a feasible $U$ retaining a strict gap. Add a sufficiently small positive scalar identity to $U$ to make every dominance constraint strict. Replace $E_i$ by a small mixture with $I/m$, where $m$ is the number of live labels, so the effects are strictly positive.

By continuity the entries can now be taken in $\mathbb Q+i\mathbb Q$ and $p$ rational, **recomputing** $\eta$ from $p$. Approximate Hermitian matrices within the Hermitian space and define the last live effect by subtraction from $I$, preserving normalization. Strict inequalities persist under sufficiently close approximation. No rational choice of an optimizing measurement is assumed.

For clarity about matrix entries, use **unnormalized** occupation sums $v_n$ of computational strings, ordered lexicographically by counts starting with the first label. The Gram matrix is diagonal with entries $g_n$. Report $U$ as a form $F_{mn}=v_m^*U v_n$. Hermitian positivity is ordinary matrix positivity of this form, but
$$
                     \mathrm{tr}(U)=\sum_n F_{nn}/g_n .
$$
For each column $n$ and each $b$ with $n_b>0$, add the following quantity for every $a$ to the indicated row of the form of $L_k(H)$:
$$
                 g_n\frac{n_b}{k} H_{ab},
                 \qquad m=n-e_b+e_a.
$$
In fact $g_n n_b/k$ strings have first label $b$, and acting there with $H_{ab}$ changes it to $a$. This explains why no square roots of combinatorial factors are needed.

The verifier checks the live effects, normalization, Hermiticity, all form inequalities and the strict trace comparison by rational arithmetic. The existence result allows unbounded matrix sizes and precision. It is not a practical size bound on counterexamples.
