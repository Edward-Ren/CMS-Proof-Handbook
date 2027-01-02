# Essential Exam Questions

*Must Know; first two questions from the official Adjunctions, Fixed Points and Extension Systems groups, plus the first question from Operational Semantics. Exam wording was checked against the teacher's local question file. Mathematical notation was checked against Two-Voice Semantics v0.13.16 and Lecture 12, whose scan has independent page numbering.*

## 1. Adjunctions

!!! important "Must Know"

    **Original Question.** Give one of the equivalent definitions of an adjunction.

### Natural Hom-set bijection

Let \(\mathcal C\) and \(\mathcal D\) be locally small categories, and let

\[
F:\mathcal C\to\mathcal D,
\qquad
G:\mathcal D\to\mathcal C.
\]

The functor \(F\) is left adjoint to \(G\), written \(F\dashv G\), when there
is a family of bijections

\[
\rho_{A,B}:\mathcal D(FA,B)\cong\mathcal C(A,GB),
\]

natural in \(A\in\lvert\mathcal C\rvert\) and \(B\in\lvert\mathcal D\rvert\).
Here \(\mathcal D(FA,B)\) is the set of morphisms \(FA\to B\) in
\(\mathcal D\), while \(\mathcal C(A,GB)\) is the set of morphisms
\(A\to GB\) in \(\mathcal C\). The isomorphism is an isomorphism in
\(\mathbf{Set}\), hence a bijection.

For \(a:A'\to A\), \(b:B\to B'\), and \(h:FA\to B\), naturality in both
arguments is the equation

\[
\boxed{
\rho_{A',B'}(b\circ h\circ Fa)
=Gb\circ\rho_{A,B}(h)\circ a.
}
\]

Both sides have type \(A'\to GB'\). Thus the correspondence respects
composition in the source and target variables.

**Exam answer.** An adjunction \(F\dashv G\) is a natural family of
bijections \(\mathcal D(FA,B)\cong\mathcal C(A,GB)\), natural in both
\(A\) and \(B\).

### Question 2: Right adjoint to integer inclusion

!!! important "Must Know"

    **Original Question.** Let \(\mathbb Z\) and \(\mathbb R\) be the integers and real numbers, respectively, and view them as posets ordered by their usual arithmetic order. Let \(i:\mathbb Z\to\mathbb R\) be the inclusion. Provide a right adjoint \(r:\mathbb R\to\mathbb Z\) to \(i\) and argue why it is one.

Define

\[
r:\mathbb R\to\mathbb Z,
\qquad
r(x)=\lfloor x\rfloor,
\]

where \(\lfloor x\rfloor\) is the greatest integer less than or equal to
\(x\). The inclusion is \(i(n)=n\), and it is monotone because
\(n\leq m\) in \(\mathbb Z\) implies \(i(n)=n\leq m=i(m)\) in \(\mathbb R\).

The floor function is monotone. If \(x\leq y\), then
\(\lfloor x\rfloor\leq x\leq y\), so the greatest-integer property of
\(\lfloor y\rfloor\) gives \(\lfloor x\rfloor\leq\lfloor y\rfloor\).

For every \(n\in\mathbb Z\) and \(x\in\mathbb R\),

\[
i(n)\leq x
\iff n\leq x
\iff n\leq\lfloor x\rfloor
\iff n\leq r(x).
\]

The middle equivalence holds because \(\lfloor x\rfloor\) is the greatest
integer at most \(x\): the forward direction gives \(n\leq\lfloor x\rfloor\),
and the reverse direction uses \(\lfloor x\rfloor\leq x\). Thus the
characterisation of adjunctions between posets gives

\[
\boxed{i\dashv r.}
\]

## 2. Fixed Points

!!! important "Must Know"

    **Original Question.** State Kleene's fixed point theorem and give a brief summary of the proof.

### Theorem 6.12: Kleene's Fixed Point Theorem

Let \(P\) be a based \(\omega\)-CPO and let \(f:P\to P\) be continuous.
Then \(f\) has a least fixed point, given by

\[
\boxed{
\mu f=\bigvee_{n\geq 0} f^n(\bot)
}
\]

where \(f^0=\operatorname{id}_P\), \(f^{n+1}=f\circ f^n\), and \(\bigvee\)
denotes the supremum of the \(\omega\)-chain. In the textbook proof, leastness
is shown against every pre-fixed point \(y\) satisfying \(f(y)\sqsubseteq y\).

### Four-step proof summary

1. **Ascending chain.** Put \(x_0=\bot\) and \(x_{n+1}=f(x_n)\). Since
   \(\bot\sqsubseteq f(\bot)\) and \(f\) is monotone, induction gives
   \(x_n\sqsubseteq x_{n+1}\) for every \(n\).

2. **Existence of the supremum.** Since \(P\) is an \(\omega\)-CPO, the chain
   has a supremum \(u=\bigvee_n x_n\).

3. **Fixed-point property.** Continuity gives

    \[
    f(u)=f\left(\bigvee_nx_n\right)
    =\bigvee_nf(x_n)
    =\bigvee_nx_{n+1}=u.
    \]

