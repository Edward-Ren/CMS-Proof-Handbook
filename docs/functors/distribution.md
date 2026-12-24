# Problem 2.3(b) and (c): Probability Distributions

<small>Printed pp. 21--22 · PDF viewer pp. 31--32</small>

## Original Question

!!! note "Problem 2.3"

    Let \(X\) be a set and denote by \([0,1]\) the unit interval consisting of the real numbers from 0 to 1. For a map \(\delta:X\to[0,1]\) we define the support of \(\delta\) by

    \[
    \operatorname{supp}\delta=\{x\in X\mid\delta(x)\neq0\}.
    \]

    A finite (probability) distribution over \(X\) is a map \(\delta:X\to[0,1]\) such that \(\operatorname{supp}\delta\) is finite and

    \[
    \sum_{x\in\operatorname{supp}\delta}\delta(x)=1.
    \]

    We denote by \(\mathcal DX\) the set of finite distributions over \(X\).

    **b)** Show that \(\mathcal D\) extends to a functor \(\mathbf{Set}\to\mathbf{Set}\).

    **c)** Show that for every set \(X\) there is a map \(\eta_X:X\to\mathcal DX\).

## Prerequisites

For \(\delta\in\mathcal DX\), its support is finite and its values sum to \(1\).
For \(f:X\to Y\), probabilities of points with the same image must be
combined.

For \(f:X\to Y\) and \(y\in Y\), the preimage of the singleton \(\{y\}\) is

\[
\boxed{f^{-1}(\{y\})=\{x\in X\mid f(x)=y\}}.
\]

It is the set of all elements in \(X\) that \(f\) maps to \(y\). The types have
different roles: \(f:X\to Y\) maps individual elements, \(y\in Y\) is the
selected output, \(f^{-1}(\{y\})\subseteq X\) collects its inputs, and \(p(x)\)
is the probability assigned to \(x\). Therefore

\[
(\mathcal Df)(p)(y)
=\underbrace{\sum_{x\in f^{-1}(\{y\})}
  \underbrace{p(x)}_{\text{original probability}}}
  _{\text{all elements mapped to }y}.
\]

The construction first finds the elements mapped to \(y\), then adds their
original probabilities. More generally,

\[
f^{-1}:\mathcal P(Y)\to\mathcal P(X)
\]

maps subsets of \(Y\) to subsets of \(X\). It is not an inverse function
\(Y\to X\), and \(f\) need not be invertible.

## Proof goal

For (b), define \(\mathcal Df:\mathcal DX\to\mathcal DY\) and prove the
identity and composition laws. For (c), construct a map
\(\eta_X:X\to\mathcal DX\).

## Complete proof of (b)

???+ proof "Distribution functor"

    Let \(f:X\to Y\), let \(p\in\mathcal DX\), and write
    \(S=\operatorname{supp}p\). Define

    \[
    (\mathcal Df)(p)(y)
    =
    \sum_{\substack{x\in S\\f(x)=y}}p(x)
    \qquad(y\in Y).
    \]

    The summation condition selects the fibre \(f^{-1}(\{y\})\) inside the
    support. If two support points have the same image \(y\), their
    probabilities are added. The formula defines a function
    \(Y\to[0,1]\): all terms are non-negative and the sum is at most
    \(\sum_{x\in S}p(x)=1\). Its support is \(f[S]\), which is finite, and

    \[
    \sum_{y\in\operatorname{supp}((\mathcal Df)(p))}
    (\mathcal Df)(p)(y)
    =
    \sum_{x\in S}p(x)=1.
    \]

    Hence \((\mathcal Df)(p)\in\mathcal DY\), so
    \(\mathcal Df:\mathcal DX\to\mathcal DY\) is well-defined.

    For the identity function, pointwise equality gives

    \[
    (\mathcal D(\mathrm{id}_X))(p)(y)
    =
    \sum_{\substack{x\in S\\x=y}}p(x)
    =
    p(y)
    =
    (\mathrm{id}_{\mathcal DX})(p)(y).
    \]

    Now let \(g:Y\to Z\), let \(z\in Z\), and use the same \(S\). Grouping the
    finite sum by the intermediate value \(y=f(x)\),

    \[
    \begin{aligned}
    (\mathcal D(g\circ f))(p)(z)
    &=\sum_{\substack{x\in S\\g(f(x))=z}}p(x)\\
    &=\sum_{\substack{y\in f[S]\\g(y)=z}}
      \sum_{\substack{x\in S\\f(x)=y}}p(x)\\
    &=(\mathcal Dg)((\mathcal Df)(p))(z).
    \end{aligned}
    \]

    Equality holds for every \(p\in\mathcal DX\) and \(z\in Z\). Therefore

    \[
    \mathcal D(\mathrm{id}_X)=\mathrm{id}_{\mathcal DX},
    \qquad
    \mathcal D(g\circ f)=\mathcal Dg\circ\mathcal Df.
    \]

    Thus \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) is a functor.

## Complete proof of (c)

???+ proof "Dirac distribution"

    Let \(X\) be a set. For \(x\in X\), define

    \[
    \delta_x:X\to[0,1],\qquad
    \delta_x(z)=
    \begin{cases}
    1,&z=x,\\
    0,&z\neq x.
    \end{cases}
    \]

    This formula is the definition of the distribution concentrated at \(x\);
    it is not determined by the type \(X\to[0,1]\). The input \(x\) selects
    the point carrying probability \(1\), while \(z\) is the argument at which
    the resulting distribution is evaluated.

    The support is \(\operatorname{supp}\delta_x=\{x\}\), so it is finite, and

    \[
    \sum_{z\in\operatorname{supp}\delta_x}\delta_x(z)
    =\delta_x(x)=1.
    \]

    Hence \(\delta_x\in\mathcal DX\). Defining

    \[
    \eta_X:X\to\mathcal DX,\qquad \eta_X(x)=\delta_x
    \]

    gives the required map. If \(X=\varnothing\), this is the unique function
    \(\varnothing\to\mathcal D\varnothing\).

## Key Difficulties

- In \((\mathcal Df)(p)(y)\), the sum ranges over support points in the
  preimage of \(y\), so coinciding images require addition.
- \((\mathcal Df)(p)\) is itself a function \(Y\to[0,1]\), not merely a
  numerical sum.
- In the Dirac formula, \(x\) chooses the point mass and \(z\) is the
  evaluation variable.
