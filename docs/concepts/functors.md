# Functors and natural transformations

*Definition 2.7, p. 18; Definition 3.6, p. 26; Definition 9.6 and Lemma 9.7, pp. 91–92.*

## Functor

**Definition and Types.** \(F:\mathcal C\to\mathcal D\) assigns an object \(FA\) to each \(A\), and a morphism \(Ff:FA\to FB\) to each \(f:A\to B\).

**Laws.**

\[
F(\operatorname{id}_A)=\operatorname{id}_{FA},
\qquad F(g\circ f)=Fg\circ Ff.
\]

**Example.** A forgetful functor \(\mathbf{Pos}\to\mathbf{Set}\) keeps the underlying set and function, forgetting the order.

**Powerset examples.** Problem 2.2, p. 21, uses \(\mathcal P X\) and its finite-subset variant. Both map \(f:X\to Y\) to direct image \(U\mapsto f^\to(U)\). Direct image preserves identities and composition, and the image of a finite set is finite.

**Exam Answer.** “A functor maps objects and morphisms, preserves their types, and preserves identities and composition.”

## Natural transformation

**Definition.** For \(F,G:\mathcal C\to\mathcal D\), a natural transformation \(\alpha:F\Rightarrow G\) is a family \(\alpha_A:FA\to GA\) satisfying, for every \(f:A\to B\),

\[
Gf\circ\alpha_A=\alpha_B\circ Ff.
\]

Both sides have type \(FA\to GB\). The transformation is the whole family; \(\alpha_A\) is one component.

**Example.** The inclusion \(i_X:X\to UE X\) into a set with an adjoined basepoint is natural (E3.8, p. 27). [Check it elementwise](../examples/naturality.md).

**Exam Answer.** “Naturality says that applying a component before the mapped morphism gives the same result as applying it afterwards.”

## Functor category and natural isomorphism

**Construction.** \([\mathcal C,\mathcal D]\) has functors as objects and natural transformations as morphisms:

\[
(\beta\circ\alpha)_A=\beta_A\circ\alpha_A,
\qquad(\operatorname{id}_F)_A=\operatorname{id}_{FA}.
\]

A natural isomorphism is a natural transformation whose components are isomorphisms. Their inverses form a natural transformation (E9.3).

**Exam Answer.** “A natural isomorphism is an invertible morphism in a functor category; componentwise inverses suffice once naturality is known.”

## Horizontal composition

*Definitions 10.6 and Lemma 10.7, pp. 101–102.*

For \(\alpha:F_1\Rightarrow G_1:\mathcal C\to\mathcal D\) and \(\beta:F_2\Rightarrow G_2:\mathcal D\to\mathcal E\),

\[
(\beta*\alpha)_A
=\beta_{G_1A}\circ F_2(\alpha_A)
=G_2(\alpha_A)\circ\beta_{F_1A}.
\]

Whiskering gives \((H\alpha)_A=H(\alpha_A)\) and \((\alpha K)_A=\alpha_{KA}\). Horizontal and vertical composition obey the interchange law:

\[
(\beta_2\circ\alpha_2)*(\beta_1\circ\alpha_1)
=(\beta_2*\beta_1)\circ(\alpha_2*\alpha_1).
\]