4. **Leastness.** If \(f(y)\sqsubseteq y\), induction gives
   \(x_n\sqsubseteq y\): the base case uses \(\bot\sqsubseteq y\), and the
   induction step uses monotonicity and \(f(y)\sqsubseteq y\). Therefore
   \(u\sqsubseteq y\), so \(u=\mu f\).

**Exam answer.** Iterate a continuous endomap from bottom. The iterates form
an ascending chain, its supremum exists and is fixed by continuity, and
induction below every pre-fixed point proves that this fixed point is least.

### Question 2: Partial integer functions

!!! important "Must Know"

    **Original Question.** Let \(P=[\mathbb Z,\mathbb Z_\bot]\) be the set of maps from integers to the flat poset on integers ordered point-wise. Define \(f:P\to P\) by

    \[
    f(h)(a)=
    \begin{cases}
    h(a-1)+a,&a>0,\\
    0,&a\leq0.
    \end{cases}
    \]

    Apply Kleene's fixed point theorem to obtain a fixed point of \(f\).

The flat poset \(\mathbb Z_\bot\) has \(\bot\sqsubseteq z\) for every
integer \(z\), while distinct integers are incomparable. The order on \(P\)
is pointwise:

\[
h\sqsubseteq k
\quad\Longleftrightarrow\quad
\forall a\in\mathbb Z,\ h(a)\sqsubseteq k(a).
\]

Its bottom function is \(\bot_P(a)=\bot\) for every \(a\). Addition is
strict, so \(\bot+a=\bot\); if the first input is an integer, ordinary
integer addition is used.

The pointwise function space \(P=[\mathbb Z,\mathbb Z_\bot]\) is a based
\(\omega\)-CPO: the bottom is \(\bot_P\), and the supremum of an ascending
chain is computed at each integer coordinate. The map \(f\) is
\(\omega\)-continuous because at \(a\leq0\) it is constant, while at
\(a>0\) it is the composite of the coordinate projection
\(h\mapsto h(a-1)\) with the strict continuous map \(z\mapsto z+a\).

Put \(h_k=f^k(\bot_P)\). The first approximants are

| \(k\) | \(a\leq0\) | \(a=1\) | \(a=2\) | \(a=3\) | \(a\geq4\) |
|---|---|---|---|---|---|
| \(0\) | \(\bot\) | \(\bot\) | \(\bot\) | \(\bot\) | \(\bot\) |
| \(1\) | \(0\) | \(\bot\) | \(\bot\) | \(\bot\) | \(\bot\) |
| \(2\) | \(0\) | \(1\) | \(\bot\) | \(\bot\) | \(\bot\) |
| \(3\) | \(0\) | \(1\) | \(3\) | \(\bot\) | \(\bot\) |
| \(4\) | \(0\) | \(1\) | \(3\) | \(6\) | \(\bot\) |

For every \(k\geq1\), the pattern is

\[
h_k(a)=
\begin{cases}
0,&a\leq0,\\
\dfrac{a(a+1)}2,&0<a<k,\\
\bot,&a\geq k.
\end{cases}
\]

This is true for \(k=1\). If it holds for \(k\), then for \(a\leq0\) the
next value is \(0\). For \(a=1\), \(h_k(0)=0\), so
\(h_{k+1}(1)=1\). For \(1<a<k+1\), the induction hypothesis gives

\[
h_{k+1}(a)=h_k(a-1)+a
=\frac{(a-1)a}{2}+a
=\frac{a(a+1)}2.
\]

For \(a\geq k+1\), \(h_k(a-1)=\bot\), and strictness gives
\(h_{k+1}(a)=\bot\). This proves the pattern by induction.

Kleene's theorem now gives

\[
\mu f=\bigvee_{k\geq0}h_k,
\qquad
\boxed{
\mu f(a)=
\begin{cases}
0,&a\leq0,\\
\dfrac{a(a+1)}2,&a>0.
\end{cases}}
\]

Indeed, for \(a>0\) the coordinate becomes defined at stage \(k=a+1\) and
then remains equal to \(a(a+1)/2\). Finally, if \(a\leq0\), then
\(f(\mu f)(a)=0=\mu f(a)\). If \(a>0\), then
\(\mu f(a-1)=0\) when \(a=1\), and otherwise
\(\mu f(a-1)=(a-1)a/2\); in both cases

\[
f(\mu f)(a)=\mu f(a-1)+a=\frac{a(a+1)}2=\mu f(a).
\]

Thus \(\mu f\) is the least fixed point.

## 3. Extension Systems

!!! important "Must Know"

    **Original Question.** Give the definition of an extension system.

### Definition 12.1

Let \(\mathcal C\) be a locally small category. An extension system is a
triple \((F,\eta,(-)^F)\) consisting of an endofunctor

\[
F:\mathcal C\to\mathcal C,
\]

a natural transformation

\[
\eta:\operatorname{Id}_{\mathcal C}\Rightarrow F,
\qquad
\eta_A:A\to FA,
\]

and a family of extension maps, natural in \(A\) and \(B\),

\[
(-)^F_{A,B}:\mathcal C(A,FB)\to\mathcal C(FA,FB).
\]

