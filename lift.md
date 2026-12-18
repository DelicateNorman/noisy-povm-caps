# An integral bound by finite matrices

Let $\mathcal S_k$ be the symmetric subspace of $(\mathbb C^d)^{\otimes k}$ for $k\ge1$, with dimension $N_k=\binom{k+d-1}{k}$. Write $\Pi_k$ for its orthogonal projector. On this subspace put
$$
 L_k(H)=\left.\frac1k\sum_{j=1}^k H^{(j)}\right|_{\mathcal S_k},
$$
where only site $j$ carries $H$ and the rest carry identities. Equivalently compress $H$ on the first site to $\mathcal S_k$. Its expectation on $z^{\otimes k}$ equals $z^*H z$.

Use the following **upper** estimate on the Haar integral:
$$
 U\ \succeq\ L_k(H_i)\ \text{for every }i\ge0
 \quad\Longrightarrow\quad
          \int f\,d\mu\ \le\ \frac{\mathrm{tr}U}{N_k}.          \tag{3}
$$
The constraint for $i=0$ is $U\succeq0$. Take the pointwise expectations and integrate, using
$$
                \int P_z^{\otimes k}d\mu=\Pi_k/N_k.            \tag{4}
$$

To verify (4), index computational strings by occupations $n$ of their $d$ labels. The symmetric basis vectors are normalized sums within each occupation; the corresponding counts $g_n=k!/\prod_j n_j!$ are positive. Independent phase invariance kills entries between distinct occupations. Within the normalized symmetric basis a diagonal is
$$
 g_n\int\prod_j |z_j|^{2n_j}\,d\mu
       =g_n\frac{(d-1)!\prod_j n_j!}{(d+k-1)!}=1/N_k.
$$
Indeed normalizing a standard complex Gaussian vector gives $z$ independently of its radius; squared moduli before normalization are independent mean-one exponentials with sum of gamma shape $d$. The factorials follow by taking the indicated joint moment and dividing by the $k$th moment of the sum. All tensor powers being integrated lie in $\mathcal S_k$.
