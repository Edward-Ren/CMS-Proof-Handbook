# Problem 6.1: Subdistributions as an \(\omega\)CPO

<small>Printed p. 65 · PDF viewer p. 75 · Textbook v0.13.16</small>

## Original Question

!!! note "Problem 6.1"

    In problem 5.2, you showed that subdistributions form a functor and a based
    poset. You will need another ingredient from analysis to construct suprema
    in \(\mathcal SX\): If \(x:\mathbb N\to\mathbb R\) is a sequence of real
    numbers, not necessarily a chain, such that for some \(a,b\in\mathbb R\) we
    have for all \(n\in\mathbb N\) that \(a\leq x_n\leq b\), then
    \(a\leq\lim_{n\to\infty}x_n\leq b\) if the limit exists.

    Using this, show that for an arbitrary set \(X\), the set of
    subdistributions \(\mathcal SX\) on \(X\) is an \(\omega\)CPO for the
    order defined in problem 5.2.

## Given / Assumptions

Let \(X\) be an arbitrary set. From Problem 5.2, the set of subdistributions
is

\[
\mathcal SX=\left\{\rho:X\to[0,1]\middle|
\begin{array}{l}
\operatorname{supp}\rho\text{ is countable and }\\[2pt]
\displaystyle\sum_{x\in X}\rho(x)\leq1
\end{array}
\right\},
\]

where

\[
\operatorname{supp}\rho=\{x\in X\mid\rho(x)\neq0\}.
\]

The order from Problem 5.2 is

\[
\rho\leq\gamma
\quad\Longleftrightarrow\quad
\operatorname{supp}\rho\subseteq\operatorname{supp}\gamma
\ \text{and}\quad
\forall x\in\operatorname{supp}\rho,\ \rho(x)=\gamma(x).
\]

An \(\omega\)-chain in a poset is a monotone map
\(c:(\mathbb N,\leq)\to(\mathcal SX,\leq)\). Write

\[
c_n=c(n)=\rho_n.
\]

Thus \(\rho_n\leq\rho_{n+1}\) for every \(n\). An \(\omega\)CPO is a
poset in which every \(\omega\)-chain has a supremum. Problem 5.2(e) gives the
least element \(\bot_X\), the zero subdistribution, so it remains to show that
every \(\omega\)-chain in \(\mathcal SX\) has a least upper bound.

## Proof Sketch

Given an arbitrary chain \((\rho_n)_{n\in\mathbb N}\), define its candidate
supremum pointwise by

\[
\rho(x)=\lim_{n\to\infty}\rho_n(x).
\]

The order makes each pointwise sequence nondecreasing, and all its values lie
in \([0,1]\), so the limit exists. The support of \(\rho\) is the countable
union of the supports of the \(\rho_n\). To prove that \(\rho\) is a
subdistribution, bound every finite partial sum by \(1\), then pass to the
limit. Finally, show that every \(\rho_n\) lies below \(\rho\), and that any
other upper bound also lies above \(\rho\).

## Complete Proof

