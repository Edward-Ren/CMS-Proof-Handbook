# Essential Exercises: Problem 3.4(a–c)

*Must Know; Two-Voice Semantics v0.13.16, printed p. 31.*

Let \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) be the finite distribution
functor from Problem 2.3. For a finite distribution \(p\in\mathcal DX\),

\[
\operatorname{supp}(p)=\{x\in X\mid p(x)\neq0\},
\qquad
\sum_{x\in\operatorname{supp}(p)}p(x)=1.
\]

The notation distinguishes \(x\in X\), \(p\in\mathcal DX\), and
\(P\in\mathcal D(\mathcal DX)\), which is a distribution over distributions.

## Problem 3.4(a): Dirac Natural Transformation

!!! important "Must Know"

    **Original Question.** In problem 2.3, we introduced the functor
    \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) that provides finite
    probability distributions over set. Show that the maps \(\eta_X\) from
    problem 2.3 form a natural transformation
    \(\operatorname{Id}_{\mathbf{Set}}\Rightarrow\mathcal D\).

### Type and construction

For every set \(X\), define the Dirac map

\[
\eta_X:X\to\mathcal DX,
\qquad
\eta_X(x)=\delta_x,
\]

where

\[
\delta_x(u)=
\begin{cases}
1,&u=x,\\
0,&u\neq x.
\end{cases}
\]

The naturality equation for every function \(f:X\to Y\) is

\[
\boxed{\mathcal Df\circ\eta_X=\eta_Y\circ f}.
\]

The corresponding square is

\[
\begin{array}{ccc}
X & \xrightarrow{\eta_X} & \mathcal DX\\
\downarrow f & & \downarrow\mathcal Df\\
Y & \xrightarrow{\eta_Y} & \mathcal DY.
\end{array}
\]

### Complete proof

Fix \(f:X\to Y\) and \(x\in X\). Both sides of the naturality equation
are distributions in \(\mathcal DY\). We prove equality pointwise by fixing
\(y\in Y\). Using the pushforward formula,

\[
(\mathcal Df)(\eta_X(x))(y)
=\sum_{u\in f^{-1}(\{y\})}\delta_x(u).
\]

If \(f(x)=y\), then \(x\in f^{-1}(\{y\})\), and the only non-zero
summand is \(\delta_x(x)=1\). Hence

\[
(\mathcal Df)(\eta_X(x))(y)=1=\delta_{f(x)}(y).
\]

If \(f(x)\neq y\), then \(x\notin f^{-1}(\{y\})\), so every summand is
zero. Hence

\[
(\mathcal Df)(\eta_X(x))(y)=0=\delta_{f(x)}(y).
\]

In both cases,

\[
(\mathcal Df)(\eta_X(x))(y)
=\delta_{f(x)}(y)
=(\eta_Y\circ f)(x)(y).
\]

Since this holds for every \(x\in X\) and \(y\in Y\), pointwise equality
gives \(\mathcal Df\circ\eta_X=\eta_Y\circ f\). Therefore the family
\((\eta_X)_X\) is a natural transformation
\(\operatorname{Id}_{\mathbf{Set}}\Rightarrow\mathcal D\).

**Core proof idea.** Pushing a Dirac mass at \(x\) through \(f\) gives a
Dirac mass at \(f(x)\), verified by the two fibre cases.

## Problem 3.4(b): Distribution Multiplication

!!! important "Must Know"

    **Original Question.** In problem 2.3, we introduced the functor
    \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) that provides finite
    probability distributions over set. Show that there is a natural transformation
    \(\mu:\mathcal D\mathcal D\Rightarrow\mathcal D\) that flattens nested
    probabilistic choices into one choice by multiplying probabilities.

### Type and construction

For every set \(X\), an element \(P\in\mathcal D(\mathcal DX)\) is a finite
distribution whose points are themselves distributions \(p\in\mathcal DX\).
Define

\[
\mu_X:\mathcal D(\mathcal DX)\to\mathcal DX,
\qquad
\mu_X(P)(x)=
\sum_{p\in\operatorname{supp}(P)}P(p)p(x).
\]

Because \(P(p)=0\) outside its finite support, this is equivalently

\[
\mu_X(P)(x)=\sum_{p\in\mathcal DX}P(p)p(x).
\]

For \(f:X\to Y\), the naturality square is

