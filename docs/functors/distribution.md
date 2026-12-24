# Problem 2.3(b) — Probability Distribution Functor

## Textbook reference

| Item | Verified reference |
| --- | --- |
| Textbook | Henning Basold, *Two-Voice Semantics* |
| Version | v0.13.16 |
| Exercise | Problem 2.3(b) |
| Printed pages | 21–22 |
| PDF viewer pages inspected | 31–32 |

The printed page numbers are the numbers printed in the textbook. The PDF viewer page numbers are listed separately because the PDF includes ten pages before printed page 1.

## Original Question

The following is the relevant introductory text and the requested part, transcribed from the textbook.

!!! note "Original textbook context"

    **Problem 2.3** — Let \(X\) be a set and denote by \([0,1]\) the unit interval consisting of the real numbers from 0 to 1. For a map \(\delta:X\to[0,1]\) we define the **support** of \(\delta\) by

    \[
    \operatorname{supp}\delta=\{x\in X\mid\delta(x)\neq0\}.
    \]

    A **finite (probability) distribution** over \(X\) is a map \(\delta:X\to[0,1]\) such that \(\operatorname{supp}\delta\) is finite and

    \[
    \sum_{x\in\operatorname{supp}\delta}\delta(x)=1.
    \]

    We denote by \(\mathcal DX\) the set of finite distributions over \(X\).

    **b)** Show that \(\mathcal D\) extends to a functor \(\mathbf{Set}\to\mathbf{Set}\).

## Given

For every set \(X\), the set \(\mathcal DX\) consists of all functions \(\delta:X\to[0,1]\) whose support is finite and whose total probability is \(1\). Thus, if \(\delta\in\mathcal DX\), then

\[
\operatorname{supp}\delta=\{x\in X\mid\delta(x)\neq0\}
\]

is finite and

\[
\sum_{x\in\operatorname{supp}\delta}\delta(x)=1.
\]

For a function \(f:X\to Y\), we must construct a function

\[
\mathcal Df:\mathcal DX\to\mathcal DY.
\]

## To Prove

We must show that the object assignment \(X\mapsto\mathcal DX\) and the morphism assignment \(f\mapsto\mathcal Df\) define a functor \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\). In particular, we must prove that the morphism assignment is well-defined and preserves identity functions and composition.

## Complete Proof

???+ proof "Step 1 — Object mapping"

    Let \(X\) be an arbitrary set. The required object mapping is

    \[
    X\longmapsto\mathcal DX.
    \]

    By the definition quoted above,

    \[
    \mathcal DX=
    \left\{
    \delta:X\to[0,1]\;\middle|\;
    \operatorname{supp}\delta\text{ is finite},
    \sum_{x\in\operatorname{supp}\delta}\delta(x)=1
    \right\}.
    \]

    Therefore every element \(\delta\in\mathcal DX\) is a function with domain \(X\) and codomain \([0,1]\). The notation \(\mathcal DX\) denotes a set of functions, so \(\mathcal DX\) is an object of \(\mathbf{Set}\). The same reasoning applies to every set \(Y\): \(\mathcal DY\) is also a set, and hence an object of \(\mathbf{Set}\).

???+ proof "Step 2 — Morphism mapping"

    Let \(f:X\to Y\) be an arbitrary function. Let \(\delta\in\mathcal DX\). Thus \(\delta:X\to[0,1]\), and its support

    \[
    S=\operatorname{supp}\delta
    \]

    is a finite subset of \(X\).

    We construct a new function \(\gamma:Y\to[0,1]\) by defining, for every \(y\in Y\),

    \[
    \gamma(y)=
    \sum_{\substack{x\in\operatorname{supp}\delta\\f(x)=y}}
    \delta(x).
    \]

    The sum collects the probabilities of all elements \(x\) in the support of \(\delta\) that are sent by \(f\) to the same element \(y\in Y\). This is necessary because different elements of \(X\) can have the same image under \(f\), and their probabilities must then be added together.

    Define the image of \(\delta\) under the proposed morphism mapping by

    \[
    (\mathcal Df)(\delta)=\gamma.
    \]

    Here \(f\) has type \(X\to Y\), \(\delta\) has type \(X\to[0,1]\), \(\gamma\) has type \(Y\to[0,1]\), and the proposed mapping has type

    \[
    \mathcal Df:\mathcal DX\to\mathcal DY.
    \]

    It remains to prove that \(\gamma\) really belongs to \(\mathcal DY\). That is the well-definedness argument in the next step.