Thus, for each \(f:A\to FB\), its extension has type

\[
f^F:FA\to FB.
\]

For \(f:A\to FB\) and \(g:B\to FC\), the three extension laws are

\[
\boxed{
f^F\circ\eta_A=f,
\qquad
(\eta_A)^F=\operatorname{id}_{FA},
\qquad
(g^F\circ f)^F=g^F\circ f^F.
}
\]

The types in the third law are

\[
g^F:FB\to FC,
\qquad
g^F\circ f:A\to FC,
\qquad
(g^F\circ f)^F:FA\to FC,
\]

so both sides of the law are morphisms \(FA\to FC\). Naturality of the
extension family means that for \(a:A'\to A\) and \(b:B\to B'\),

\[
(Fb\circ f\circ a)^F=Fb\circ f^F\circ Fa,
\]

whenever \(f:A\to FB\). Separately, naturality of the unit is

\[
Fh\circ\eta_A=\eta_B\circ h
\qquad(h:A\to B).
\]

**Exam answer.** An extension system consists of an endofunctor \(F\), a
natural unit \(\eta:\operatorname{Id}\Rightarrow F\), and a natural extension
operation \(f\mapsto f^F\) satisfying the two unit laws and the associativity
law above.

### Question 2: Inhabited powerset

!!! important "Must Know"

    **Original Question.** Let \(P^+:\mathbf{Set}\to\mathbf{Set}\) be the inhabited powerset functor, where

    \[
    P^+(X)=\{U\subseteq X\mid U\neq\varnothing\}.
    \]

    Provide the structure for an extension system on \(P^+\).

For a function \(h:X\to Y\), define the functor action by direct image:

\[
P^+h:P^+(X)\to P^+(Y),
\qquad
P^+h(U)=h[U].
\]

This is well-defined because \(U\neq\varnothing\) implies \(h[U]\neq\varnothing\).
Direct images preserve identities and composition, so these maps define the
functor \(P^+\).

The unit is

\[
\eta_X:X\to P^+(X),
\qquad
\eta_X(x)=\{x\}.
\]

It is natural because, for \(h:X\to Y\),

\[
P^+h(\eta_X(x))=h[\{x\}]=\{h(x)\}=\eta_Y(h(x)).
\]

For every \(f:X\to P^+(Y)\), define the Lecture 12 extension

\[
f^*=f^{P^+}:P^+(X)\to P^+(Y),
\qquad
f^*(U)=\bigcup_{x\in U}f(x).
\]

This is well-defined. If \(U\neq\varnothing\), choose \(x_0\in U\). Since
\(f(x_0)\neq\varnothing\), an element of \(f(x_0)\) belongs to the union;
therefore \(f^*(U)\neq\varnothing\), and clearly \(f^*(U)\subseteq Y\).

Let \(f:X\to P^+(Y)\) and \(g:Y\to P^+(Z)\). The three extension laws
hold pointwise on every \(U\in P^+(X)\):

\[
\begin{aligned}
(\eta_X)^*(U)
&=\bigcup_{x\in U}\{x\}=U,
\\[2pt]
(f^*\circ\eta_X)(x)
&=f^*(\{x\})=f(x),
\\[2pt]
(g^*\circ f^*)(U)
&=\bigcup_{y\in\bigcup_{x\in U}f(x)}g(y)
=\bigcup_{x\in U}\bigcup_{y\in f(x)}g(y)
=((g^*\circ f)^*)(U).
\end{aligned}
\]

Hence

\[
\boxed{
(\eta_X)^*=\operatorname{id}_{P^+(X)},
\qquad
f^*\circ\eta_X=f,
\qquad
g^*\circ f^*=(g^*\circ f)^*.
}
\]

The types are \(f^*:P^+(X)\to P^+(Y)\), \(g^*:P^+(Y)\to P^+(Z)\),
and \(g^*\circ f:X\to P^+(Z)\), so both sides of the third law have type
\(P^+(X)\to P^+(Z)\). Therefore these data form an extension system on
the inhabited powerset functor.

## 4. Operational Semantics

!!! important "Must Know"

    **Original Question.** Give the call-by-value rule of the big-step semantics for function application in \(\lambda E\) (or generally the \(\lambda\)-calculus).

### Call-by-value application rule

For a typing context \(\Gamma\), the complete big-step rule is

\[
\frac{
\Gamma\vdash t\Downarrow_{A\to B}\lambda x.t'
\qquad
\Gamma\vdash s\Downarrow_A u
\qquad
\Gamma\vdash t'[u]\Downarrow_B v
}{
\Gamma\vdash ts\Downarrow_B v
}
\quad(\mathrm{CBV}).
\]

The three premises say, respectively: evaluate the function term \(t\) to a
lambda abstraction; evaluate the argument \(s\) to a value \(u\); then evaluate
the function body \(t'\) after substituting \(u\) for \(x\), obtaining \(v\).
The conclusion states that the application \(ts\) evaluates to \(v\).

**Exam answer.** Call-by-value evaluates both the function and its argument
before substituting the resulting argument value into the function body.
