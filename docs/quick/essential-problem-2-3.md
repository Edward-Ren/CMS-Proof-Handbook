# Essential Exercises: Problem 2.3(b–e)

*Must Know; Two-Voice Semantics v0.13.16, printed pp. 21–22.*

These four parts use the finite distribution functor and its expected-value
maps. The original questions are reproduced before each answer.

## Problem 2.3(b): Distribution Functor

!!! important "Must Know"

    **Original Question.** Show that \(\mathcal D\) extends to a functor
    \(\mathbf{Set}\to\mathbf{Set}\).

### Type and definitions

For a set \(X\), a finite probability distribution is a function

\[
\delta:X\to[0,1]
\]

whose support

\[
\operatorname{supp}(\delta)=\{x\in X\mid \delta(x)\neq0\}
\]

is finite and whose total mass is one:

\[
\sum_{x\in\operatorname{supp}(\delta)}\delta(x)=1.
\]

The set of finite distributions over \(X\) is \(\mathcal DX\). Thus
\(\delta\in\mathcal DX\), while \(\delta(x)\in[0,1]\).

For a function \(f:X\to Y\), define

\[
\mathcal Df:\mathcal DX\to\mathcal DY,
\qquad
(\mathcal Df)(\delta)(y)
=
\sum_{x\in f^{-1}(\{y\})}\delta(x),
\quad y\in Y.
\]

Here \(f^{-1}(\{y\})=\{x\in X\mid f(x)=y\}\) is the fibre over \(y\).

### Complete proof

Let \(f:X\to Y\) and \(\delta\in\mathcal DX\). We first prove that
\((\mathcal Df)(\delta)\in\mathcal DY\).

For every \(y\in Y\), the summands are non-negative. Since only points in
\(\operatorname{supp}(\delta)\) contribute,

\[
0\leq(\mathcal Df)(\delta)(y)
\leq\sum_{x\in\operatorname{supp}(\delta)}\delta(x)=1.
\]

The support is finite because

\[
\operatorname{supp}((\mathcal Df)(\delta))
\subseteq f(\operatorname{supp}(\delta)),
\]

and the image of a finite set is finite. Finally, the fibres
\(f^{-1}(\{y\})\) partition \(X\), so the finite sum can be regrouped by
fibres:

\[
\begin{aligned}
\sum_{y\in\operatorname{supp}((\mathcal Df)(\delta))}(\mathcal Df)(\delta)(y)
&=\sum_{y\in f(\operatorname{supp}(\delta))}
  \sum_{x\in f^{-1}(\{y\})}\delta(x)\\
&=\sum_{x\in\operatorname{supp}(\delta)}\delta(x)=1.
\end{aligned}
\]

Therefore \(\mathcal Df\) is well defined.

For the identity function, pointwise equality gives, for every
\(\delta\in\mathcal DX\) and \(x\in X\),

\[
(\mathcal D\operatorname{id}_X)(\delta)(x)
=\sum_{u\in\operatorname{id}_X^{-1}(\{x\})}\delta(u)
=\delta(x).
\]

Hence \(\mathcal D\operatorname{id}_X=\operatorname{id}_{\mathcal DX}\).

Let \(f:X\to Y\), \(g:Y\to Z\), \(\delta\in\mathcal DX\), and \(z\in Z\).
Using the definition twice,

\[
\begin{aligned}
(\mathcal Dg)((\mathcal Df)(\delta))(z)
&=\sum_{y\in g^{-1}(\{z\})}(\mathcal Df)(\delta)(y)\\
&=\sum_{y\in g^{-1}(\{z\})}
  \sum_{x\in f^{-1}(\{y\})}\delta(x)\\
&=\sum_{x\in f^{-1}(g^{-1}(\{z\}))}\delta(x)\\
&=\sum_{x\in(g\circ f)^{-1}(\{z\})}\delta(x)\\
&=(\mathcal D(g\circ f))(\delta)(z).
\end{aligned}
\]

