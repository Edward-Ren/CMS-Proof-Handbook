# Strong Extension Systems

<p class="exercise-meta">Definition 12.7 and Theorem 12.8 · Lecture 12, handwritten page 3</p>

## Motivation

An ordinary extension operator acts on the external set of morphisms.
Higher-order semantics needs extension to be a morphism between internal
function objects. In \(\omega\mathbf{CPO}\), this requires continuity
with respect to a varying function, in addition to continuity of each
extended function.

## Definition / Theorem Statement

**Definition 12.7.** An extension system \((F,\eta,(-)^F)\) on a Cartesian
closed category \(\mathcal C\) is **strong** if for all objects \(A,B\)
there is a morphism

\[
\operatorname{ext}_{A,B}:[A,FB]\to[FA,FB]
\]

such that

\[
\operatorname{rep}_{FA,FB}^{-1}
\circ\mathcal C(1,\operatorname{ext}_{A,B})
\circ\operatorname{rep}_{A,FB}
=(-)^F_{A,B}.
\]

This is the definition stated in the scan, using Lemma 12.6.

**Theorem 12.8.** The bottom extension system \(\mathbb B\) is strong on
\(\omega\mathbf{CPO}\).
The scan cites Lemma 8.7; in the available textbook v0.13.16, its
continuity argument for flat extension is on printed pp. 80–81.
The proof below supplies the corresponding argument for arbitrary lifted
\(\omega\)CPOs.

## Notation and Types

| Expression | Type |
|---|---|
| \(\operatorname{rep}_{A,FB}\) | \(\mathcal C(A,FB)\to\mathcal C(1,[A,FB])\) |
| \(\mathcal C(1,\operatorname{ext}_{A,B})\) | \(\mathcal C(1,[A,FB])\to\mathcal C(1,[FA,FB])\) |
| \(\operatorname{rep}_{FA,FB}^{-1}\) | \(\mathcal C(1,[FA,FB])\to\mathcal C(FA,FB)\) |

The middle map sends \(q\) to \(\operatorname{ext}_{A,B}\circ q\).
The equality says that representing \(f\), applying internal extension,
and returning to an external morphism gives exactly \(f^F\).

For lifting, \(\mathbb BP=P_\bot\) is \(P\) with a **fresh** least element.
Write \(\eta^\bot_P(x)\) for the copy of \(x\in P\).
The lifted order retains all comparisons in \(P\).
For \(f:P\to Q_\bot\), put

\[
\operatorname{ext}_{P,Q}(f)=f^{\mathbb B},\qquad
f^{\mathbb B}(u)=
\begin{cases}
\bot,&u=\bot,\\
f(x),&u=\eta^\bot_P(x).
\end{cases}
\]

The required internal morphism has type
\([P,Q_\bot]\to[P_\bot,Q_\bot]\), with continuous function spaces.

## Proof Sketch

A chain in \(P_\bot\) either stays at \(\bot\) or has an eventual tail
inside the copy of \(P\). This proves continuity of each \(f^{\mathbb B}\).
Then check the map \(f\mapsto f^{\mathbb B}\) pointwise at \(\bot\)
and at \(\eta^\bot_P(x)\). Pointwise suprema prove its continuity.
Finally verify the representation equation.

## Complete Formal Proof

??? proof "Theorem 12.8 (supplementary derivation)"

    **The lifted domain and individual extensions.** The order just
    described is a partial order with least element \(\bot\).
    Let \((u_n)\) be an increasing sequence in \(P_\bot\).
    If every \(u_n=\bot\), its supremum is \(\bot\).
    Otherwise choose \(N\) with \(u_N=\eta^\bot_P(x_N)\).
    For \(n\ge N\), write \(u_n=\eta^\bot_P(x_n)\); the \(x_n\) form
    an increasing sequence in \(P\). Its supremum gives

    \[
    \sup_n u_n=\eta^\bot_P(\sup_{n\ge N}x_n).
    \]

    The least-upper-bound property follows directly from the lifted
    order. Thus \(P_\bot\) is an \(\omega\)CPO and \(\eta^\bot_P\)
    is continuous.

    For continuous \(f:P\to Q_\bot\), its extension is monotone:
    comparisons from \(\bot\) use leastness, and comparisons between
    injected elements use monotonicity of \(f\).
    It preserves the supremum of an all-bottom chain.
    For the other case, continuity of \(f\) gives

    \[
    f^{\mathbb B}(\sup_n u_n)
       =f(\sup_{n\ge N}x_n)
       =\sup_{n\ge N}f(x_n)
       =\sup_n f^{\mathbb B}(u_n).
    \]

    Removing finitely many initial terms of an increasing sequence
    does not change its upper bounds, which justifies the last equality.
    Therefore \(f^{\mathbb B}\) is continuous.
    It is the unique strict extension of \(f\): strictness fixes its value
    at \(\bot\), and \(f^{\mathbb B}\circ\eta^\bot_P=f\) fixes all other values.
    The same argument applies to a based target \(Q\), using its least
    element instead of the fresh one. This proves the reflection used
    for lifting on the [adjunction page](adjunctions.md).

    **Continuity as a map of function spaces.** If \(f\le g\) pointwise,
    then both extensions have value \(\bot\) at \(\bot\), and
    \(f^{\mathbb B}(\eta^\bot_P(x))=f(x)\le g(x)
      =g^{\mathbb B}(\eta^\bot_P(x))\).
    Hence \(\operatorname{ext}_{P,Q}\) is monotone.

    Let \((f_n)\) be an increasing sequence in \([P,Q_\bot]\).
    Function-space suprema are pointwise by
    [Theorem 12.5](cartesian-closed.md). At \(\bot\),

    \[
    (\sup_n f_n)^{\mathbb B}(\bot)
       =\bot=\sup_n f_n^{\mathbb B}(\bot).
    \]

    At an injected element,

    \[
    (\sup_n f_n)^{\mathbb B}(\eta^\bot_P(x))
       =(\sup_n f_n)(x)
       =\sup_n f_n(x)
       =\sup_n f_n^{\mathbb B}(\eta^\bot_P(x)).
    \]

    Pointwise equality now proves
    \(\operatorname{ext}_{P,Q}(\sup_n f_n)
       =\sup_n\operatorname{ext}_{P,Q}(f_n)\).
    Thus \(\operatorname{ext}_{P,Q}\) is continuous, and hence is a
    morphism of \(\omega\mathbf{CPO}\).

    **Representation equation.** In this category
    \(\operatorname{rep}_{P,Q_\bot}(f):1\to[P,Q_\bot]\)
    sends \(*\) to \(f\). Postcomposing with \(\operatorname{ext}_{P,Q}\)
    sends \(*\) to \(f^{\mathbb B}\).
    Applying \(\operatorname{rep}^{-1}_{P_\bot,Q_\bot}\) recovers
    that function \(P_\bot\to Q_\bot\).
    This is precisely \((- )^{\mathbb B}_{P,Q}\), so Definition 12.7 holds.

## Common Mistakes

- Continuity of each \(f^{\mathbb B}\) does not by itself prove continuity of \(f\mapsto f^{\mathbb B}\).
- The newly adjoined bottom remains distinct from an old least element that \(P\) might already have.
- The representation equation is an equality between maps of external hom-sets.
- In the domain setting, an arbitrary set-theoretic operation on functions need not be an internal morphism.