???+ proof "Every chain has a supremum"

    Let \(c:\mathbb N\to\mathcal SX\) be an arbitrary \(\omega\)-chain, and
    write \(\rho_n=c_n=c(n)\). Thus
    \(\rho_n\leq\rho_{n+1}\) for every \(n\in\mathbb N\).

    Define a function \(\rho:X\to[0,1]\) pointwise by

    \[
    \rho(x)=\lim_{n\to\infty}\rho_n(x).
    \]

    We first justify that this limit exists and that \(\rho\) is a
    subdistribution.

    **Pointwise monotonicity and existence of the limit.** Fix \(x\in X\).
    If \(\rho_n(x)>0\), then \(x\in\operatorname{supp}\rho_n\), so the order
    relation \(\rho_n\leq\rho_{n+1}\) gives
    \(\rho_n(x)=\rho_{n+1}(x)\). If \(\rho_n(x)=0\), then
    \(\rho_{n+1}(x)\geq0\) because \(\rho_{n+1}(x)\in[0,1]\). Hence

    \[
    0\leq\rho_n(x)\leq\rho_{n+1}(x)\leq1
    \qquad(n\in\mathbb N).
    \]

    Thus \((\rho_n(x))_{n\in\mathbb N}\) is a bounded, nondecreasing real
    sequence. By the monotone convergence theorem for real sequences, its
    limit exists. The analysis fact stated in the problem, applied with
    \(a=0\) and \(b=1\), gives

    \[
    0\leq\rho(x)=\lim_{n\to\infty}\rho_n(x)\leq1.
    \]

    Since \(x\) was arbitrary, \(\rho:X\to[0,1]\) is well-defined.

    **Support.** Let

    \[
    T=\bigcup_{n\in\mathbb N}\operatorname{supp}\rho_n.
    \]

    Each \(\operatorname{supp}\rho_n\) is countable because
    \(\rho_n\in\mathcal SX\), so \(T\) is countable as a countable union of
    countable sets. We claim that

    \[
    \operatorname{supp}\rho=T.
    \]

    If \(x\in T\), then \(x\in\operatorname{supp}\rho_k\) for some \(k\).
    Since \(\rho_k\leq\rho_n\) for every \(n\geq k\), the definition of the
    order gives

    \[
    \rho_n(x)=\rho_k(x)>0
    \qquad(n\geq k).
    \]

    Therefore \(\rho(x)=\rho_k(x)>0\), so
    \(x\in\operatorname{supp}\rho\). Conversely, if \(x\notin T\), then
    \(\rho_n(x)=0\) for every \(n\), and hence \(\rho(x)=0\). This proves the
    claim. In particular, \(\operatorname{supp}\rho\) is countable.

    **Total probability.** Choose an injection
    \(i:\operatorname{supp}\rho\to\mathbb N\), as in the definition of the
    sum over a countable support, and let
    \(j:\operatorname{im}i\to\operatorname{supp}\rho\) be its inverse on the
    image. Define

    \[
    \widetilde\rho_k=
    \begin{cases}
    \rho(j(k)),&k\in\operatorname{im}i,\\
    0,&\text{otherwise}.
    \end{cases}
    \]

    For \(N\in\mathbb N\), let

    \[
    F_N=\{j(k)\mid k\in\operatorname{im}i,\ 0\leq k\leq N\}.
    \]

    This is a finite subset of \(\operatorname{supp}\rho\). Because the sum
    over \(F_N\) is finite and \(\rho_n(x)\to\rho(x)\) for every \(x\),

    \[
    \sum_{k=0}^{N}\widetilde\rho_k
    =\sum_{x\in F_N}\rho(x)
    =\lim_{n\to\infty}\sum_{x\in F_N}\rho_n(x).
    \]

    For every \(n\), non-negativity and the subdistribution property of
    \(\rho_n\) give

    \[
    0\leq\sum_{x\in F_N}\rho_n(x)
    \leq\sum_{x\in X}\rho_n(x)\leq1.
    \]

    Applying the analysis fact stated in the problem to this convergent
    sequence gives

    \[
    0\leq\sum_{k=0}^{N}\widetilde\rho_k\leq1.
    \]

    The partial sums \(s_N=\sum_{k=0}^{N}\widetilde\rho_k\) are nondecreasing
    because every \(\widetilde\rho_k\geq0\), and they are bounded above by
    \(1\). Hence \((s_N)_{N\in\mathbb N}\) converges. Applying the same
    analysis fact once more yields

    \[
    \sum_{x\in X}\rho(x)
    =\sum_{k=0}^{\infty}\widetilde\rho_k
    =\lim_{N\to\infty}s_N\leq1.
    \]

    Therefore \(\rho\in\mathcal SX\).

    **Upper-bound property.** Fix \(n\in\mathbb N\). Since \(\rho_n\leq\rho_m\)
    whenever \(m\geq n\), we have

    \[
    \operatorname{supp}\rho_n\subseteq\operatorname{supp}\rho
    \]

    by the support calculation above. If
    \(x\in\operatorname{supp}\rho_n\), then
    \(\rho_m(x)=\rho_n(x)\) for every \(m\geq n\). Thus

    \[
    \rho(x)=\lim_{m\to\infty}\rho_m(x)=\rho_n(x).
    \]

    Hence \(\rho_n\leq\rho\) for every \(n\), so \(\rho\) is an upper bound
    of the chain.

    **Leastness.** Let \(\gamma\in\mathcal SX\) be any upper bound of the
    chain. Thus \(\rho_n\leq\gamma\) for every \(n\). If
    \(x\in\operatorname{supp}\rho\), then \(x\in\operatorname{supp}\rho_k\)
    for some \(k\), by \(\operatorname{supp}\rho=\bigcup_n
    \operatorname{supp}\rho_n\). Since \(\rho_k\leq\gamma\),

    \[
    x\in\operatorname{supp}\gamma
    \quad\text{and}\quad
    \gamma(x)=\rho_k(x).
    \]

    The support calculation also gives
    \(\rho(x)=\rho_k(x)\). Therefore

    \[
    \operatorname{supp}\rho\subseteq\operatorname{supp}\gamma
    \quad\text{and}\quad
    \forall x\in\operatorname{supp}\rho,\ \rho(x)=\gamma(x).
    \]

    By the order definition from Problem 5.2, \(\rho\leq\gamma\). Thus \(\rho\)
    is below every upper bound of the chain, so it is the least upper bound:

    \[
    \rho=\sup_{n\in\mathbb N}\rho_n.
    \]

    The chain was arbitrary. Therefore every \(\omega\)-chain in \(\mathcal SX\)
    has a supremum. By Problem 5.2(d), \(\mathcal SX\) is a poset, and by
    Problem 5.2(e) it has the least element \(\bot_X\). Consequently,
    \(\mathcal SX\) is a based \(\omega\)CPO, and in particular an \(\omega\)CPO.

## Key Difficulties

- The order fixes a value once a point enters the support; this gives pointwise
  monotonicity and eventual constancy at each supported point.
- The support of the supremum is a countable union, not an arbitrary union.
- The total-mass bound is proved first for finite partial sums and then for the
  convergent series.
- Leastness requires the support inclusion and value equality in the specific
  order from Problem 5.2, not ordinary pointwise comparison.
