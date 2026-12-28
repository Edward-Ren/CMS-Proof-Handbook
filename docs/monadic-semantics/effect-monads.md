# Effect Monads

<p class="exercise-meta">Theorem 12.9 and its exercise · Lecture 12, handwritten page 4</p>

## Motivation

A computation may diverge, change memory, do both, or do neither.
Each choice needs its own result object. Inclusions between effect sets
must preserve pure results and sequencing.

## Definition / Theorem Statement

Use the discrete domains of locations and natural numbers, and let
\(\Sigma=[\mathrm{Loc},\mathbb N]\) be the state space.
For \(\mathcal E\subseteq\{\mathrm{Div},\mathrm{Mem}\}\), the lecture defines
endofunctors on \(\omega\mathbf{CPO}\) by

\[
\begin{aligned}
M_{\varnothing}P&=P,\\
M_{\{\mathrm{Div}\}}P&=P_\bot,\\
M_{\{\mathrm{Mem}\}}P&=(\Sigma\times P)^\Sigma,\\
M_{\{\mathrm{Div},\mathrm{Mem}\}}P&=((\Sigma\times P)_\bot)^\Sigma.
\end{aligned}
\]

Here \(Q^\Sigma=[\Sigma,Q]\) denotes the continuous function space.

**Theorem 12.9.** Each \(M_{\mathcal E}\) is a strong extension system.
If \(\mathcal E\subseteq\mathcal E'\), there are morphisms

\[
i_A^{\mathcal E,\mathcal E'}:
M_{\mathcal E}A\to M_{\mathcal E'}A
\]

satisfying, for every \(A\) and \(f:A\to M_{\mathcal E}B\),

\[
\begin{aligned}
i_A^{\mathcal E,\mathcal E'}\circ\eta_A^{\mathcal E}
   &=\eta_A^{\mathcal E'},\\
i_B^{\mathcal E,\mathcal E'}\circ f^{M_{\mathcal E}}
   &=(i_B^{\mathcal E,\mathcal E'}\circ f)^{M_{\mathcal E'}}
        \circ i_A^{\mathcal E,\mathcal E'}.
\end{aligned}
\]

These are the unit- and extension-preservation conditions in the scan.
At this point \(i\) is a family; its naturality is the exercise below.

### Original Question

> Exerc.: Prove that \(i^{\mathcal E,\mathcal E'}\) is a natural transformation.

## Notation and Types

| Expression | Meaning |
|---|---|
| \(\sigma\in\Sigma\) | Initial memory state |
| \(k\in M_{\{\mathrm{Mem}\}}P\) | A continuous function \(\Sigma\to\Sigma\times P\) |
| \(k(\sigma)=(\sigma',x)\) | Updated state and result of the first computation |
| \(f:P\to M_{\{\mathrm{Mem}\}}Q\) | A continuation returning a state transformer |
| \(f(x)(\sigma')\) | Run the continuation with the result and updated state |
| \(\bot\in(\Sigma\times P)_\bot\) | Divergence, with no returned state-result pair |

Memory acts on \(h:P\to Q\) by

\[
M_{\{\mathrm{Mem}\}}(h)(k)
  =(\operatorname{id}_\Sigma\times h)\circ k.
\]

Its unit and extension are

\[
\eta_P^{\mathrm{Mem}}(x)(\sigma)=(\sigma,x),\qquad
f^{\mathrm{Mem}}(k)(\sigma)=f(x)(\sigma')
\quad\text{where }k(\sigma)=(\sigma',x).
\]

For both effects, let \(j_P:\Sigma\times P\to(\Sigma\times P)_\bot\)
be the lifting injection. Put

\[
\begin{aligned}
M_{\{\mathrm{Div},\mathrm{Mem}\}}(h)(k)
  &=(\operatorname{id}_\Sigma\times h)_\bot\circ k,\\
\eta_P^{\mathrm{Div,Mem}}(x)(\sigma)&=j_P(\sigma,x),\\
f^{\mathrm{Div,Mem}}(k)(\sigma)
  &=
  \begin{cases}
  \bot,&k(\sigma)=\bot,\\
  f(x)(\sigma'),&k(\sigma)=j_P(\sigma',x).
  \end{cases}
\end{aligned}
\]

The lifted action \(u_\bot\) sends \(\bot\) to \(\bot\) and injected
\(z\) to injected \(u(z)\).
For no effects, \(\eta=\operatorname{id}\) and \(f^{M_\varnothing}=f\).
For divergence alone, use the [lifting extension system](strong-extension.md).

## Proof Sketch

For memory, evaluation and currying establish continuity. Evaluate the
laws at an arbitrary initial state and track the successive returned
states. For both effects, add the cases where either computation
diverges. This also establishes the two-variable naturality equations.
Construct the effect inclusions by adding unused state or injecting a
terminating result. Finally derive inclusion naturality directly from
the two preservation conditions and the functor-action identity.

## Complete Formal Proof

??? proof "Theorem 12.9 (supplementary derivation)"

    **Objects, morphisms and functor laws.** Products, lifting and
    continuous function spaces yield \(\omega\)CPOs by
    [Theorem 12.5](cartesian-closed.md) and the
    [lifting construction](strong-extension.md).
    Postcomposition by \(\operatorname{id}_\Sigma\times h\), or its lift,
    is continuous. Thus both displayed functor actions are well-defined.
    They change only the result coordinate. For every \(k,\sigma\), an
    identity leaves that coordinate unchanged; successive maps \(h,\ell\)
    replace \(x\) by \(\ell(h(x))\), exactly as \(\ell\circ h\) does.
    In the lifted case all these maps preserve \(\bot\).
    Pointwise equality proves identity and composition preservation.
    The identity and lifting endofunctors already satisfy these laws.

    **Memory: continuity and strength.** The function
    \((x,\sigma)\mapsto(\sigma,x)\) is continuous by its two projections.
    Currying proves that \(\eta^{\mathrm{Mem}}\) is continuous.
    Define

    \[
    H(f,k,\sigma)=f(x)(\sigma')
    \quad\text{where }(\sigma',x)=\operatorname{ev}(k,\sigma).
    \]

    Evaluation gives \((\sigma',x)\), and projections give its coordinates.
    Two further evaluations give \(f(x)(\sigma')\).
    Pairing, projections and evaluation are continuous by Theorem 12.5.
    Their composite \(H\) is therefore jointly continuous.
    Currying in \(\sigma\), then in \(k\), gives a continuous morphism

    \[
    \operatorname{ext}_{P,Q}:
    [P,M_{\{\mathrm{Mem}\}}Q]\to
    [M_{\{\mathrm{Mem}\}}P,M_{\{\mathrm{Mem}\}}Q].
    \]

    Its value at \(f\) is exactly \(f^{\mathrm{Mem}}\).
    Representing a function as the map from \(1\) selecting it shows
    the representation equation of Definition 12.7.

    **Both effects: continuity and strength.** For
    \(f:P\to[\Sigma,(\Sigma\times Q)_\bot]\), define

    \[
    t_f:\Sigma\times P\to(\Sigma\times Q)_\bot,\qquad
    t_f(\sigma',x)=f(x)(\sigma').
    \]

    The displayed evaluations are jointly continuous in \(f,\sigma',x\);
    currying makes \(f\mapsto t_f\) continuous.
    Theorem 12.8 makes \(t\mapsto t^{\mathbb B}\) continuous. Consequently

    \[
    H(f,k,\sigma)=t_f^{\mathbb B}(k(\sigma))
    \]

    is continuous by evaluation and composition.
    Currying yields a continuous internal extension whose values are
    precisely the case definition of \(f^{\mathrm{Div,Mem}}\).
    It satisfies the representation equation for the same reason as
    the memory case. The unit is continuous because it is the currying
    of the continuous map \((x,\sigma)\mapsto j_P(\sigma,x)\).
    The identity system is strong with internal extension the identity;
    the divergence system is strong by Theorem 12.8.

    **Unit naturality.** For memory, \(h:P\to Q\) and \(x,\sigma\),

    \[
    (M(h)(\eta_P(x)))(\sigma)
       =(\sigma,h(x))
       =\eta_Q(h(x))(\sigma).
    \]

    For both effects each pair in this calculation is injected by \(j\).
    Hence the same equality holds. Pointwise equality proves
    \(M(h)\circ\eta_P=\eta_Q\circ h\).

    **First law.** Starting with \(\eta_P(x)\) returns \((\sigma,x)\)
    without changing state. Therefore

    \[
    f^M(\eta_P(x))(\sigma)=f(x)(\sigma).
    \]

    This proves \(f^M\circ\eta_P=f\) for memory and for both effects.

    **Second law.** If \(k(\sigma)=(\sigma',x)\), then

    \[
    (\eta_P)^M(k)(\sigma)=\eta_P(x)(\sigma')=(\sigma',x)=k(\sigma).
    \]

    For both effects the successful pair is injected. If
    \(k(\sigma)=\bot\), extension returns \(\bot\) on both sides.
    Thus \((\eta_P)^M=\operatorname{id}_{MP}\).

    **Third law.** Let \(f:P\to MQ\), \(g:Q\to MR\).
    In the memory case write \(k(\sigma)=(\sigma',x)\) and
    \(f(x)(\sigma')=(\sigma'',y)\). Then

    \[
    \begin{aligned}
    (g^M\circ f)^M(k)(\sigma)
       &=g^M(f(x))(\sigma')=g(y)(\sigma''),\\
    g^M(f^M(k))(\sigma)&=g(y)(\sigma'').
    \end{aligned}
    \]

    For both effects, if \(k(\sigma)=\bot\), both sides are \(\bot\).
    If \(k(\sigma)=j_P(\sigma',x)\) but \(f(x)(\sigma')=\bot\),
    both are again \(\bot\). Otherwise the same calculation with
    injected pairs gives \(g(y)(\sigma'')\), whether or not this
    last result diverges. These cases are exhaustive and prove (E3).

    **Extension naturality.** For \(a:P'\to P\), \(b:Q\to Q'\),
    consider \(k\in MP'\) and an initial state \(\sigma\).
    In the memory case let \(k(\sigma)=(\sigma',x')\).
    Both sides of

    \[
    (Mb\circ f\circ a)^M=Mb\circ f^M\circ Ma
    \]

    evaluate to

    \[
    (\operatorname{id}_\Sigma\times b)(f(a(x'))(\sigma')).
    \]

    The map \(Ma\) changes \(x'\) to \(a(x')\), extension runs \(f\)
    in state \(\sigma'\), and \(Mb\) changes its returned result by \(b\).
    For both effects, when \(k(\sigma)=\bot\), both sides are \(\bot\).
    Otherwise replace the postcomposition above by
    \((\operatorname{id}_\Sigma\times b)_\bot\); it also handles
    divergence of \(f(a(x'))(\sigma')\).
    This proves naturality in both variables. All laws for the other
    two systems follow from the identity system and Theorem 12.2
    applied to lifting. Each \(M_{\mathcal E}\) is thus a strong extension system.

    **Effect inclusion.** For equal effect sets take the identity.
    From the empty effect set to any \(\mathcal E'\), take
    \(i_P=\eta_P^{\mathcal E'}\).
    For the two remaining proper inclusions, define

    \[
    \begin{aligned}
    i_P^{\mathrm{Div},\mathrm{Div,Mem}}(u)(\sigma)
       &=
       \begin{cases}
       \bot,&u=\bot,\\
       j_P(\sigma,x),&u=\eta^\bot_P(x),
       \end{cases}\\
    i_P^{\mathrm{Mem},\mathrm{Div,Mem}}(k)(\sigma)
       &=j_P(k(\sigma)).
    \end{aligned}
    \]

    The first is the strict extension of \(\eta_P^{\mathrm{Div,Mem}}\)
    into a based function space and is continuous by the lifting proof.
    The second is continuous postcomposition with \(j_P\).
    Units and identities are already continuous.

    Unit preservation follows by substituting a pure value in these
    definitions. For extension preservation from the empty effect set,

    \[
    (\eta_B^{\mathcal E'}\circ f)^{M_{\mathcal E'}}
       \circ\eta_A^{\mathcal E'}
       =\eta_B^{\mathcal E'}\circ f
    \]

    is (E1). The source unit and extension are identities on the
    appropriate data.
    For the inclusion from memory, at state \(\sigma\) with
    \(k(\sigma)=(\sigma',x)\), both sides of the required equation
    equal \(j_B(f(x)(\sigma'))\).
    For the inclusion from divergence, evaluate at \(u\in A_\bot\).
    If \(u=\bot\), both sides are the constantly divergent state transformer.
    If \(u=\eta^\bot_A(x)\), evaluate at \(\sigma\).
    When \(f(x)=\bot\), both sides yield \(\bot\); when
    \(f(x)=\eta^\bot_B(y)\), both yield \(j_B(\sigma,y)\).
    Thus extension preservation holds in every case. The equal-effect
    case is immediate from the identity maps, completing the theorem.

??? proof "Exercise: effect inclusion is natural (supplementary derivation)"

    Write \(M=M_{\mathcal E}\), \(N=M_{\mathcal E'}\),
    \(i_A=i_A^{\mathcal E,\mathcal E'}\).
    For an arbitrary morphism \(h:A\to B\), the functor-action identity
    and the two preservation conditions give

    \[
    \begin{aligned}
    Nh\circ i_A
      &=(\eta_B^{\mathcal E'}\circ h)^N\circ i_A\\
      &=(i_B\circ\eta_B^{\mathcal E}\circ h)^N\circ i_A\\
      &=i_B\circ(\eta_B^{\mathcal E}\circ h)^M\\
      &=i_B\circ Mh.
    \end{aligned}
    \]

    The first and last equalities use the hint from page 1.
    The second uses unit preservation at \(B\).
    The third uses extension preservation with
    \(f=\eta_B^{\mathcal E}\circ h:A\to MB\).
    All four lines have type \(MA\to NB\).
    Since this holds for every \(h\) and each \(i_A\) is a morphism,
    the family assembles into a natural transformation \(i:M\Rightarrow N\).

## Common Mistakes

- Memory extension uses the updated state \(\sigma'\), not the initial state \(\sigma\).
- A divergent computation returns no pair; \(\bot\) is not a state-result pair.
- The two-effect object lifts \(\Sigma\times P\) inside the function space.
- Unit and extension preservation imply naturality; naturality must not be assumed in its proof.
