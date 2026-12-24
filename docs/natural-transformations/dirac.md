# Problem 3.4(a) - Dirac Natural Transformation

## Textbook reference

| Item | Verified reference |
| --- | --- |
| Textbook | Henning Basold, *Two-Voice Semantics* |
| Version | v0.13.16 |
| Chapter | 3, Natural Transformations |
| Exercise | Problem 3.4(a) |
| Printed page | 31 |
| PDF viewer page inspected | 41 |
| Earlier definition used | Problem 2.3(c), printed page 22 |

The printed page number is the number printed in the textbook. The PDF viewer page is listed separately because the PDF contains ten pages before printed page 1.

## Original Question

!!! note "Original textbook question"

    **Problem 3.4** &mdash; In problem 2.3, we introduced the functor \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) that provides finite probability distributions over set.

    **a)** Show that the maps \(\eta_X\) from problem 2.3 form a natural transformation \(\mathrm{Id}_{\mathbf{Set}}\Rightarrow\mathcal D\).

This page proves only part (a), as requested.

## Prerequisite knowledge

For a function \(f:X\to Y\), the distribution functor acts by

\[
(\mathcal Df)(\delta)(y)=
\sum_{\substack{z\in\operatorname{supp}\delta\\f(z)=y}}\delta(z).
\]

The Dirac component from Problem 2.3(c) is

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

## Natural-transformation data

| Natural-transformation item | Concrete type or definition |
| --- | --- |
| Source functor | \(\mathrm{Id}_{\mathbf{Set}}:\mathbf{Set}\to\mathbf{Set}\) |
| Target functor | \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) |
| Component at \(X\) | \(\eta_X:X\to\mathcal DX\) |
| Input morphism | \(f:X\to Y\) |
| Naturality equation | \(\mathcal Df\circ\eta_X=\eta_Y\circ f\) |
| Equality to establish | Equality of functions \(X\to\mathcal DY\) |

For arbitrary \(f:X\to Y\), the naturality square is:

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

The top path is \(\mathcal Df\circ\eta_X\), and the bottom path is \(\eta_Y\circ f\).

## Complete proof

???+ proof "Naturality by two pointwise calculations"

    Let \(X\) and \(Y\) be sets and let \(f:X\to Y\) be a function. We prove

    \[
    \mathcal Df\circ\eta_X=\eta_Y\circ f.
    \]

    Both sides have type \(X\to\mathcal DY\). Let \(x\in X\) be arbitrary. To prove equality of the two distributions at \(x\), let \(y\in Y\) be arbitrary.

    For the upper-right path, the definition of \(\eta_X\) and the distribution functor gives

    \[
    \begin{aligned}
    ((\mathcal Df\circ\eta_X)(x))(y)
    &=(\mathcal Df)(\eta_X(x))(y)\\
    &=\sum_{\substack{z\in X\\f(z)=y}}\eta_X(x)(z)\\
    &=\begin{cases}
    1,&f(x)=y,\\
    0,&f(x)\neq y.
    \end{cases}
    \end{aligned}
    \]

    The last equality holds because \(\eta_X(x)\) is \(1\) at \(x\) and \(0\) at every other element. If \(f(x)=y\), the sum contains the single nonzero term at \(z=x\); if \(f(x)\neq y\), every term is zero.

    For the lower-left path, the definition of composition and of the Dirac component at \(Y\) gives

    \[
    \begin{aligned}
    ((\eta_Y\circ f)(x))(y)
    &=\eta_Y(f(x))(y)\\
    &=\begin{cases}
    1,&y=f(x),\\
    0,&y\neq f(x).
    \end{cases}
    \end{aligned}
    \]

    These two displayed values are equal because \(f(x)=y\) is equivalent to \(y=f(x)\). Hence, for the arbitrary \(y\in Y\),

    \[
    ((\mathcal Df\circ\eta_X)(x))(y)=((\eta_Y\circ f)(x))(y).
    \]

    By pointwise equality of functions \(Y\to[0,1]\),

    \[
    (\mathcal Df\circ\eta_X)(x)=(\eta_Y\circ f)(x).
    \]

    Finally, \(x\in X\) was arbitrary. By pointwise equality of functions \(X\to\mathcal DY\),

    \[
    \mathcal Df\circ\eta_X=\eta_Y\circ f.
    \]

    This is the naturality condition for the family \(\{\eta_X\}_X\). Therefore the Dirac maps form a natural transformation

    \[
    \eta:\mathrm{Id}_{\mathbf{Set}}\Rightarrow\mathcal D.
    \]

## Key difficulties

- The first pointwise comparison is in \(\mathcal DY\): both distributions must agree at every \(y\in Y\).
- The second pointwise comparison is in \(\mathcal D\): the resulting functions \(X\to\mathcal DY\) must agree at every \(x\in X\).
- The pushforward of a Dirac distribution remains Dirac, but its point moves from \(x\) to \(f(x)\).
