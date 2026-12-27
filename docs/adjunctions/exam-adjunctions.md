# Adjunctions: Exam Revision

<small>Teacher exam question · textbook Theorem 10.9 and Example 10.11 · <em>Two-Voice Semantics</em> v0.13.16 · printed pp. 102–105</small>

This page uses the hom-set natural isomorphism as the main exam definition.
The existing page [Reflection, Unit-Counit and Characterisations](chapter10.md)
retains the independent theory and proofs of reflections, units, counits and
triangle identities.

!!! note "Source check"
    The local project contains the authoritative v0.13.16 PDF specified in
    AGENTS.md. No separate v0.16 PDF or Lecture Scan is present in the
    project. The hom-set definition below agrees with Theorem 10.9, and the
    discrete-poset discussion follows Example 10.11. The complete exam
    question is reproduced from the teacher question supplied for this page.

## 1. Adjunction: Definition

### Motivation

For an adjunction, the essential exam object is a correspondence between two
collections of morphisms. The correspondence is not an arbitrary matching:
each hom-set bijection must be natural in the source object and the target
object. This is the hom-set form of the universal property.

### Definition / Theorem Statement

Let \(\mathcal C\) and \(\mathcal D\) be locally small categories, and let

\[
F:\mathcal C\to\mathcal D,\qquad
G:\mathcal D\to\mathcal C.
\]

The functor \(F\) is left adjoint to \(G\) when there is a natural isomorphism

\[
\rho_{A,B}:\mathcal D(FA,B)\xrightarrow{\ \cong\ }\mathcal C(A,GB)
\]

natural in \(A\in\lvert\mathcal C\rvert\) and
\(B\in\lvert\mathcal D\rvert\). We write

\[
F\dashv G.
\]

For \(u:A'\to A\), \(v:B\to B'\), and \(h:FA\to B\), naturality means

\[
Gv\circ\rho_{A,B}(h)\circ u
=\rho_{A',B'}(v\circ h\circ Fu).
\]

This is the same explicit naturality condition used in Theorem 10.9 of the
local textbook.

### Notation and Types

#### What is a Hom-set?

For objects \(X,Y\) in a category \(\mathcal E\), the notation
\(\mathcal E(X,Y)\) denotes the collection of all morphisms with domain \(X\)
and codomain \(Y\):

\[
\mathcal E(X,Y)=\{h\mid h:X\to Y\}.
\]

“Locally small” means that every such collection is a set. Thus an
isomorphism between hom-sets is an isomorphism in \(\mathbf{Set}\), namely a
bijective function.

The two hom-sets in the adjunction definition are

\[
\mathcal D(FA,B)=\{h\mid h:FA\to B\}
\]

and

\[
\mathcal C(A,GB)=\{k\mid k:A\to GB\}.
\]

Therefore

\[
\rho_{A,B}(h):A\to GB
\]

for every \(h:FA\to B\), and \(\rho_{A,B}\) is bijective. Its inverse
recovers each \(h:FA\to B\) uniquely from the corresponding
\(k:A\to GB\).