\[
\begin{array}{ccc}
\mathcal D(\mathcal DX) & \xrightarrow{\mu_X} & \mathcal DX\\
\downarrow\mathcal D(\mathcal Df) & & \downarrow\mathcal Df\\
\mathcal D(\mathcal DY) & \xrightarrow{\mu_Y} & \mathcal DY.
\end{array}
\]

Thus the naturality equation is

\[
\boxed{\mathcal Df\circ\mu_X
=\mu_Y\circ\mathcal D(\mathcal Df)}.
\]

### Complete proof: well-definedness

Fix \(P\in\mathcal D(\mathcal DX)\). For every \(x\in X\),
\(P(p)\geq0\) and \(p(x)\geq0\), so each product \(P(p)p(x)\) is
non-negative. Hence \(\mu_X(P)(x)\geq0\).

Let

\[
U=\bigcup_{p\in\operatorname{supp}(P)}\operatorname{supp}(p).
\]

This is a finite union of finite sets. If \(x\notin U\), then \(p(x)=0\)
for every \(p\in\operatorname{supp}(P)\), so \(\mu_X(P)(x)=0\). Therefore

\[
\operatorname{supp}(\mu_X(P))\subseteq U,
\]

and the support of \(\mu_X(P)\) is finite. Finally, all sums are finite, so
we may rearrange them:

\[
\begin{aligned}
\sum_{x\in U}\mu_X(P)(x)
&=\sum_{x\in U}\sum_{p\in\operatorname{supp}(P)}P(p)p(x)\\
&=\sum_{p\in\operatorname{supp}(P)}P(p)
  \sum_{x\in\operatorname{supp}(p)}p(x)\\
&=\sum_{p\in\operatorname{supp}(P)}P(p)=1.
\end{aligned}
\]

Thus \(\mu_X(P)\in\mathcal DX\), so \(\mu_X\) is well defined.

### Complete proof: naturality

Fix \(P\in\mathcal D(\mathcal DX)\) and \(y\in Y\). The upper path in the
square gives

\[
\begin{aligned}
(\mathcal Df)(\mu_X(P))(y)
&=\sum_{x\in f^{-1}(\{y\})}\mu_X(P)(x)\\
&=\sum_{x\in f^{-1}(\{y\})}
  \sum_{p\in\operatorname{supp}(P)}P(p)p(x)\\
&=\sum_{p\in\operatorname{supp}(P)}P(p)
  \sum_{x\in f^{-1}(\{y\})}p(x)\\
&=\sum_{p\in\operatorname{supp}(P)}P(p)(\mathcal Df)(p)(y).
\end{aligned}
\]

For the lower path, \(\mathcal Df:\mathcal DX\to\mathcal DY\) is itself a
function. Therefore its pushforward satisfies

\[
(\mathcal D(\mathcal Df))(P)(q)
=\sum_{p\in(\mathcal Df)^{-1}(\{q\})}P(p),
\qquad q\in\mathcal DY.
\]

The fibre \((\mathcal Df)^{-1}(\{q\})\) consists of all distributions
\(p\in\mathcal DX\) whose pushforward is the particular distribution
\(q\in\mathcal DY\). These fibres partition \(\mathcal DX\). Hence

\[
\begin{aligned}
(\mu_Y\circ\mathcal D(\mathcal Df))(P)(y)
&=\sum_{q\in\operatorname{supp}(\mathcal D(\mathcal Df)(P))}
  (\mathcal D(\mathcal Df))(P)(q)q(y)\\
&=\sum_{q\in\mathcal DY}
  \sum_{p\in(\mathcal Df)^{-1}(\{q\})}P(p)q(y)\\
&=\sum_{p\in\operatorname{supp}(P)}P(p)(\mathcal Df)(p)(y).
\end{aligned}
\]

The last rearrangement is valid because only the finite set
\(\operatorname{supp}(P)\) contributes. In the fibre containing \(p\), the
value of \(q\) is \(q=(\mathcal Df)(p)\). The two paths therefore have the
same value at every \(y\in Y\). Pointwise equality gives

\[
\mathcal Df\circ\mu_X=\mu_Y\circ\mathcal D(\mathcal Df),
\]

so \((\mu_X)_X\) is a natural transformation
\(\mathcal D\mathcal D\Rightarrow\mathcal D\).

**Core proof idea.** Multiply the outer and inner probabilities, then use
finite-sum rearrangement and the fibres of \(\mathcal Df\) to show that
flattening commutes with pushforward.

