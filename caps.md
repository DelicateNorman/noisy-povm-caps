# An explicit all-POVM bound

Here we optimize the weighted cutoff in [our review](https://github.com/OpenRSI-Foundation/physics-commons/issues/3134), building on [Barrett (4)](https://arxiv.org/abs/quant-ph/0107045), [Sekatski et al., Result 2](https://arxiv.org/abs/2304.03888) and [Titov §2](https://github.com/DTitovAI/physics-commons-research/blob/74298b33c8a799cda0ffa744220a13fca22114c5/pc-11163-local-auxiliary/proof.md). Spectrally refine any ideal measurement into rank-one effects $\alpha_i P_i$ summing to $I$; coarse-grain after simulation. At Haar outcome $z$ let $x_i=\mathrm{tr}(P_iP_z)$ and respond with probability
$$
          \alpha_i x_i\,{\bf1}_{x_i\ge t}
$$
for each live label. The sum is at most one by completeness. Send all remaining probability to loss.

Put $u=1-t$ and $A=1+(d-1)t$. This simulates
$$
 \eta(t)=A u^{d-1},\qquad b(t)=t+\frac{u^2}{(d+1)A}            \tag{6}
$$
as efficiency and visibility. Indeed $x_i$ has density $(d-1)(1-x)^{d-2}$ from the same Gaussian representation. The upper cap has mass $u^{d-1}$, conditional mean $A/d$ and variance $(d-1)u^2/(d^2(d+1))$. Weighting by $x$ gives trace $\alpha_i\eta(t)$ and normalized axial entry equal to the conditional second moment divided by the first. This equals $b(t)+(1-b(t))/d$. By symmetry the transverse entries are equal, giving the claim.

The weighted mean increases strictly as the cutoff rises, so $b$ increases from $1/(d+1)$ to 1 by continuity at the endpoint. Choose the unique $t$ with $b(t)=p$. Then $0<t<p$ and
$$
 \eta_*(p)\ge \eta(t)>\eta(p)=(1+(d-1)p)(1-p)^{d-1}.
$$
The strict improvement uses that $\eta(t)$ is strictly decreasing for $t>0$. We do not assert optimality among general responses.
