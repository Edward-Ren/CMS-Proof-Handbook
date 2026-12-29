# Categories and Hom-sets

*Definition 2.3, p. 13; Definition 2.5, p. 17; Exercise E3.10, p. 29; §10.2, pp. 98–100.*

## Category

**Definition.** A category \(\mathcal C\) has objects \(A\in\lvert\mathcal C\rvert\), morphism collections \(\mathcal C(A,B)\), identities \(\operatorname{id}_A:A\to A\), and composition.

**Notation and Types.**

\[
f\in\mathcal C(A,B),\quad g\in\mathcal C(B,C),
\qquad g\circ f\in\mathcal C(A,C).
\]

A Hom-set contains **morphisms between two fixed objects**. It need not contain the objects or their elements.

**Laws.**

\[
\operatorname{id}_B\circ f=f=f\circ\operatorname{id}_A,
\qquad h\circ(g\circ f)=(h\circ g)\circ f.
\]

**Example.** In \(\mathbf{Set}\), objects are sets and morphisms are functions. See the [category examples](../examples/categories.md) for all four pieces of each construction.

**Exam Answer.** “A category consists of objects and morphisms, with associative composition and an identity morphism at every object.”

**Generalised elements.** A morphism \(A\to X\) is an \(A\)-shaped generalised element of \(X\) (pp. 14–15). In \(\mathbf{Set}\), maps \(1\to X\) correspond to elements of \(X\). In based sets, a based map from the one-point based set can select only the basepoint; a based two-point set can select an arbitrary element.

## Isomorphism

**Definition.** \(f:A\to B\) is an isomorphism if some \(g:B\to A\) satisfies \(g\circ f=\operatorname{id}_A\) and \(f\circ g=\operatorname{id}_B\).

**Example.** Isomorphisms in \(\mathbf{Set}\) are bijections. In \(\mathbf{Pos}\), both the function and its inverse must be monotone.

**Exam Answer.** “An isomorphism has a two-sided inverse.” One inverse equation alone is insufficient.

## Opposite category and Hom-functor

**Construction.** \(\mathcal C^{op}\) has the same objects and \(\mathcal C^{op}(A,B)=\mathcal C(B,A)\). Identities are unchanged; composition reverses the order.

For locally small \(\mathcal C\), Definition 10.3 gives

\[
\mathcal C(-,+):\mathcal C^{op}\times\mathcal C\to\mathbf{Set},
\qquad
\mathcal C(a,b)(h)=b\circ h\circ a,
\]

where \(a:A'\to A,\ b:B\to B',\ h:A\to B\).

**Exam Answer.** “The Hom-functor is contravariant in its first argument and covariant in its second.”

## Size

**Definition.** A small category has a set of objects and morphisms. A locally small category has a set \(\mathcal C(A,B)\) for each pair, but its objects may form a larger collection.

**Example.** A poset gives a small category. \(\mathbf{Set}\) is locally small, not a set of all sets.

**Condition.** The textbook uses three cumulative set universes. Hom-set adjunction definitions assume local smallness; this makes their components bijections in \(\mathbf{Set}\).
