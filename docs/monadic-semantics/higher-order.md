# Monadic Semantics of Higher-Order Languages

<p class="exercise-meta">Lecture 12, handwritten pages 2 and 4 · Type interpretation and fixed-point connection</p>

## Motivation

In the effect calculus \(\lambda_{\mathcal E}\), a function is a value
that produces an effectful result when applied. Cartesian closure supplies
the function object, and an effect extension system supplies the result
object and sequencing.

## Definition / Theorem Statement

The lecture interprets types as objects of \(\omega\mathbf{CPO}\):

\[
\begin{aligned}
\llbracket\mathrm{unit}\rrbracket&=1,\\
\llbracket\mathbb N\rrbracket&=\operatorname{Disc}(\mathbb N),\\
\llbracket A\times B\rrbracket
   &=\llbracket A\rrbracket\times\llbracket B\rrbracket,\\
\llbracket A\xrightarrow{\mathcal E}B\rrbracket
   &=[\llbracket A\rrbracket,M_{\mathcal E}\llbracket B\rrbracket].
\end{aligned}
\]

For a context \(\Gamma=x_1:A_1,\ldots,x_n:A_n\), use the product
\(\llbracket\Gamma\rrbracket=\prod_{j=1}^n\llbracket A_j\rrbracket\);
the empty context is interpreted by \(1\).
An effectful typing judgement

\[
\Gamma\vdash_{\mathcal E}t:A
\]

is interpreted by a continuous morphism

\[
\llbracket t\rrbracket:
\llbracket\Gamma\rrbracket\to M_{\mathcal E}\llbracket A\rrbracket.
\]

As noted on page 4, if \(\mathrm{Div}\in\mathcal E\), then
\(M_{\mathcal E}\llbracket B\rrbracket\) is based. Continuous
endomorphisms of it therefore have least fixed points.

## Notation and Types

| Expression | Semantic role |
|---|---|
| \(\llbracket A\rrbracket\) | Domain of values of type \(A\) |
| \(M_{\mathcal E}\llbracket A\rrbracket\) | Domain of computations returning \(A\) with effects \(\mathcal E\) |
| \([\llbracket A\rrbracket,M_{\mathcal E}\llbracket B\rrbracket]\) | Internal object of effectful functions |
| \(\operatorname{ev}\) | \([\llbracket A\rrbracket,M_{\mathcal E}\llbracket B\rrbracket]\times\llbracket A\rrbracket\to M_{\mathcal E}\llbracket B\rrbracket\) |

The function-type object internalises the Kleisli hom-set
\(\operatorname{Kl}(M_{\mathcal E})(\llbracket A\rrbracket,\llbracket B\rrbracket)\).
Internal extension permits a function value to vary continuously while
its effectful applications are sequenced.

## Proof Sketch

Induct on types to check that each interpretation is an \(\omega\)CPO.
For divergence, identify the least element of the computation domain.
Apply the Kleene construction to a continuous unfolding map; continuity
is the assumption that allows passage from finite approximations to a
fixed point.

## Complete Formal Proof

??? proof "Well-formed type interpretation and least fixed points (supplementary derivation)"

    **Type interpretation.** The singleton is an \(\omega\)CPO.
    Every increasing sequence in the discrete order on \(\mathbb N\)
    is constant, so \(\operatorname{Disc}(\mathbb N)\) is an \(\omega\)CPO.
    If the interpretations of \(A,B\) are \(\omega\)CPOs, their product
    is one by Theorem 12.5. Theorem 12.9 makes
    \(M_{\mathcal E}\llbracket B\rrbracket\) an \(\omega\)CPO, and
    Theorem 12.5 makes
    \([\llbracket A\rrbracket,M_{\mathcal E}\llbracket B\rrbracket]\)
    an \(\omega\)CPO. Structural induction therefore proves that
    every displayed type has a well-defined interpretation.
    Finite products give the context interpretations, and evaluation
    has the displayed continuous type by Cartesian closure.

    **Based computation domains.** If \(\mathcal E=\{\mathrm{Div}\}\),
    the computation domain is \(\llbracket B\rrbracket_\bot\), whose
    fresh \(\bot\) is least. If
    \(\mathcal E=\{\mathrm{Div},\mathrm{Mem}\}\), it is

    \[
    D=[\Sigma,(\Sigma\times\llbracket B\rrbracket)_\bot].
    \]

    The function \(\sigma\mapsto\bot\) is continuous and lies below
    every element of \(D\) in the pointwise order. It is therefore
    the least element of \(D\).

    **Kleene connection.** Let \(D\) be either of these based domains
    and let \(H:D\to D\) be a continuous unfolding map.
    Define \(d_0=\bot_D\), \(d_{n+1}=H(d_n)\).
    Leastness gives \(d_0\le d_1\); monotonicity of \(H\) then proves
    inductively that \(d_n\le d_{n+1}\).
    The \(\omega\)CPO property gives \(d=\sup_n d_n\).
    Continuity and invariance of a chain supremum under removing its
    first term yield

    \[
    H(d)=H(\sup_n d_n)=\sup_n H(d_n)
         =\sup_n d_{n+1}=d.
    \]

    If \(e=H(e)\), then \(d_0\le e\), and
    \(d_n\le e\) implies \(d_{n+1}=H(d_n)\le H(e)=e\).
    Thus every \(d_n\le e\), so \(d\le e\).
    Hence \(d\) is the least fixed point of \(H\), as in the
    [Kleene Fixed-Point Theorem](../domain-theory/kleene-fixed-point.md).
    The condition that \(H\) be continuous is essential; the presence
    of a divergence effect alone does not establish that condition.

## Common Mistakes

- \(\llbracket\mathbb N\rrbracket\) is discrete here; the effect functor supplies divergence when required.
- A function type denotes \([A,M_{\mathcal E}B]\), not \(M_{\mathcal E}[A,B]\).
- Being based guarantees a starting approximation; continuity of the unfolding map is still needed for Kleene's theorem.
- The displayed type interpretation does not by itself prove soundness of every typing or operational rule.
