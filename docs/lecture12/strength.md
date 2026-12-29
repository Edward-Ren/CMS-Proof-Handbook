# Cartesian closure and strong extension

*Handwritten Lecture 12, Definitions 12.4 and 12.7, Theorems 12.5 and 12.8, Lemma 12.6; scan p. 3.*

## Cartesian closure recap

Definitions and ordinary examples are on the [products card](../concepts/products.md). The scan states that \(\mathbf{Set},\mathbf{Pos},\boldsymbol{\omega}\mathbf{CPO},\boldsymbol{\omega}\mathbf{CPO}_\bot\) are Cartesian closed (Theorem 12.5).

**Types.** The external Hom-set \(\mathcal C(A,B)\) is a set of morphisms. The internal Hom \([A,B]\) is an object of \(\mathcal C\).

## Representation by global elements

**Lemma 12.6.** In a Cartesian closed category,

\[
\operatorname{rep}_{A,B}:\mathcal C(A,B)\cong\mathcal C(1,[A,B])
\]

is natural. An arrow \(1\to[A,B]\) represents one morphism \(A\to B\).

**Construction.** Curry \(f\circ\pi_2:1\times A\to B\). The inverse sends \(u:1\to[A,B]\) to \(\operatorname{ev}\circ\langle u\circ!,\operatorname{id}_A\rangle:A\to B\).

**Proof sketch.** \(1\times A\cong A\) and the currying bijection are natural isomorphisms. Their composite gives the stated bijection and its inverse.

**Exam Answer.** “A map \(A\to B\) can be represented as a global element of the internal function object \([A,B]\).”

## Strong extension system

**Definition 12.7.** An extension system is strong in the scan's formulation when extension is represented by a natural family of morphisms

\[
\operatorname{ext}_{A,B}:[A,FB]\to[FA,FB]
\]

whose action on represented maps agrees with external extension:

\[
(-)^F
=\operatorname{rep}^{-1}\circ
\mathcal C(1,\operatorname{ext}_{A,B})\circ
\operatorname{rep}.
\]

**Distinction.** An ordinary extension operation is a function between Hom-sets. Strong extension is also realised as a morphism between internal Hom-objects.

**Exam Answer.** “Strength makes extension available inside the category's function objects, with the prescribed action on global elements.”

## Bottom extension is strong

**Theorem 12.8.** The bottom extension system on \(\boldsymbol{\omega}\mathbf{CPO}\) is strong.

**Construction.** Add a fresh bottom to \(P\), writing \(\eta_P:P\to P_\bot\). For \(f:P\to Q_\bot\),

\[
\operatorname{ext}(f)(\bot)=\bot,\qquad
\operatorname{ext}(f)(\eta_P(x))=f(x).
\]

**Verification.** Extension preserves the pointwise order. For an ascending chain \(f_n\), both \(\operatorname{ext}(\bigvee_nf_n)\) and \(\bigvee_n\operatorname{ext}(f_n)\) are bottom at the fresh bottom and equal \(\bigvee_nf_n(x)\) at \(\eta_P(x)\). Hence ext is continuous.

The scan cites the extension-continuity calculation of textbook Lemma 8.7, pp. 80–81. Here \(P_\bot\) lifts an existing ordered domain; it is not the flat order on the underlying set when \(P\) has nontrivial order.
