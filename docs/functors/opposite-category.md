# Exercise E3.10(a): Opposite Category Functor

<small>Printed p. 29 · PDF viewer p. 39</small>

## Original Question

!!! note "Exercise E3.10"

    The opposite of a category \(\mathcal C\) is the category \(\mathcal C^{op}\) with object \(\lvert\mathcal C^{op}\rvert=\lvert\mathcal C\rvert\) and morphism \(\mathcal C^{op}(A,B)=\mathcal C(B,A)\), that is, \(\mathcal C^{op}\) has the same objects as \(\mathcal C\) but morphisms point in the reverse direction.

    Let \(A\) be a fixed set.

    **a)** Define a functor \(H:\mathbf{Set}^{op}\to\mathbf{Set}\) given on objects by mapping a set \(X\) to the set of maps \(X\to A\), that is, by \(HX=A^X\).

## Prerequisites

For a set \(X\),

\[
HX=A^X=\{p\mid p:X\to A\}.
\]

If \(f:X\to Y\) in \(\mathbf{Set}\), then \(f^{op}:Y\to X\) in
\(\mathbf{Set}^{op}\). The superscript \(op\) records the reversed categorical
direction; it does not assert that \(f\) has an inverse.

## Proof goal

Define the action of \(H\) on \(f^{op}\) and prove

\[
H(\mathrm{id}_X^{op})=\mathrm{id}_{HX},
\qquad
H(f^{op}\circ g^{op})
=H(f^{op})\circ H(g^{op}).
\]

## Complete proof

???+ proof "Precomposition defines the functor"

    Let \(f:X\to Y\) in \(\mathbf{Set}\). A morphism
    \(f^{op}:Y\to X\) must be sent to a function \(HY\to HX\). Define

    \[
    H(f^{op}):A^Y\to A^X,\qquad
    H(f^{op})(p)=p\circ f.
    \]

    Here \(p\in A^Y\) means \(p:Y\to A\). Therefore
    \(p\circ f:X\to A\), so \(p\circ f\in A^X\). This proves
    well-definedness. The function \(H(f^{op})\) accepts \(p\) because its
    domain is \(A^Y\), and precomposition changes its type from \(Y\to A\) to
    \(X\to A\).

    For the identity,

    \[
    H(\mathrm{id}_X^{op})(p)
    =p\circ\mathrm{id}_X
    =p
    =\mathrm{id}_{HX}(p).
    \]

    Hence \(H(\mathrm{id}_X^{op})=\mathrm{id}_{HX}\) by pointwise equality.

    Let \(f:X\to Y\), \(g:Y\to Z\), and \(p:Z\to A\). In the opposite
    category,

    \[
    f^{op}\circ_{op}g^{op}=(g\circ f)^{op}.
    \]

    Thus

    \[
    \begin{aligned}
    H(f^{op}\circ_{op}g^{op})(p)
    &=H((g\circ f)^{op})(p)\\
    &=p\circ(g\circ f)\\
    &=(p\circ g)\circ f\\
    &=H(f^{op})(H(g^{op})(p))\\
    &=(H(f^{op})\circ H(g^{op}))(p).
    \end{aligned}
    \]

    This holds for every \(p\in A^Z\), so pointwise equality proves the
    composition law. Therefore \(H:\mathbf{Set}^{op}\to\mathbf{Set}\) is a
    functor.

## Key Difficulties

- \(H\) sends the set \(X\) to the function set \(A^X\); its input is therefore
  a function \(p:X\to A\), not an element of \(X\).
- Precomposition with \(f:X\to Y\) changes \(p:Y\to A\) into
  \(p\circ f:X\to A\), which explains the reversed direction.
- The identity is written \(\mathrm{id}_X^{op}\) because it is the identity
  morphism in \(\mathbf{Set}^{op}\).
- Functor laws are equalities of functions, so pointwise equality is the final
  proof step.