The double sum is finite because only \(x\in\operatorname{supp}(\delta)\)
contribute. Thus regrouping its non-negative, finitely many summands is
valid. Since the two functions have equal values at every \(z\in Z\),
pointwise equality yields

\[
\mathcal Dg\circ\mathcal Df=\mathcal D(g\circ f).
\]

The object and morphism mappings preserve identities and composition, so
\(\mathcal D:\mathbf{Set}\to\mathbf{Set}\) is a functor.

**Core proof idea.** Push all mass along the fibres of a function; the fibres
partition the finite support, so regrouping preserves total mass and the two
functor laws follow pointwise.

## Problem 2.3(c): Dirac Distribution

!!! important "Must Know"

    **Original Question.** Show that for every set \(X\) there is a map
    \(\eta_X:X\to\mathcal DX\).

### Type and definition

For \(x\in X\), define the Dirac distribution

\[
\delta_x:X\to[0,1],
\qquad
\delta_x(u)=
\begin{cases}
1,&u=x,\\
0,&u\neq x.
\end{cases}
\]

Set

\[
\eta_X:X\to\mathcal DX,
\qquad
\eta_X(x)=\delta_x.
\]

### Complete proof

Fix \(x\in X\). The values of \(\delta_x\) are either \(0\) or \(1\), so
\(\delta_x(u)\in[0,1]\) for every \(u\in X\). Its support is

\[
\operatorname{supp}(\delta_x)=\{x\},
\]

which is finite. The total probability is

\[
\sum_{u\in\operatorname{supp}(\delta_x)}\delta_x(u)
=\delta_x(x)=1.
\]

Thus \(\delta_x\in\mathcal DX\) for every \(x\in X\), and therefore
\(\eta_X:X\to\mathcal DX\) is well defined.

**Core proof idea.** Put all probability mass at one point: the support is
the singleton \(\{x\}\), and its only summand is \(1\).

## Problem 2.3(d): Expected Value

!!! important "Must Know"

    **Original Question.** Give maps \(e_K:\mathcal DK\to K\) that calculate
    the expected value of probability distributions for \(K\) being real
    numbers \(\mathbb R\), non-negative real numbers \(\mathbb R_{\geq0}\),
    positive real numbers \(\mathbb R_{>0}\) and real numbers with a new
    base point \(\mathbb E\mathbb R\) (see lemma 2.9).

### Type and scope

For the two value sets required in this ProofBook, define

\[
e_K:\mathcal DK\to K,
\qquad
e_K(\delta)=\sum_{k\in\operatorname{supp}(\delta)}k\,\delta(k).
\]

The proof below covers \(K=\mathbb R_{\geq0}\) and
\(K=\mathbb R_{>0}\), as required for this revision. It does not claim the
two cases omitted from the requested scope.

### Complete proof for \(K=\mathbb R_{\geq0}\)

Let \(\delta\in\mathcal D\mathbb R_{\geq0}\). Its support is finite, and
for every \(k\in\operatorname{supp}(\delta)\),

\[
k\,\delta(k)\geq0
\]

because both factors are non-negative. A finite sum of non-negative real
numbers is a non-negative real number. Hence

\[
e_{\mathbb R_{\geq0}}(\delta)
=\sum_{k\in\operatorname{supp}(\delta)}k\,\delta(k)
\in\mathbb R_{\geq0},
\]

so \(e_{\mathbb R_{\geq0}}:\mathcal D\mathbb R_{\geq0}\to\mathbb R_{\geq0}\)
is well defined.

### Complete proof for \(K=\mathbb R_{>0}\)

Let \(\delta\in\mathcal D\mathbb R_{>0}\). Because

\[
\sum_{k\in\operatorname{supp}(\delta)}\delta(k)=1,
\]

the support cannot be empty. Choose any
\(k_0\in\operatorname{supp}(\delta)\). Then
\(k_0>0\) and \(\delta(k_0)>0\), so

