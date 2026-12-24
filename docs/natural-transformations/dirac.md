# Problem 3.4(a): Dirac Natural Transformation

<small>Printed p. 31 · PDF viewer p. 41 · Uses Problem 2.3(c), printed p. 22</small>

## Original Question

!!! note "Problem 3.4"

    In problem 2.3, we introduced the functor \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) that provides finite probability distributions over set.

    **a)** Show that the maps \(\eta_X\) from problem 2.3 form a natural transformation \(\mathrm{Id}_{\mathbf{Set}}\Rightarrow\mathcal D\).

## Prerequisites

Problem 2.3(b) defines, for \(f:X\to Y\),

\[
(\mathcal Df)(p)(y)=
\sum_{\substack{z\in X\\f(z)=y}}p(z).
\]

Here \(\{z\in X\mid f(z)=y\}=f^{-1}(\{y\})\) is the preimage of \(y\): the
elements of \(X\) sent to \(y\). This is a set-valued operation
\(f^{-1}:\mathcal P(Y)\to\mathcal P(X)\), not an inverse function.

Problem 2.3(c) defines the Dirac component

\[
\eta_X:X\to\mathcal DX,\qquad
\eta_X(x)=\delta_x,
\]

where

\[
\delta_x(z)=
\begin{cases}
1,&z=x,\\
0,&z\neq x.
\end{cases}
\]

These are already established constructions. They are reused here.

## Proof goal

For every \(f:X\to Y\), prove

\[
\mathcal Df\circ\eta_X=\eta_Y\circ f.
\]

<table class="commutative-diagram" aria-label="Naturality square for Dirac distributions">
  <tr>
    <td class="diagram-object">\(X\)</td>
    <td class="diagram-horizontal" aria-label="eta sub X">&mdash;&mdash; \(\eta_X\) &mdash;&mdash;&rarr;</td>
    <td class="diagram-object">\(\mathcal DX\)</td>
  </tr>
  <tr>
    <td class="diagram-vertical" aria-label="f">\(f\)<br>&darr;</td>
    <td class="diagram-center">&nbsp;</td>
    <td class="diagram-vertical" aria-label="D of f">\(\mathcal Df\)<br>&darr;</td>
  </tr>
  <tr>
    <td class="diagram-object">\(Y\)</td>
    <td class="diagram-horizontal" aria-label="eta sub Y">&mdash;&mdash; \(\eta_Y\) &mdash;&mdash;&rarr;</td>
    <td class="diagram-object">\(\mathcal DY\)</td>
  </tr>
</table>

## Complete proof

???+ proof "Naturality by pointwise equality at two levels"

    Let \(f:X\to Y\), \(x\in X\), and \(y\in Y\). The upper-right path gives

    \[
    \begin{aligned}
    ((\mathcal Df\circ\eta_X)(x))(y)
    &=(\mathcal Df)(\eta_X(x))(y)\\
    &=\sum_{\substack{z\in X\\f(z)=y}}\eta_X(x)(z)\\
    &=
    \begin{cases}
    1,&f(x)=y,\\
    0,&f(x)\neq y.
    \end{cases}
    \end{aligned}
    \]

    The sum is \(1\) exactly when the fibre over \(y\) contains \(x\); all
    other terms are \(0\).

    The lower-left path gives

    \[
    ((\eta_Y\circ f)(x))(y)
    =\eta_Y(f(x))(y)
    =
    \begin{cases}
    1,&y=f(x),\\
    0,&y\neq f(x).
    \end{cases}
    \]

    These values are equal because \(f(x)=y\) iff \(y=f(x)\). Thus the two
    distributions agree at every \(y\in Y\):

    \[
    (\mathcal Df\circ\eta_X)(x)=(\eta_Y\circ f)(x).
    \]

    Since this holds for every \(x\in X\), pointwise equality at the outer
    level gives

    \[
    \mathcal Df\circ\eta_X=\eta_Y\circ f.
    \]

    Therefore

    \[
    \eta:\mathrm{Id}_{\mathbf{Set}}\Rightarrow\mathcal D
    \]

    is a natural transformation.

## Key Difficulties

- The proof reuses the pushforward formula and the Dirac definition from
  Problem 2.3; neither construction is rebuilt here.
- The fibre sum is \(1\) when \(f(x)=y\) and \(0\) otherwise.
- Pointwise equality is applied first to distributions \(Y\to[0,1]\), then to
  the outer functions \(X\to\mathcal DY\).