???+ proof "Step 3 — Well-definedness"

    We prove that the function \(\gamma:Y\to[0,1]\) constructed above is a finite probability distribution over \(Y\). The proof has three parts: its range is contained in \([0,1]\), its support is finite, and its total probability is \(1\).

    ### Step 3.1 — Range

    Let \(y\in Y\). Define

    \[
    S_y=\{x\in\operatorname{supp}\delta\mid f(x)=y\}.
    \]

    Since \(S_y\subseteq\operatorname{supp}\delta\) and every \(x\in\operatorname{supp}\delta\) satisfies \(\delta(x)\in[0,1]\), every summand \(\delta(x)\) is non-negative. Consequently,

    \[
    0\leq\sum_{x\in S_y}\delta(x).
    \]

    By the definition of \(\gamma\), the sum on the left is \(\gamma(y)\). Thus \(0\leq\gamma(y)\).

    Moreover, \(S_y\) is a subset of the finite support \(\operatorname{supp}\delta\). A sum of non-negative terms over a subset cannot exceed the sum over the whole finite support. Therefore,

    \[
    \gamma(y)=\sum_{x\in S_y}\delta(x)
    \leq\sum_{x\in\operatorname{supp}\delta}\delta(x)=1.
    \]

    Hence \(0\leq\gamma(y)\leq1\) for every \(y\in Y\). Therefore \(\gamma:Y\to[0,1]\).

    If \(S_y\) is empty, the sum is the empty sum \(0\), so the same conclusion holds in that case as well.

    ### Step 3.2 — Finite support

    By definition of support,

    \[
    \operatorname{supp}\gamma
    =\{y\in Y\mid\gamma(y)\neq0\}.
    \]

    Using the definition of \(\gamma\), we have

    \[
    \gamma(y)\neq0
    \iff
    \sum_{\substack{x\in\operatorname{supp}\delta\\f(x)=y}}
    \delta(x)\neq0.
    \]

    Every summand in this sum is non-negative. In addition, for every \(x\in\operatorname{supp}\delta\), the definition of support gives \(\delta(x)\neq0\), and the range condition \(\delta(x)\in[0,1]\) then implies \(\delta(x)>0\). Therefore the sum is nonzero exactly when at least one \(x\in\operatorname{supp}\delta\) satisfies \(f(x)=y\). Thus

    \[
    \begin{aligned}
    \operatorname{supp}\gamma
    &=\{y\in Y\mid\exists x\in\operatorname{supp}\delta\text{ with }f(x)=y\}\\
    &=f[\operatorname{supp}\delta].
    \end{aligned}
    \]

    The set \(\operatorname{supp}\delta\) is finite by assumption. The direct image of a finite set under a function is finite: each element of \(f[\operatorname{supp}\delta]\) is the image of at least one element of a finite set, so there can be only finitely many such image elements. Hence \(\operatorname{supp}\gamma\) is finite.

    ### Step 3.3 — Total probability

    We now compute the total probability of \(\gamma\). First, Step 3.2 gives \(\operatorname{supp}\gamma=f[\operatorname{supp}\delta]\), so the support in the summation index can be replaced:

    \[
    \begin{aligned}
    \sum_{y\in\operatorname{supp}\gamma}\gamma(y)
    &=\sum_{y\in f[\operatorname{supp}\delta]}\gamma(y)\\
    &=\sum_{y\in f[\operatorname{supp}\delta]}
    \sum_{\substack{x\in\operatorname{supp}\delta\\f(x)=y}}
    \delta(x)\\
    &=\sum_{x\in\operatorname{supp}\delta}\delta(x)\\
    &=1.
    \end{aligned}
    \]

    Here are the justifications for the equalities:

    1. The first equality uses the support equality proved in Step 3.2.
    2. The second equality substitutes the definition of \(\gamma(y)\). This introduces an inner sum for each \(y\in f[\operatorname{supp}\delta]\).
    3. For the third equality, the finite support \(\operatorname{supp}\delta\) is partitioned according to the value \(y=f(x)\). Each \(x\in\operatorname{supp}\delta\) belongs to exactly one inner summation, namely the inner sum indexed by \(y=f(x)\). Conversely, every \(x\) appearing in an inner sum belongs to \(\operatorname{supp}\delta\). Since the sums are finite, regrouping them is valid, and every original probability \(\delta(x)\) is counted exactly once.
    4. The last equality is the defining total-probability condition for \(\delta\in\mathcal DX\).

    We have proved that \(\gamma:Y\to[0,1]\), that \(\operatorname{supp}\gamma\) is finite, and that

    \[
    \sum_{y\in\operatorname{supp}\gamma}\gamma(y)=1.
    \]

    Therefore \(\gamma\in\mathcal DY\). Since \(\delta\in\mathcal DX\) was arbitrary, the assignment \((\mathcal Df)(\delta)=\gamma\) is well-defined and gives a function \(\mathcal Df:\mathcal DX\to\mathcal DY\).