\[
k_0\,\delta(k_0)>0.
\]

Every other summand is non-negative, and the support is finite. Therefore

\[
e_{\mathbb R_{>0}}(\delta)
=\sum_{k\in\operatorname{supp}(\delta)}k\,\delta(k)>0.
\]

Thus \(e_{\mathbb R_{>0}}:\mathcal D\mathbb R_{>0}\to\mathbb R_{>0}\) is
well defined.

**Core proof idea.** A finite weighted sum stays in the target set; for
positive reals, the non-empty support supplies at least one strictly positive
term.

## Problem 2.3(e): Expected Value of Random Variables

!!! important "Must Know"

    **Original Question.** Use \(e_K\) and functoriality of \(\mathcal D\)
    to calculate expected values of arbitrary random variables
    \(V:S\to K\) on a sample space \(S\) valued in \(K\) by giving a map
    \(\overline V:\mathcal DS\to K\), where \(K\) ranges over the same sets
    as in the previous item.

### Type and construction

Let \(S\) be a sample space, let \(K\) be either
\(\mathbb R_{\geq0}\) or \(\mathbb R_{>0}\), and let

\[
V:S\to K
\]

be a random variable. Functoriality gives

\[
\mathcal DV:\mathcal DS\to\mathcal DK,
\]

and part (d) gives

\[
e_K:\mathcal DK\to K.
\]

Define the expected-value map by composition:

\[
\mathcal DS\xrightarrow{\ \mathcal DV\ }\mathcal DK
\xrightarrow{\ e_K\ }K,
\qquad
\overline V=e_K\circ\mathcal DV:\mathcal DS\to K.
\]

### Complete proof

Take \(\delta\in\mathcal DS\). By the definition of composition and of
\(e_K\),

\[
\begin{aligned}
\overline V(\delta)
&=e_K((\mathcal DV)(\delta))\\
&=\sum_{k\in\operatorname{supp}((\mathcal DV)(\delta))}
  k\,(\mathcal DV)(\delta)(k).
\end{aligned}
\]

By the distribution-functor formula,

\[
(\mathcal DV)(\delta)(k)
=\sum_{s\in V^{-1}(\{k\})}\delta(s).
\]

Also,
\(\operatorname{supp}((\mathcal DV)(\delta))=V(\operatorname{supp}(\delta))\),
because a point \(k\) has positive pushed-forward mass exactly when some
point in \(\operatorname{supp}(\delta)\) is mapped to \(k\). Therefore

\[
\begin{aligned}
\overline V(\delta)
&=\sum_{k\in V(\operatorname{supp}(\delta))}
  k\sum_{s\in V^{-1}(\{k\})}\delta(s)\\
&=\sum_{k\in V(\operatorname{supp}(\delta))}
  \sum_{s\in V^{-1}(\{k\})}k\,\delta(s)\\
&=\sum_{k\in V(\operatorname{supp}(\delta))}
  \sum_{s\in V^{-1}(\{k\})}V(s)\,\delta(s)\\
&=\sum_{s\in\operatorname{supp}(\delta)}V(s)\,\delta(s).
\end{aligned}
\]

The last equality holds because the finite fibres
\(V^{-1}(\{k\})\) partition \(\operatorname{supp}(\delta)\). The two layers
of summation therefore contain each \(s\in\operatorname{supp}(\delta)\)
exactly once. The result is in \(K\) by the well-definedness proof in part
(d), so \(\overline V:\mathcal DS\to K\) is well defined.

Thus, for \(K=\mathbb R_{\geq0}\) and \(K=\mathbb R_{>0}\),

\[
\boxed{\overline V(\delta)=sum_{s\in\operatorname{supp}(\delta)}V(s)\,\delta(s)}.
\]

**Core proof idea.** Push the distribution through \(V\), take its expected
value, and regroup the finite fibre sums to recover the weighted sum over the
sample space.
