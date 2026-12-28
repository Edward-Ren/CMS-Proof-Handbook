# Monads and Extension Systems

<p class="exercise-meta">Monad definition and unnumbered exercise · Lecture 12, handwritten page 1</p>

## Motivation

Extension sequences \(f:A\to FB\) after an effectful input.
Monad multiplication instead removes one layer from a nested result
\(FFA\). These operations determine one another.

## Definition / Theorem Statement

A **monad** is a triple \((F,\eta,\mu)\), with an endofunctor
\(F:\mathcal C\to\mathcal C\) and natural transformations

\[
\eta:\operatorname{Id}_{\mathcal C}\Rightarrow F,\qquad
\mu:FF\Rightarrow F,
\]

satisfying, for every object \(A\),

\[
\begin{aligned}
\mu_A\circ\eta_{FA}&=\operatorname{id}_{FA},\\
\mu_A\circ F\eta_A&=\operatorname{id}_{FA},\\
\mu_A\circ F\mu_A&=\mu_A\circ\mu_{FA}.
\end{aligned}
\]

The first two equations are the unit laws; the third is associativity.
Naturality of multiplication says

\[
Fh\circ\mu_A=\mu_B\circ FFh\qquad(h:A\to B).
\]

### Original Question

> Exercise: Show that monads and extension systems are the same.
> [Hint: Prove \(Ff=(\eta_B\circ f)^F_{A,B}\).]

Here the hint uses an ordinary morphism \(f:A\to B\).

## Notation and Types

| Morphism | Type |
|---|---|
| \(\mu_A\) | \(FFA\to FA\) |
| \(\eta_{FA}\), \(F\eta_A\) | \(FA\to FFA\) |
| \(F\mu_A\), \(\mu_{FA}\) | \(FFFA\to FFA\) |
| \(Ff\), for \(f:A\to FB\) | \(FA\to FFB\) |
| \(\mu_B\circ Ff\) | \(FA\to FB\) |
| \((\operatorname{id}_{FA})^F_{FA,A}\) | \(FFA\to FA\) |

## Proof Sketch

From a monad define \(f^F=\mu_B\circ Ff\), and use naturality and the monad
laws to verify the extension laws. From extension define
\(\mu_A=(\operatorname{id}_{FA})^F\). Naturality of extension gives
both naturality of \(\mu\) and the useful identity \(f^F=\mu_B\circ Ff\).
The extension laws then give the monad laws. Finally check that each
construction recovers the original data.

## Complete Formal Proof

??? proof "Both constructions and their inverses (supplementary derivation)"

    **From a monad to an extension system.** Keep \(F,\eta\), and for
    \(f:A\to FB\) set \(f^F=\mu_B\circ Ff:FA\to FB\).
    This is a morphism because both factors are morphisms with matching types.

    For (E1), naturality of \(\eta\) at \(f:A\to FB\) gives
    \(Ff\circ\eta_A=\eta_{FB}\circ f\). Hence

    \[
    f^F\circ\eta_A
      =\mu_B\circ\eta_{FB}\circ f
      =\operatorname{id}_{FB}\circ f=f.
    \]

    The penultimate equality is the first monad unit law.
    The second monad unit law gives (E2) directly:

    \[
    (\eta_A)^F=\mu_A\circ F\eta_A=\operatorname{id}_{FA}.
    \]

    For (E3), let \(g:B\to FC\). Functoriality, associativity of the
    monad, and naturality of \(\mu\) at \(g\) give

    \[
    \begin{aligned}
    (g^F\circ f)^F
      &=\mu_C\circ F(\mu_C\circ Fg\circ f)\\
      &=\mu_C\circ F\mu_C\circ FFg\circ Ff\\
      &=\mu_C\circ\mu_{FC}\circ FFg\circ Ff\\
      &=\mu_C\circ Fg\circ\mu_B\circ Ff\\
      &=g^F\circ f^F.
    \end{aligned}
    \]

    In the fourth line, \(\mu_{FC}\circ FFg=Fg\circ\mu_B\).
    Every line has type \(FA\to FC\); reassociation uses associativity
    of composition in \(\mathcal C\).

    For extension naturality take \(a:A'\to A\), \(b:B\to B'\). Then

    \[
    \begin{aligned}
    (Fb\circ f\circ a)^F
      &=\mu_{B'}\circ FFb\circ Ff\circ Fa\\
      &=Fb\circ\mu_B\circ Ff\circ Fa\\
      &=Fb\circ f^F\circ Fa.
    \end{aligned}
    \]

    The first equality uses functoriality, the second naturality of
    \(\mu\) at \(b\). Unit naturality is part of the given monad.

    **From an extension system to a monad.** Keep \(F,\eta\) and put

    \[
    \mu_A=(\operatorname{id}_{FA})^F_{FA,A}:FFA\to FA.
    \]

    Naturality of extension in its source variable gives, for \(f:A\to FB\),

    \[
    f^F=(\operatorname{id}_{FB}\circ f)^F
       =(\operatorname{id}_{FB})^F\circ Ff
       =\mu_B\circ Ff. \tag{*}
    \]

    The teacher's hint follows separately from the same naturality and (E2):

    \[
    (\eta_B\circ h)^F=(\eta_B)^F\circ Fh=Fh
    \quad(h:A\to B).
    \]

    For \(h:A\to B\), target naturality applied to
    \(\operatorname{id}_{FA}:FA\to FA\) gives
    \(Fh\circ\mu_A=(Fh)^F_{FA,B}\).
    Source naturality applied to \(\operatorname{id}_{FB}\) gives
    \((Fh)^F_{FA,B}=\mu_B\circ FFh\).
    Thus \(\mu:FF\Rightarrow F\) is natural.

    The first unit law is (E1) for \(\operatorname{id}_{FA}:FA\to FA\):

    \[
    \mu_A\circ\eta_{FA}=\operatorname{id}_{FA}.
    \]

    By (*) and (E2), the second unit law is

    \[
    \mu_A\circ F\eta_A=(\eta_A)^F=\operatorname{id}_{FA}.
    \]

    For associativity, (*) applied to \(\mu_A:FFA\to FA\) yields
    \(\mu_A\circ F\mu_A=(\mu_A)^F_{FFA,A}\).
    Apply (E3) to
    \(f=\operatorname{id}_{FFA}:FFA\to F(FA)\) and
    \(g=\operatorname{id}_{FA}:FA\to FA\):

    \[
    \begin{aligned}
    (\mu_A)^F_{FFA,A}
       &=(g^F\circ f)^F\\
       &=g^F\circ f^F\\
       &=\mu_A\circ\mu_{FA}.
    \end{aligned}
    \]

    These are morphisms \(FFFA\to FA\), proving the final monad law.

    **The constructions are inverse.** Starting with a monad, the
    reconstructed multiplication is

    \[
    (\operatorname{id}_{FA})^F
       =\mu_A\circ F(\operatorname{id}_{FA})=\mu_A
    \]

    by identity preservation. Starting with an extension system, its
    reconstructed extension is \(\mu_B\circ Ff=f^F\) by (*).
    Both constructions leave \(F\) and \(\eta\) unchanged. They therefore
    recover all the original data.

## Common Mistakes

- \(\eta_{FA}\) and \(F\eta_A\) share a type but need not be equal.
- The identity extended to define \(\mu_A\) is \(\operatorname{id}_{FA}\), not \(\operatorname{id}_A\).
- The third monad law concerns \(FFFA\), whereas the third extension law concerns \(FA\).
- Proving both constructions satisfy the laws is incomplete without proving that they are inverse.
