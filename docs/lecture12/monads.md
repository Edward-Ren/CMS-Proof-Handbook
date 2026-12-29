# Monads and adjunctions

*Handwritten Lecture 12, scan pp. 1–2: monad definition, equivalence exercise and Theorem 12.2.*

## Monad

**Definition and Types.** A monad is an endofunctor \(F:\mathcal C\to\mathcal C\) with natural transformations

\[
\eta:\operatorname{Id}\Rightarrow F,\qquad
\mu:FF\Rightarrow F.
\]

Thus \(\eta_A:A\to FA\) inserts and \(\mu_A:FFA\to FA\) flattens effects.

**Laws.**

\[
\mu_A\circ\eta_{FA}=\operatorname{id}_{FA},
\qquad
\mu_A\circ F\eta_A=\operatorname{id}_{FA},
\]

\[
\mu_A\circ F\mu_A=\mu_A\circ\mu_{FA}:FFFA\to FA.
\]

**Example.** For inhabited powersets, \(\eta(x)=\{x\}\) and \(\mu(\mathcal U)=\bigcup_{U\in\mathcal U}U\).

**Exam Answer.** “A monad is an endofunctor with a natural unit and multiplication satisfying two unit laws and associativity.”

## Extension systems and monads

**Constructions.**

\[
f^F=\mu_B\circ Ff\quad(f:A\to FB),
\qquad
\mu_A=(\operatorname{id}_{FA})^F:FFA\to FA.
\]

**Useful identity.**

\[
Fh=(\eta_B\circ h)^F\qquad(h:A\to B).
\]

??? note "Proof sketch: equivalence"

    1. Given a monad, define \(f^F=\mu_BFf\). Naturality of \(\eta,\mu\) and the monad laws give the extension laws and naturality.
    2. Given an extension system, define \(\mu_A=(\operatorname{id}_{FA})^F\).
    3. Extension naturality gives \(Fh=(\eta_Bh)^F\) and naturality of \(\mu\).
    4. Apply the extension laws to identities and units to obtain the monad laws.
    5. The same identities give \(\mu_BFf=f^F\), so the constructions recover the original data.

**Exam Answer.** “Extension is mapping followed by flattening; multiplication is extension of the identity on the effect object.”

## Adjunction induces effects

**Assumptions.** \(F:\mathcal C\to\mathcal D\) is left adjoint to \(G:\mathcal D\to\mathcal C\), with unit \(\eta\) and counit \(\varepsilon\).

**Conclusion.** Theorem 12.2 of the scan gives an extension system on \(M=GF\):

\[
f^M=G(f^\sharp):GFA\to GFB
\quad(f:A\to GFB).
\]

Its monad multiplication is

\[
\mu_A=G\varepsilon_{FA}:GFGFA\to GFA.
\]

**Proof sketch.** Reflection gives \(Gf^\sharp\eta_A=f\). Identity and composite lifts are forced by uniqueness; applying \(G\) gives the other two extension laws. The adjunction's Hom correspondence supplies naturality.

**Example.** Adjoining and then forgetting a basepoint gives the exception effect. Adjoining a fresh bottom and forgetting strictness gives the divergence effect.
