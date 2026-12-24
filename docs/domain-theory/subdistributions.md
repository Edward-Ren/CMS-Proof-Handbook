# Problem 5.2(a--e): Subdistributions, Functors and Based Posets

<small>Printed p. 55 · PDF viewer p. 65 · Textbook v0.13.16</small>

## Original Question

!!! note "Problem 5.2"

    In this exercise, we extend the finite distributions to countable distributions, which will be required to give denotational semantics to a probabilistic variant of Imp.

    Recall that a series is a sum
    \(\sum_{k=0}^{\infty}x_k\) over a sequence of real numbers
    \(x:\mathbb N\to\mathbb R\). It converges if the sequence of partial sums
    \(\sum_{k=0}^{n}x_k\) converges, and

    \[
    \sum_{k=0}^{\infty}x_k=\lim_{n\to\infty}\sum_{k=0}^{n}x_k.
    \]

    We say that a map \(\rho:X\to[0,1]\) has countable support if
    \(\operatorname{supp}\rho\) is countable, see problem 2.3 for the
    definition of support and section A.1 for the definition of countable. In
    this case, we get an injective map
    \(i:\operatorname{supp}\rho\to\mathbb N\), which we can invert on its image
    in the sense that \(i\) restricts to an isomorphism
    \(i:\operatorname{supp}\rho\to\operatorname{im}i\) with an inverse, say
    \(j:\operatorname{im}i\to\operatorname{supp}\rho\). From this, we can
    define a sequence \(\widetilde\rho\) by

    \[
    \widetilde\rho_k=
    \begin{cases}
    \rho(j(k)),&k\in\operatorname{im}i,\\
    0,&\text{otherwise}.
    \end{cases}
    \]

    Let us note that, if the series
    \(\sum_{k=0}^{\infty}\widetilde\rho_k\) converges for some choice of
    \(i:\operatorname{supp}\rho\to\mathbb N\), then it converges for all
    possible choices and always to the same value. This justifies the
    following definition. We define

    \[
    \sum_{x\in X}\rho(x)=\sum_{k=0}^{\infty}\widetilde\rho_k
    \]

    and call \(\rho\) a subdistribution if
    \(\sum_{x\in X}\rho(x)\leq1\).

    **a)** Show that \(\rho:\mathbb N\to[0,1]\) given by
    \(\rho(n)=\exp(-1-n)\), where \(\exp\) is the exponential function, is a
    subdistribution. Hint: Look up geometric series.

    **b)** Show every finite distribution in the sense of problem 2.3 is a
    subdistribution.

    This allows us do define the set \(\mathcal SX\) of subdistributions on
    \(X\).

    **c)** Show that \(\mathcal S\) can be extended to a functor
    \(\mathbf{Set}\to\mathbf{Set}\). Hint: You can use essentially the same
    definition on maps as for \(\mathcal D\) in problem 2.3, and you may use
    without proof that the forimage \(f^{-1}(U)\) of a countable set \(U\) is
    countable.

    Let us define the following order relation on \(\mathcal S(X)\):

    \[
    \rho\leq\gamma
    \quad\text{iff}\quad
    \operatorname{supp}\rho\subseteq\operatorname{supp}\gamma
    \ \text{and}\quad
    \forall x\in\operatorname{supp}\rho.\ \rho(x)=\gamma(x).
    \]

    **d)** Show that \(\leq\) is a partial order on \(\mathcal S(X)\).

    **e)** Determine the least element of the poset \(\mathcal S(X)\).

!!! note "Textbook terminology note"

    The textbook prints “forimage” in part (c), together with the notation
    \(f^{-1}(U)\). The proof below uses the standard term **preimage** for
    \(f^{-1}(U)\). The support argument uses the image of a countable support,
    which is countable; it does not use a claim that an arbitrary preimage of
    a countable set is countable.

## Problem 5.2(a)

### Original Question

Show that \(\rho:\mathbb N\to[0,1]\) given by
\(\rho(n)=\exp(-1-n)\), where \(\exp\) is the exponential function, is a
subdistribution. Hint: Look up geometric series.

