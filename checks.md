# Independent checks and sources

For the code control use $d=2,\ p=3/4$ and the binary test on p. 9 with $P$ the first basis ray. At order $k=8$ the eigenvalues of the lift are $i/8-3/4$, $0\le i\le8$. Taking the positive part gives normalized trace $1/24$, so the certificate compares $\eta/8$ to $1/12$. At the intentionally increased efficiency $3/4$ the gap is $1/96$. At $2/3$ this particular certificate ties and must fail. At the actual target $1/2$ the integral comparison is an equality and cannot give strict separation. No certificate of failure of (1) is claimed.

The auxiliary program constructs the rotated example in a complex basis by summing over eigenstrings; it also checks 935 form entries by direct contraction of the first tensor site in several dimensions. Damaged inputs include transposition of the complex upper form without rotating the tests. The scripts are diagnostics, not an exhaustive search.

## Relation to prior work

The question specializes the conjecture in [P. Sekatski, Phys. Rev. A 109, 022215](https://doi.org/10.1103/PhysRevA.109.022215). See also [Cobucci et al., Result 1](https://arxiv.org/abs/2602.17462) for projective simulation. [Sekatski et al., Result 2](https://arxiv.org/abs/2304.03888) give a sufficient all-POVM bound $(1-p)^{d-1}$; see [Barizien et al., Appendix B](https://arxiv.org/abs/2612.24527) for the comparison with projective measurements. We use the exponent from Result 2 directly.

Our cap analysis builds on [Barrett, Eq. (4)](https://arxiv.org/abs/quant-ph/0107045), Titov's all-POVM helper construction and our review linked on p. 1. The proof concerns universal simulation on one system. It makes no claim about multiple uses. At unit efficiency the higher-dimensional isotropic problem [PC-1742](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1742) is different.
