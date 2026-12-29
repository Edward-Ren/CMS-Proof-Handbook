# Products and function spaces

*Definition 7.7, p. 70; Theorems 7.5, 7.10 and 8.6, pp. 69, 71–72, 79–80; Definitions 10.14 and 10.17, pp. 106–107.*

## Binary product

**Definition and Types.** A product of \(A,B\) is an object \(A\times B\) with projections \(\pi_1:A\times B\to A,\ \pi_2:A\times B\to B\). For any \(f:X\to A,\ g:X\to B\), there is a unique \(\langle f,g\rangle:X\to A\times B\) with

\[
\pi_1\circ\langle f,g\rangle=f,\qquad
\pi_2\circ\langle f,g\rangle=g.
\]

**Example.** In \(\mathbf{Set}\), \(\langle f,g\rangle(x)=(f(x),g(x))\). In a poset viewed as a category, a binary product is a meet.

**Exam Answer.** “A product represents pairs of morphisms with a common domain through a unique pairing.”

## Domain constructions

**Conditions.** Products of posets use componentwise order. Products of \(\omega\)CPOs use componentwise chain suprema.

For a poset \(P\) and an \(\omega\)CPO \(Q\), the monotone function space \([P,Q]\) is an \(\omega\)CPO with

\[
\left(\bigvee_n f_n\right)(x)=\bigvee_n f_n(x).
\]

For \(\omega\)CPOs \(P,Q\), continuous maps form a subspace \([P,Q]_c\) with the same chain suprema. Both spaces are based when \(Q\) is based.

**Example.** \([\Sigma,\Sigma_\bot]\) models partial state transformations, with \(\Sigma\) discrete. Its bottom is the everywhere-diverging transformation.

**Exam Answer.** “Products take suprema componentwise; function spaces take them pointwise.”

## Cartesian closure

**Definition.** A terminal object \(1\) admits exactly one map \(A\to1\) from each object. A Cartesian closed category has a terminal object, functorial products, and a right adjoint \([A,-]\) to \((-) \times A\) for every \(A\).

**Types and laws.**

\[
\mathcal C(X\times A,B)\cong\mathcal C(X,[A,B]),
\qquad f^\flat(x)(a)=f(x,a).
\]

Evaluation is \(\operatorname{ev}:[A,B]\times A\to B\), and

\[
\operatorname{ev}\circ(f^\flat\times\operatorname{id}_A)=f.
\]

**Example.** Theorem 10.18: \(\mathbf{Set},\mathbf{Pos},\boldsymbol{\omega}\mathbf{CPO},\boldsymbol{\omega}\mathbf{CPO}_\bot\) are Cartesian closed. Their internal Homs contain all functions, monotone functions, or continuous functions, respectively. The strict-map category is not on this list.

**Exam Answer.** “Cartesian closure expresses currying as a natural bijection between maps out of a product and maps into a function object.”