### Given and Goal

For \(n\in\mathbb N\), define

\[
\rho(n)=e^{-1-n}.
\]

We must show that its values lie in \([0,1]\), its support is countable, its
series converges, and its total probability is at most \(1\).

### Proof Sketch

Rewrite the sequence as a geometric sequence with ratio \(e^{-1}\). Every term
is positive, so the support is \(\mathbb N\), and the geometric-series formula
gives the total mass.

### Complete Proof

???+ proof "Subdistribution calculation"

    Since \(e>1\) and \(n\geq0\),

    \[
    0<\rho(n)=e^{-1-n}=e^{-1}(e^{-1})^n\leq e^{-1}<1.
    \]

    Hence \(\rho(n)\in[0,1]\) for every \(n\in\mathbb N\). The same formula
    gives \(\rho(n)>0\) for every \(n\), so

    \[
    \operatorname{supp}\rho
    =\{n\in\mathbb N\mid\rho(n)\neq0\}
    =\mathbb N.
    \]

    The support is countable. The total probability is the geometric series

    \[
    \begin{aligned}
    \sum_{n\in\mathbb N}\rho(n)
    &=\sum_{n=0}^{\infty}e^{-1-n}\\
    &=e^{-1}\sum_{n=0}^{\infty}(e^{-1})^n\\
    &=\frac{e^{-1}}{1-e^{-1}}
    =\frac{1}{e-1}.
    \end{aligned}
    \]

    The ratio \(e^{-1}\) lies in \((0,1)\), so the geometric series converges.
    Since \(e>2\), we have
    \[
    \frac{1}{e-1}<1.
    \]
    Thus \(\sum_{n\in\mathbb N}\rho(n)\leq1\), and \(\rho\) is a
    subdistribution.

## Problem 5.2(b)

### Original Question

Show every finite distribution in the sense of problem 2.3 is a
subdistribution.

### Given and Goal

Let \(p\in\mathcal DX\). Then \(p:X\to[0,1]\), its support is finite, and

\[
\sum_{x\in\operatorname{supp}p}p(x)=1.
\]

We must show \(p\in\mathcal SX\).

### Proof Sketch

The finite support is countable, and the sum over it is a finite convergent
sum. Its value is \(1\), which satisfies the subdistribution bound.

### Complete Proof

???+ proof "Finite distributions are subdistributions"

    Let \(p\in\mathcal DX\). By definition,
    \(\operatorname{supp}p\) is finite, hence countable. Since \(p(x)=0\)
    outside its support, the sum over \(X\) is the finite sum

    \[
    \sum_{x\in X}p(x)
    =\sum_{x\in\operatorname{supp}p}p(x)
    =1.
    \]

    Every finite sum converges, and \(1\leq1\). Therefore \(p\) is a
    subdistribution, so

    \[
    \mathcal DX\subseteq\mathcal SX.
    \]

## Problem 5.2(c)

### Original Question

Show that \(\mathcal S\) can be extended to a functor
\(\mathbf{Set}\to\mathbf{Set}\). Hint: You can use essentially the same
definition on maps as for \(\mathcal D\) in problem 2.3, and you may use
without proof that the forimage \(f^{-1}(U)\) of a countable set \(U\) is
countable.

### Given and Goal

For every set \(X\), \(\mathcal SX\) is the set of maps
\(\rho:X\to[0,1]\) with countable support and total mass at most \(1\). For
\(f:X\to Y\), construct

\[
\mathcal Sf:\mathcal SX\to\mathcal SY.
\]

### Proof Sketch

Push a subdistribution forward by summing its mass over each preimage. The
support becomes the image of the original countable support. The non-negative
terms can be regrouped by fibres, so total mass is preserved. Identity and
composition then follow from the same fibre calculations.

### Complete Proof

