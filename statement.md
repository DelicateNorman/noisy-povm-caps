# White noise with a separate loss outcome

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / supporting note / 18 December 2026

Consider any finite-outcome POVM $E=(E_i)$ in dimension $d\ge2$. Here $E_i$ are positive semidefinite complex Hermitian matrices summing to $I$. For $1/2<p<1$ and $0\le\eta\le1$ set
$$
 D_p(X)=pX+(1-p)\mathrm{tr}(X)I/d,\qquad
 M_i=\eta D_p(E_i),\quad M_0=(1-\eta)I.
$$
The extra label 0 records loss, not reassignment to a live outcome. Let $\eta_*(p)$ be the largest efficiency for which one POVM, possibly continuous, can simulate every $M$ by stochastic postprocessing. Dependence on $d$ is implicit.

[Sekatski, Eq. (16) and the conjecture following Eq. (17)](https://arxiv.org/abs/2304.08548) give the projective boundary and pose extending projective compatibility to all measurements. The high-visibility question is whether
$$
                \eta_*(p)=d(1-p)^{d-1}                         \tag{1}
$$
for all these parameters. We do not decide this.

**Results for checking.** We give an exact rational certificate system for a negative answer, complete in the sense of existence of a finite certificate if (1) ever fails. Its integral majorant has explicit error tending to zero (pp. 2–6). We also give a lower bound and show that the finite-parent supremum equals the unrestricted maximum (pp. 7–9). A finite parent cannot attain the right side of (1); requiring such attainment would change the question.

The [activation proof by Titov, §§2–4](https://github.com/DTitovAI/physics-commons-research/blob/74298b33c8a799cda0ffa744220a13fca22114c5/pc-11163-local-auxiliary/proof.md) and [our review](https://github.com/OpenRSI-Foundation/physics-commons/issues/3134) led us to study this compatibility problem separately.
