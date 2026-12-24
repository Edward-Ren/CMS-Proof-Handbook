# Exercise E3.8: Inclusion as a Natural Transformation

<small>Printed p. 27 · PDF viewer p. 37 · Lemma 2.9 on printed p. 18</small>

## Original Question

!!! note "Exercise E3.8"

    Prove that the family of inclusions \(i_X:X\to U(EX)\) from lemma 2.9 form a natural transformation \(i:\mathrm{Id}_{\mathrm{Set}}\to U\circ E\).

## Prerequisites

The extension functor \(E:\mathbf{Set}\to\mathbf{Set}_{\bullet}\) adds a fresh
basepoint:

\[
EX=\bigl(\{0\}\cup\{(1,x)\mid x\in X\},0\bigr).
\]

The forgetful functor \(U:\mathbf{Set}_{\bullet}\to\mathbf{Set}\) forgets which
element is distinguished. It retains the whole underlying set, including
\(0\):

\[
U(EX)=\{0\}\cup\{(1,x)\mid x\in X\}.
\]

For \(f:X\to Y\),

\[
(Ef)(0)=0,\qquad (Ef)(1,x)=(1,f(x)).
\]

Set \(F=\mathrm{Id}_{\mathbf{Set}}\) and \(G=U\circ E\). Then

\[
FX=X,\qquad Ff=f,\qquad GX=U(EX),\qquad Gf=U(Ef).
\]

The component is

\[
i_X:FX=X\to GX=U(EX),\qquad i_X(x)=(1,x).
\]

## Proof goal

For every \(f:X\to Y\), prove the naturality equation

\[
U(Ef)\circ i_X=i_Y\circ f.
\]

<table class="commutative-diagram" aria-label="Naturality square for the inclusions">
  <tr>
    <td class="diagram-object">\(X\)</td>
    <td class="diagram-horizontal" aria-label="i sub X">&mdash;&mdash; \(i_X\) &mdash;&mdash;&rarr;</td>
    <td class="diagram-object">\(U(EX)\)</td>
  </tr>
  <tr>
    <td class="diagram-vertical" aria-label="f">\(f\)<br>&darr;</td>
    <td class="diagram-center">&nbsp;</td>
    <td class="diagram-vertical" aria-label="U of E f">\(U(Ef)\)<br>&darr;</td>
  </tr>
  <tr>
    <td class="diagram-object">\(Y\)</td>
    <td class="diagram-horizontal" aria-label="i sub Y">&mdash;&mdash; \(i_Y\) &mdash;&mdash;&rarr;</td>
    <td class="diagram-object">\(U(EY)\)</td>
  </tr>
</table>

## Complete proof

???+ proof "Naturality of the inclusion family"

    Let \(f:X\to Y\) and \(x\in X\). The upper path in the square gives

    \[
    \begin{aligned}
    (U(Ef)\circ i_X)(x)
    &=U(Ef)(i_X(x))\\
    &=U(Ef)(1,x)\\
    &=(1,f(x)).
    \end{aligned}
    \]

    The lower path gives

    \[
    (i_Y\circ f)(x)=i_Y(f(x))=(1,f(x)).
    \]

    Thus both paths agree at every \(x\in X\). Pointwise equality gives

    \[
    U(Ef)\circ i_X=i_Y\circ f.
    \]

    Therefore

    \[
    i:\mathrm{Id}_{\mathbf{Set}}\Rightarrow U\circ E
    \]

    is a natural transformation.

## Key Difficulties

- \(EX\) is a based set, while \(U(EX)\) is its underlying set. Forgetting the
  basepoint structure does not remove the element \(0\).
- The component \(i_X\) has codomain \(U(EX)\), not \(X\), so the tag
  \((1,x)\) is part of its type and definition.
- Since \(F=\mathrm{Id}_{\mathbf{Set}}\), \(FX=X\) and \(Ff=f\). The naturality
  square therefore becomes the displayed equation for \(U(Ef)\) and \(i_X\).
