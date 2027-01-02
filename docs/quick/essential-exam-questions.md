# Essential Exam Questions

*Must Know; first question from each official exam group. Exam wording was checked against the teacher's local question file. Mathematical notation was checked against Two-Voice Semantics v0.13.16 and Lecture 12, whose scan has independent page numbering.*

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
