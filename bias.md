# Why increasing the order suffices

Let $B_k$ be the infimum of the normalized trace in (3) over all feasible $U$. Put $M=\max_i\|H_i\|_{\rm op}$. Then
$$
       0\le B_k-\int f\,d\mu\le \frac{2dM}{k+d}.               \tag{5}
$$

For any bounded measurable scalar function $g$ write
$$
       T_k(g)=N_k\int g(z)P_z^{\otimes k}\,d\mu(z)
$$
as an operator on $\mathcal S_k$. This map is positive, unital by (4), and $\mathrm{tr}(T_k(g))/N_k=\int g\,d\mu$. For $h(z)=z^*Hz$,
$$
             T_k(h)=\frac{k L_k(H)+\mathrm{tr}(H)I}{k+d}.
$$
To see this diagonalize $H$ first, allowed by unitary invariance. In this basis the operator is diagonal by phases. Multiplying the moment on p. 4 by one further factor $|z_j|^2$ inside the integral multiplies its value by $(n_j+1)/(k+d)$. Summing against the eigenvalues gives the expression.

Since $f\ge z^*H_i z$ for each $i$ and $\|L_k(H_i)\|_{\rm op}\le M$, we may use
$$
                    U=T_k(f)+\frac{2dM}{k+d}I.
$$
This proves (5). The test does not need to evaluate $T_k(f)$: any submitted upper matrix satisfying (3) suffices. In particular
$$
                            V>d\,\mathrm{tr}(U)/N_k
$$
is a rigorous strict separation and every strict separation admits such a certificate for sufficiently large $k$. Failure of a particular candidate matrix proves no compatibility result.

The distinction between the infimum in (5) and a supplied feasible trace matters. A poor feasible trace still gives a valid upper bound but can have a much larger error.