The phrase “natural in both \(A\) and \(B\)” means that this correspondence
respects composition. Precomposing by \(u:A'\to A\) on the
\(\mathcal C\)-side corresponds to precomposing by \(Fu:FA'\to FA\) on the
\(\mathcal D\)-side. Postcomposing by \(v:B\to B'\) on the
\(\mathcal D\)-side corresponds to postcomposing by \(Gv:GB\to GB'\) on the
\(\mathcal C\)-side.

!!! note "考试记忆"
    \(\mathcal D(FA,B)\) contains arrows \(FA\to B\), while
    \(\mathcal C(A,GB)\) contains arrows \(A\to GB\). The functors \(F\) and
    \(G\) occur on opposite sides of the hom-sets.

### Proof Sketch

To state an adjunction in this form, identify the two hom-sets, define the
component maps \(\rho_{A,B}\), check that each is a bijection, and then check
the two-variable naturality equation. No reflection or triangle-identity
argument is needed for this definition question.

### Complete Formal Proof of the Definition

The statement

\[
F\dashv G
\]

means precisely that there is a family of bijections

\[
\rho_{A,B}:\mathcal D(FA,B)\cong\mathcal C(A,GB)
\]

for all \(A\in\lvert\mathcal C\rvert\) and
\(B\in\lvert\mathcal D\rvert\), satisfying

\[
Gv\circ\rho_{A,B}(h)\circ u
=\rho_{A',B'}(v\circ h\circ Fu)
\]

whenever \(u:A'\to A\), \(v:B\to B'\), and \(h:FA\to B\). The bijection
condition gives existence and uniqueness of the corresponding morphism; the
displayed equation gives compatibility with composition. This is exactly a
natural isomorphism of hom-set functors.

## 2. Poset as a Category

### Definition / Theorem Statement

Let \((P,\leq_P)\) be a poset. Its associated category has:

- objects: the elements \(a\in P\);
- a morphism \(a\to b\) exactly when \(a\leq_P b\);
- at most one morphism between any two objects.

More explicitly,

\[
P(a,b)=
\begin{cases}
\{\ast\},&a\leq_P b,\\
\varnothing,&a\nleq_P b.
\end{cases}
\]

The singleton \(\{\ast\}\) records the unique morphism. Reflexivity gives the
identity \(a\to a\). If \(a\to b\) and \(b\to c\), then
\(a\leq_Pb\leq_Pc\), so transitivity gives the composite \(a\to c\).
Associativity is automatic because there is at most one morphism between any
two fixed objects.

### Notation and Types

A monotone map \(F:P\to Q\) is a functor between the associated poset
categories: \(a\leq_Pa'\) implies
\(F(a)\leq_QF(a')\). Likewise, a monotone map \(G:Q\to P\) is a functor in
the reverse direction.

For \(a\in P\) and \(b\in Q\),

\[
Q(Fa,b)=\{\ast\}\iff F(a)\leq_Qb
\]

and

\[
P(a,Gb)=\{\ast\}\iff a\leq_PG(b).
\]

Each hom-set is therefore either empty or a singleton.

### Proof Sketch

The hom-set isomorphism required for \(F\dashv G\) exists exactly when the two
hom-sets are simultaneously empty or simultaneously singleton. By the
description of poset hom-sets, this is equivalent to
\(F(a)\leq_Qb\iff a\leq_PG(b)\). Naturality is automatic because a poset
category has at most one morphism between any two objects.

### Complete Formal Proof

Let \(F:P\to Q\) and \(G:Q\to P\) be monotone maps. We prove

\[
F\dashv G
\quad\Longleftrightarrow\quad
\forall a\in P,\ \forall b\in Q,\quad
F(a)\leq_Qb\iff a\leq_PG(b).
\]

Suppose first that \(F\dashv G\). For any \(a\in P\) and \(b\in Q\), the
component

\[
\rho_{a,b}:Q(Fa,b)\cong P(a,Gb)
\]

is a bijection. A bijection exists between these two hom-sets exactly when
they have the same existence status, since each is empty or a singleton.
Consequently,

\[
Q(Fa,b)\neq\varnothing
\iff
P(a,Gb)\neq\varnothing.
\]

Using the definition of the poset category gives

\[
F(a)\leq_Qb\iff a\leq_PG(b).
\]

Conversely, assume that

\[
F(a)\leq_Qb\iff a\leq_PG(b)
\]

for all \(a\in P\) and \(b\in Q\). Define \(\rho_{a,b}\) as follows. If
\(Q(Fa,b)=\varnothing\), then \(P(a,Gb)=\varnothing\) by the assumed
equivalence, and \(\rho_{a,b}\) is the unique function
\(\varnothing\to\varnothing\). If \(Q(Fa,b)=\{\ast\}\), then
\(P(a,Gb)=\{\ast\}\), and define \(\rho_{a,b}(\ast)=\ast\). In both cases
\(\rho_{a,b}\) is a bijection.

It remains to prove naturality. Let \(a'\leq_Pa\), \(b\leq_Qb'\), and suppose
\(h:Fa\to b\) exists. Then

\[
F(a')\leq_QF(a)\leq_Qb\leq_Qb',
\]

so both paths in the naturality equation are morphisms from \(a'\) to
\(G(b')\). Since \(P(a',G(b'))\) has at most one element, the two paths are
equal. If no \(h:Fa\to b\) exists, the naturality condition has no element
\(h\) to check. Thus \(\rho\) is natural in both variables, and
\(F\dashv G\).

## 3. Complete Exam Question: Adjunctions

### Original Question

1. Give one of the equivalent definitions of an adjunction.
2. Let \(\mathbb Z\) and \(\mathbb R\) be the integers and real numbers, respectively, and view them as posets ordered by their usual arithmetic order. Let \(i:\mathbb Z\to\mathbb R\) be the inclusion. Provide a right adjoint \(r:\mathbb R\to\mathbb Z\) to \(i\) and argue why it is one.

### Question 1: Answer

Let \(\mathcal C\) and \(\mathcal D\) be locally small categories, and let

\[
F:\mathcal C\to\mathcal D,\qquad
G:\mathcal D\to\mathcal C.
\]

The functor \(F\) is left adjoint to \(G\), written \(F\dashv G\), if there
exists a natural isomorphism

\[
\rho_{A,B}:\mathcal D(FA,B)\xrightarrow{\ \cong\ }\mathcal C(A,GB)
\]

for all \(A\in\lvert\mathcal C\rvert\) and
\(B\in\lvert\mathcal D\rvert\). Explicitly, for
\(u:A'\to A\), \(v:B\to B'\), and \(h:FA\to B\),

\[
Gv\circ\rho_{A,B}(h)\circ u
=\rho_{A',B'}(v\circ h\circ Fu).
\]

The component \(\rho_{A,B}\) is a bijection because the hom-sets are sets.
The equation states that the bijections are compatible with composition in
both categories.

### Question 2: Given / Assumptions

View \(\mathbb Z\) and \(\mathbb R\) as poset categories under their usual
orders. The inclusion is

\[
i:\mathbb Z\to\mathbb R,\qquad i(n)=n.
\]

We seek a functor \(r:\mathbb R\to\mathbb Z\) such that \(i\dashv r\).

### Question 2: Proof Sketch

1. Identify \(\mathbb Z\) and \(\mathbb R\) as poset categories.
2. Identify the inclusion functor \(i(n)=n\).
3. Construct the right adjoint using the floor function.
4. Prove that the floor function is monotone.
5. Apply the characterisation of adjunctions between posets.

### Question 2: Complete Formal Proof

???+ proof "The inclusion \(i\) is left adjoint to the floor function"

    Define

    \[
    r:\mathbb R\to\mathbb Z,\qquad r(x)=\lfloor x\rfloor.
    \]

    By definition, \(\lfloor x\rfloor\) is the greatest integer less than or
    equal to \(x\). Thus, for every \(x\in\mathbb R\),

    \[
    r(x)\in\mathbb Z,\qquad r(x)\leq x,
    \]

    and if \(m\in\mathbb Z\) satisfies \(m\leq x\), then

    \[
    m\leq\lfloor x\rfloor=r(x).
    \]

    For completeness, fix \(x\in\mathbb R\). By the Archimedean property,
    choose \(N\in\mathbb N\) with \(N>|x|\). Then \(-N\leq x\leq N\), so the
    set

    \[
    S_x=\{m\in\mathbb Z\mid m\leq x\}
    \]

    is non-empty and bounded above in \(\mathbb Z\). The order on
    \(\mathbb Z\) has the property that every non-empty subset bounded above
    has a greatest element. Let \(r(x)=\max S_x\). If \(p,q\in S_x\) are both
    greatest, then \(p\leq q\) and \(q\leq p\), so antisymmetry gives \(p=q\).
    Therefore the greatest integer less than or equal to \(x\) exists and is
    unique. Hence \(r\) is well-defined as a function
    \(\mathbb R\to\mathbb Z\).

    The inclusion \(i\) is well-defined and monotone. If \(n\leq m\) in
    \(\mathbb Z\), then

    \[
    i(n)=n\leq m=i(m)
    \]

    in \(\mathbb R\). Therefore \(i:\mathbb Z\to\mathbb R\) is a functor
    between the two poset categories.

    We next prove that \(r\) is monotone. Let \(x,y\in\mathbb R\) with
    \(x\leq y\). Since \(r(x)=\lfloor x\rfloor\leq x\leq y\), the integer
    \(r(x)\) is an integer less than or equal to \(y\). By the defining
    maximality of \(\lfloor y\rfloor\),

    \[
    r(x)\leq\lfloor y\rfloor=r(y).
    \]

    Thus \(r:\mathbb R\to\mathbb Z\) is monotone.

    Let \(n\in\mathbb Z\) and \(x\in\mathbb R\). Since \(i(n)=n\), we have

    \[
    i(n)\leq x\iff n\leq x.
    \]

    We prove the floor equivalence in both directions.

    If \(n\leq x\), then \(n\) is an integer less than or equal to \(x\).
    The greatest-integer property of the floor gives

    \[
    n\leq\lfloor x\rfloor=r(x).
    \]

    Conversely, if \(n\leq\lfloor x\rfloor=r(x)\), then

    \[
    n\leq r(x)\leq x,
    \]

    so \(n\leq x\). Therefore

    \[
    i(n)\leq x
    \iff n\leq\lfloor x\rfloor
    \iff n\leq r(x).
    \]

    It remains to translate this equivalence into the hom-set natural
    isomorphism. In the poset categories,

    \[
    \mathbb R(i(n),x)=
    \begin{cases}
    \{\ast\},&i(n)\leq x,\\
    \varnothing,&i(n)\nleq x,
    \end{cases}
    \qquad
    \mathbb Z(n,r(x))=
    \begin{cases}
    \{\ast\},&n\leq r(x),\\
    \varnothing,&n\nleq r(x).
    \end{cases}
    \]

    The proved equivalence shows that these two hom-sets are simultaneously
    empty or singleton. Define

    \[
    \rho_{n,x}:\mathbb R(i(n),x)\xrightarrow{\ \cong\ }\mathbb Z(n,r(x))
    \]

    as the unique bijection between them. The correspondence is natural. If
    \(m\leq n\) in \(\mathbb Z\) and \(x\leq y\) in \(\mathbb R\), then any
    morphism \(i(n)\to x\) gives a composite

    \[
    i(m)\to i(n)\to x\to y.
    \]

    Both paths in the naturality equation therefore have the same source
    \(m\) and target \(r(y)\). There is at most one morphism between two
    objects of a poset category, so the two paths are equal. If the source
    hom-set is empty, the naturality condition is vacuous.

    Hence \(\rho\) is a natural isomorphism

    \[
    \mathbb R(i-, -)\cong\mathbb Z(-,r-),
    \]

    and therefore

    \[
    i\dashv r.
    \]

### Key Takeaways

- The right adjoint to the inclusion \(\mathbb Z\hookrightarrow\mathbb R\) is
  \(r(x)=\lfloor x\rfloor\).
- The decisive poset calculation is
  \(i(n)\leq x\iff n\leq r(x)\).
- The hom-set correspondence is a bijection between empty sets or between
  singleton sets.

### Common Mistakes

- Using the ceiling function instead of the floor function. The right adjoint
  requires the greatest integer below \(x\).
- Proving only \(r(x)\leq x\) and omitting the maximality condition.
- Calling the order equivalence an adjunction without explaining the
  corresponding hom-set bijection.
- Omitting naturality. In poset categories it is automatic from uniqueness of
  morphisms, but it still has to be identified.