## Problem 3.4(c): Product Distribution

!!! important "Must Know"

    **Original Question.** In problem 2.3, we introduced the functor
    \(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) that provides finite
    probability distributions over set. For maps \(f:A\to C\) and
    \(g:B\to D\), let us
    write \(f\times g:A\times B\to C\times D\) for the map given by
    \((f\times g)(x,y)=(f(x),g(y))\). Show that there are maps
    \(m_{A,B}:\mathcal DA\times\mathcal DB\to\mathcal D(A\times B)\) for
    all sets \(A\) and \(B\) such that the following diagram commutes for all
    \(f\) and \(g\).

### Type and construction

For \(p\in\mathcal DA\) and \(q\in\mathcal DB\), define

\[
m_{A,B}:\mathcal DA\times\mathcal DB\to\mathcal D(A\times B),
\qquad
m_{A,B}(p,q)(x,y)=p(x)q(y).
\]

The required diagram is

\[
\begin{array}{ccc}
\mathcal DA\times\mathcal DB
&\xrightarrow{m_{A,B}}&\mathcal D(A\times B)\\
\downarrow\mathcal Df\times\mathcal Dg&&\downarrow\mathcal D(f\times g)\\
\mathcal DC\times\mathcal DD
&\xrightarrow{m_{C,D}}&\mathcal D(C\times D).
\end{array}
\]

Equivalently,

\[
\boxed{\mathcal D(f\times g)\circ m_{A,B}
=m_{C,D}\circ(\mathcal Df\times\mathcal Dg)}.
\]

### Complete proof: well-definedness

Fix \(p\in\mathcal DA\) and \(q\in\mathcal DB\). Since \(p(x),q(y)\geq0\),

\[
m_{A,B}(p,q)(x,y)=p(x)q(y)\geq0.
\]

Also,

\[
\operatorname{supp}(m_{A,B}(p,q))
=\operatorname{supp}(p)\times\operatorname{supp}(q),
\]

which is finite. The total probability is

\[
\begin{aligned}
\sum_{(x,y)\in\operatorname{supp}(p)\times\operatorname{supp}(q)}
  m_{A,B}(p,q)(x,y)
&=\sum_{x\in\operatorname{supp}(p)}
  \sum_{y\in\operatorname{supp}(q)}p(x)q(y)\\
&=\left(\sum_{x\in\operatorname{supp}(p)}p(x)\right)
  \left(\sum_{y\in\operatorname{supp}(q)}q(y)\right)\\
&=1\cdot1=1.
\end{aligned}
\]

Thus \(m_{A,B}(p,q)\in\mathcal D(A\times B)\), so the map is well defined.

### Complete proof: commutativity

For \(c\in C\) and \(d\in D\), the product map has the fibre identity

\[
\boxed{(f\times g)^{-1}(\{(c,d)\})
=f^{-1}(\{c\})\times g^{-1}(\{d\})}.
\]

An element \((x,y)\) belongs to the left-hand side exactly when
\(f(x)=c\) and \(g(y)=d\), which is exactly the condition for
\(x\in f^{-1}(\{c\})\) and \(y\in g^{-1}(\{d\})\).

Take \(p\in\mathcal DA\) and \(q\in\mathcal DB\). Following the upper
and right-hand sides of the diagram gives

\[
\begin{aligned}
(\mathcal D(f\times g))(m_{A,B}(p,q))(c,d)
&=\sum_{(x,y)\in(f\times g)^{-1}(\{(c,d)\})}p(x)q(y)\\
&=\sum_{x\in f^{-1}(\{c\})}
  \sum_{y\in g^{-1}(\{d\})}p(x)q(y)\\
&=\left(\sum_{x\in f^{-1}(\{c\})}p(x)\right)
  \left(\sum_{y\in g^{-1}(\{d\})}q(y)\right)\\
&=(\mathcal Df)(p)(c)(\mathcal Dg)(q)(d)\\
&=m_{C,D}((\mathcal Df)(p),(\mathcal Dg)(q))(c,d).
\end{aligned}
\]

The two distributions have equal values at every \((c,d)\in C\times D\).
Pointwise equality proves that the diagram commutes for all \(f\) and \(g\).

**Core proof idea.** Independent product probabilities factor, and the fibre
of \(f\times g\) factors into the product of the two fibres, so the two paths
give the same double sum.