???+ proof "Subdistribution functor"

    Let \(f:X\to Y\) and \(\rho\in\mathcal SX\). Write
    \(T=\operatorname{supp}\rho\). Define

    \[
    (\mathcal Sf)(\rho)(y)
    =
    \sum_{x\in T\cap f^{-1}(\{y\})}\rho(x)
    \qquad(y\in Y).
    \]

    The sum is a subseries of
    \(\sum_{x\in T}\rho(x)\). Its terms are non-negative, and the latter
    series converges because \(\rho\) is a subdistribution. Therefore the
    displayed sum converges and

    \[
    0\leq(\mathcal Sf)(\rho)(y)
    \leq\sum_{x\in T}\rho(x)\leq1.
    \]

    Thus \((\mathcal Sf)(\rho):Y\to[0,1]\). Since every \(\rho(x)\) with
    \(x\in T\) is positive,

    \[
    \operatorname{supp}((\mathcal Sf)(\rho))=f[T].
    \]

    The set \(T\) is countable, so its image \(f[T]\) is countable. Hence the
    pushforward has countable support. The fibres
    \(T\cap f^{-1}(\{y\})\), for \(y\in f[T]\), partition \(T\). Regrouping
    non-negative summands by this countable partition gives

    \[
    \begin{aligned}
    \sum_{y\in Y}(\mathcal Sf)(\rho)(y)
    &=\sum_{y\in f[T]}
      \sum_{x\in T\cap f^{-1}(\{y\})}\rho(x)\\
    &=\sum_{x\in T}\rho(x)\\
    &\leq1.
    \end{aligned}
    \]

    Therefore \((\mathcal Sf)(\rho)\in\mathcal SY\), and
    \(\mathcal Sf:\mathcal SX\to\mathcal SY\) is well-defined.

    For the identity function, let \(y\in X\). Then

    \[
    \begin{aligned}
    (\mathcal S(\mathrm{id}_X))(\rho)(y)
    &=\sum_{x\in T\cap\mathrm{id}_X^{-1}(\{y\})}\rho(x)\\
    &=\sum_{x\in T\cap\{y\}}\rho(x)
    =\rho(y).
    \end{aligned}
    \]

    This includes \(y\notin T\), when both sides are \(0\). Hence
    \[
    \mathcal S(\mathrm{id}_X)=\mathrm{id}_{\mathcal SX}.
    \]

    Let \(g:Y\to Z\), let \(\rho\in\mathcal SX\), and let \(z\in Z\). Using
    \(T=\operatorname{supp}\rho\), the fibres of \(f\) give

    \[
    \begin{aligned}
    (\mathcal S(g\circ f))(\rho)(z)
    &=\sum_{x\in T\cap(g\circ f)^{-1}(\{z\})}\rho(x)\\
    &=\sum_{y\in f[T]\cap g^{-1}(\{z\})}
      \sum_{x\in T\cap f^{-1}(\{y\})}\rho(x)\\
    &= (\mathcal Sg)((\mathcal Sf)(\rho))(z).
    \end{aligned}
    \]

    The second equality regroups the non-negative summands according to the
    unique intermediate value \(y=f(x)\). The regrouping is valid for the
    countable series because all terms are non-negative. Equality holds for
    every \(z\in Z\), so

    \[
    \mathcal S(g\circ f)=\mathcal Sg\circ\mathcal Sf.
    \]

    The object assignment \(X\mapsto\mathcal SX\) and the morphism assignment
    \(f\mapsto\mathcal Sf\) therefore define a functor
    \[
    \mathcal S:\mathbf{Set}\to\mathbf{Set}.
    \]

## Problem 5.2(d)

### Original Question

Define

\[
\rho\leq\gamma
\quad\text{iff}\quad
\operatorname{supp}\rho\subseteq\operatorname{supp}\gamma
\ \text{and}\quad
\forall x\in\operatorname{supp}\rho.\ \rho(x)=\gamma(x).
\]

Show that \(\leq\) is a partial order on \(\mathcal S(X)\).

### Given and Goal

Let \(\rho,\gamma,\lambda\in\mathcal SX\). The relation compares support
inclusion and equality of values on the smaller support. We must prove
reflexivity, antisymmetry, and transitivity.

### Proof Sketch