???+ proof "Step 4 — Preservation of identities"

    Let \(X\) be a set. We prove

    \[
    \mathcal D(\mathrm{id}_X)=\mathrm{id}_{\mathcal DX}.
    \]

    Let \(\delta\in\mathcal DX\) and \(y\in X\). By the definition of the morphism mapping,

    \[
    \begin{aligned}
    (\mathcal D(\mathrm{id}_X))(\delta)(y)
    &=\sum_{\substack{x\in\operatorname{supp}\delta\\\mathrm{id}_X(x)=y}}\delta(x)\\
    &=\sum_{\substack{x\in\operatorname{supp}\delta\\x=y}}\delta(x)\\
    &=\delta(y)\\
    &=\mathrm{id}_{\mathcal DX}(\delta)(y).
    \end{aligned}
    \]

    The second equality uses \(\mathrm{id}_X(x)=x\). For the third equality, if \(y\in\operatorname{supp}\delta\), the condition \(x=y\) selects the single term \(\delta(y)\). If \(y\notin\operatorname{supp}\delta\), the indexed set is empty and the sum is \(0\); by the definition of support, \(\delta(y)=0\) in that case. Thus the equality holds in both cases. The last equality is the definition of the identity function on the set \(\mathcal DX\): it sends \(\delta\) to \(\delta\), so its value at \(y\) is \(\delta(y)\).

    The two functions \((\mathcal D(\mathrm{id}_X))(\delta)\) and \(\mathrm{id}_{\mathcal DX}(\delta)\) have the same value for every \(y\in X\). They are therefore equal by pointwise equality. Since this holds for every \(\delta\in\mathcal DX\),

    \[
    \mathcal D(\mathrm{id}_X)=\mathrm{id}_{\mathcal DX}.
    \]

???+ proof "Step 5 — Preservation of composition"

    Let

    \[
    f:X\to Y,\qquad g:Y\to Z
    \]

    be arbitrary functions. Let \(\delta\in\mathcal DX\), let \(z\in Z\), and write

    \[
    S=\operatorname{supp}\delta.
    \]

    We compute the value of the two proposed functions at the arbitrary element \(\delta\), and then at the arbitrary element \(z\):

    \[
    \begin{aligned}
    (\mathcal D(g\circ f))(\delta)(z)
    &=\sum_{\substack{x\in S\\(g\circ f)(x)=z}}\delta(x)\\
    &=\sum_{\substack{x\in S\\g(f(x))=z}}\delta(x)\\
    &=\sum_{\substack{y\in f[S]\\g(y)=z}}
    \sum_{\substack{x\in S\\f(x)=y}}\delta(x)\\
    &=\sum_{\substack{y\in f[S]\\g(y)=z}}
    (\mathcal Df)(\delta)(y)\\
    &= (\mathcal Dg)((\mathcal Df)(\delta))(z)\\
    &= (\mathcal Dg\circ\mathcal Df)(\delta)(z).
    \end{aligned}
    \]

    The first equality is the definition of \(\mathcal D(g\circ f)\), with \(S=\operatorname{supp}\delta\). The second equality expands ordinary function composition: \((g\circ f)(x)=g(f(x))\).

    For the third equality, group the finite sum over \(x\in S\) according to the intermediate value \(y=f(x)\). The possible intermediate values are exactly the elements of the direct image \(f[S]\). An element \(x\in S\) satisfies \(g(f(x))=z\) exactly when its group label \(y=f(x)\) satisfies \(g(y)=z\). Each \(x\in S\) has exactly one value \(y=f(x)\), so it occurs in exactly one inner sum. Conversely, every element of an inner sum satisfies \(x\in S\) and \(g(f(x))=g(y)=z\). Because \(S\) is finite, this regrouping of the sum is valid.

    The fourth equality uses the definition of \(\mathcal Df\):

    \[
    (\mathcal Df)(\delta)(y)
    =\sum_{\substack{x\in\operatorname{supp}\delta\\f(x)=y}}\delta(x)
    =\sum_{\substack{x\in S\\f(x)=y}}\delta(x).
    \]

    By Step 3.2, the support of \((\mathcal Df)(\delta)\) is \(f[S]\). Therefore the fifth equality is precisely the definition of \(\mathcal Dg\), applied to the distribution \((\mathcal Df)(\delta)\):

    \[
    (\mathcal Dg)((\mathcal Df)(\delta))(z)
    =\sum_{\substack{y\in\operatorname{supp}((\mathcal Df)(\delta))\\g(y)=z}}
    (\mathcal Df)(\delta)(y)
    =\sum_{\substack{y\in f[S]\\g(y)=z}}
    (\mathcal Df)(\delta)(y).
    \]

    The final equality is the definition of ordinary composition of functions.

    We have shown that the functions \(\mathcal D(g\circ f)\) and \(\mathcal Dg\circ\mathcal Df\) have equal values at every \(\delta\in\mathcal DX\), and the displayed calculation shows equality of their resulting distributions at every \(z\in Z\). Hence, by pointwise equality,

    \[
    \mathcal D(g\circ f)=\mathcal Dg\circ\mathcal Df.
    \]

