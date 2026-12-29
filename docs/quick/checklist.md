# Quick revision checklist

## Definitions to state without notes

- [Category and functor](../concepts/categories.md): all data, types and laws.
- [Natural transformation](../concepts/functors.md): component versus whole family.
- [Poset and monotonicity](../foundations/relations.md): reflexivity, antisymmetry, transitivity.
- [Omega-CPO and continuity](../concepts/domains.md): chain suprema; bottom is additional.
- [Adjunction](../concepts/adjunctions.md): Hom-set bijection natural in both variables.
- [Extension system and monad](../lecture12/extensions.md): unit, extension or multiplication, and laws.
- [Contextual equivalence](../concepts/equivalence.md): every well-typed closing observation.

## Essential formulas

| Topic | Formula |
|---|---|
| Functor | \(F(gf)=Fg\,Ff,\quad F\operatorname{id}=\operatorname{id}\) |
| Naturality | \(Gf\,\alpha_A=\alpha_B\,Ff\) |
| Continuity | \(f(\bigvee_nx_n)=\bigvee_nf(x_n)\) |
| Kleene | \(\mu f=\bigvee_nf^n(\bot)\) |
| Adjunction | \(\mathcal D(FA,B)\cong\mathcal C(A,GB)\) |
| Poset adjunction | \(F(a)\leq b\iff a\leq G(b)\) |
| Pushforward | \((Df)(p)(y)=\sum_{x\in f^{-1}(\{y\})}p(x)\) |
| Kleisli composition | \(g\star f=g^Ff\) |
| Extension from monad | \(f^F=\mu_BFf\) |
| Monad from extension | \(\mu_A=(\operatorname{id}_{FA})^F\) |

Juxtaposed morphisms in this table mean composition, with the rightmost applied first.

## Distinctions that cost marks

- \(x\in X\), \(p\in DX\) and \(p(x)\in[0,1]\) have different types.
- Preimage is a subset operation; it is not an inverse function.
- A zero subdistribution is a function; its support is the empty set.
- A least element is below every element; a minimal element need not be.
- A supremum is least among upper bounds, not necessarily a chain member.
- Monotone does not mean continuous; continuous does not mean strict.
- A pointwise bijection of Hom-sets still needs naturality.
- Function application is call-by-name in the textbook rule, but the sample exam requests call-by-value.
- Textbook Chapter 12 and handwritten Lecture 12 have different numbering.
- Chapter 13 adequacy and stochastic domain claims have [source qualifications](source-notes.md).

## Practice targets

[Use the official exam topic map](exam.md), then reproduce the [short proof patterns](../sketches/index.md). The [coverage inventory](coverage.md) identifies every chapter's revision location.