Reflexivity is immediate. For antisymmetry, the two order relations give
support inclusion in both directions, hence equal supports; equality on the
common support and zero values outside it give equality of the functions.
Transitivity combines support inclusion and equality on the first support.

### Complete Proof

???+ proof "Partial-order laws"

    **Reflexivity.** For \(\rho\in\mathcal SX\),
    \(\operatorname{supp}\rho\subseteq\operatorname{supp}\rho\), and
    \(\rho(x)=\rho(x)\) for every \(x\in\operatorname{supp}\rho\). Hence
    \(\rho\leq\rho\).

    **Antisymmetry.** Suppose \(\rho\leq\gamma\) and \(\gamma\leq\rho\). Then

    \[
    \operatorname{supp}\rho\subseteq\operatorname{supp}\gamma
    \quad\text{and}\quad
    \operatorname{supp}\gamma\subseteq\operatorname{supp}\rho,
    \]

    so
    \[
    \operatorname{supp}\rho=\operatorname{supp}\gamma.
    \]

    If \(x\) belongs to this common support, the relation
    \(\rho\leq\gamma\) gives \(\rho(x)=\gamma(x)\). If \(x\) is outside the
    common support, then \(\rho(x)=0=\gamma(x)\) by the definition of support.
    Thus \(\rho(x)=\gamma(x)\) for every \(x\in X\), so \(\rho=\gamma\).

    **Transitivity.** Suppose \(\rho\leq\gamma\) and \(\gamma\leq\lambda\).
    Then
    \[
    \operatorname{supp}\rho
    \subseteq\operatorname{supp}\gamma
    \subseteq\operatorname{supp}\lambda.
    \]
    For every \(x\in\operatorname{supp}\rho\),
    \[
    \rho(x)=\gamma(x)=\lambda(x).
    \]
    Therefore \(\rho\leq\lambda\).

    The relation is reflexive, antisymmetric, and transitive. Hence
    \((\mathcal SX,\leq)\) is a poset.

## Problem 5.2(e)

### Original Question

Determine the least element of the poset \(\mathcal S(X)\).

### Given and Goal

Define the zero function

\[
\bot_X:X\to[0,1],\qquad \bot_X(x)=0\quad(x\in X).
\]

We must prove that \(\bot_X\in\mathcal SX\) and that
\(\bot_X\leq\rho\) for every \(\rho\in\mathcal SX\).

### Proof Sketch

The zero function has empty support and total mass \(0\). Its support is
therefore contained in every support, and equality on its support is
vacuously true.

### Complete Proof

???+ proof "The zero subdistribution is least"

    The support of \(\bot_X\) is

    \[
    \operatorname{supp}\bot_X
    =\{x\in X\mid\bot_X(x)\neq0\}
    =\varnothing.
    \]

    The empty set is countable, and the empty series has value \(0\). Hence

    \[
    \sum_{x\in X}\bot_X(x)=0\leq1,
    \]

    so \(\bot_X\in\mathcal SX\).

    Let \(\rho\in\mathcal SX\). Since
    \(\operatorname{supp}\bot_X=\varnothing\),

    \[
    \operatorname{supp}\bot_X\subseteq\operatorname{supp}\rho.
    \]

    The condition
    \(\forall x\in\operatorname{supp}\bot_X.\ \bot_X(x)=\rho(x)\) is
    vacuously true because there is no \(x\in\varnothing\). Therefore
    \(\bot_X\leq\rho\).

    Thus \(\bot_X\) is the least element of \(\mathcal SX\), and
    \((\mathcal SX,\leq,\bot_X)\) is a based poset. The zero function
    \(\bot_X\) is the element; its support is the separate set
    \(\varnothing\).

## Key Difficulties

- Countable support permits an infinite series, so convergence must be checked
  before using total mass.
- In the pushforward, the fibres of \(f\) partition the original support.
  Regrouping their non-negative masses preserves the total.
- The order is not ordinary pointwise order. It requires support inclusion and
  equality on the smaller support.
- Antisymmetry needs equality of supports before values outside the support can
  be compared.
- The least element is the zero function, whose support is empty.