## Conclusion

The assignment \(X\mapsto\mathcal DX\) sends every set to a set, and the assignment \(f\mapsto\mathcal Df\) sends every function \(f:X\to Y\) to a well-defined function \(\mathcal Df:\mathcal DX\to\mathcal DY\). It preserves identity functions and composition. Therefore \(\mathcal D\) defines a functor

\[
\mathcal D:\mathbf{Set}\to\mathbf{Set}.
\]

The required result has been proved.

## Problem 2.3(c) - Dirac distribution

### Textbook reference

| Item | Verified reference |
| --- | --- |
| Textbook | Henning Basold, *Two-Voice Semantics* |
| Version | v0.13.16 |
| Exercise | Problem 2.3(c) |
| Printed page | 22 |
| PDF viewer page inspected | 32 |

The printed page number is the number printed in the textbook. The PDF viewer page is listed separately because the PDF contains ten pages before printed page 1.

### Original Question

!!! note "Original textbook question"

    **c)** Show that for every set \(X\) there is a map \(\eta_X:X\to\mathcal DX\).

### Proof goal

For each set \(X\), construct a function

\[
\eta_X:X\to\mathcal DX.
\]

The value \(\eta_X(x)\) should be the distribution concentrated at \(x\), with probability \(1\) at \(x\) and probability \(0\) everywhere else.

### Complete proof

???+ proof "Dirac distribution at a point"

    Let \(X\) be a set. For every \(x\in X\), define a function

    \[
    \delta_x:X\to[0,1]
    \]

    by

    \[
    \delta_x(z)=
    \begin{cases}
    1,&z=x,\\
    0,&z\neq x.
    \end{cases}
    \]

    This is a function with domain \(X\) and codomain \([0,1]\). Its support is exactly

    \[
    \operatorname{supp}\delta_x=\{x\}.
    \]

    The support is finite, and the total probability is

    \[
    \sum_{z\in\operatorname{supp}\delta_x}\delta_x(z)
    =\sum_{z\in\{x\}}\delta_x(z)
    =\delta_x(x)=1.
    \]

    Therefore \(\delta_x\in\mathcal DX\) for every \(x\in X\). Define

    \[
    \eta_X:X\to\mathcal DX,\qquad \eta_X(x)=\delta_x.
    \]

    Thus \(\eta_X\) is a well-defined map with the required domain and codomain. If \(X=\varnothing\), this is the unique function \(\varnothing\to\mathcal D\varnothing\), so the construction also covers the empty set.

### Key difficulty

The important point is to prove membership in \(\mathcal DX\), not merely to write down a point mass. The support must be finite and its probability sum must be \(1\); for the Dirac distribution these facts follow from \(\operatorname{supp}\delta_x=\{x\}\) and \(\delta_x(x)=1\).
