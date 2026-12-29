# Adjunctions

*Definition 10.1, p. 97; Definition 10.8 and Theorem 10.9, pp. 102–104.*

## Exam definition: Hom-set natural isomorphism

**Definition.** Given locally small categories \(\mathcal C,\mathcal D\) and functors \(F:\mathcal C\to\mathcal D,\ G:\mathcal D\to\mathcal C\), an adjunction \(F\dashv G\) is a natural isomorphism

\[
\rho_{A,B}:\mathcal D(FA,B)\cong\mathcal C(A,GB),
\]

natural in both \(A\) and \(B\).

**Notation and Types.** On the left are morphisms \(h:FA\to B\) in \(\mathcal D\); on the right are morphisms \(A\to GB\) in \(\mathcal C\). Isomorphism in \(\mathbf{Set}\) means bijection.

**Naturality.** For \(a:A'\to A,\ b:B\to B'\),

\[
\rho_{A',B'}(b\circ h\circ Fa)
=Gb\circ\rho_{A,B}(h)\circ a.
\]

**Example.** For posets, the Hom-sets are empty or singletons. Hence \(F\dashv G\) exactly when \(F(a)\leq b\iff a\leq G(b)\). Naturality follows because parallel morphisms in a poset category are equal. See [floor and discrete posets](../examples/adjoints.md).

**Exam Answer.** “\(F\) is left adjoint to \(G\) when \(\mathcal D(FA,B)\) and \(\mathcal C(A,GB)\) are naturally bijective in both objects.”

## Reflection

**Definition.** For \(G:\mathcal D\to\mathcal C\) and \(A\in\lvert\mathcal C\rvert\), a reflection is \(R\in\lvert\mathcal D\rvert\) and \(i:A\to GR\) such that every \(f:A\to GB\) has exactly one \(f^\sharp:R\to B\) with

\[
Gf^\sharp\circ i=f.
\]

**Types.** \(Gf^\sharp:GR\to GB\) composes with \(i:A\to GR\), yielding \(A\to GB\). A reflection concerns one \(A\); an adjunction provides reflections \((FA,\eta_A)\) for all \(A\), naturally.

**Exam Answer.** “Existence gives a factorisation; uniqueness says every factorisation with that property is the same.”

## Unit, counit and triangles

**Types.**

\[
\eta:\operatorname{Id}_{\mathcal C}\Rightarrow GF,\quad
\varepsilon:FG\Rightarrow\operatorname{Id}_{\mathcal D},
\qquad
\eta_A:A\to GFA,\quad\varepsilon_B:FGB\to B.
\]

**Laws.**

\[
\begin{aligned}
FA&\xrightarrow{F\eta_A}FGFA\xrightarrow{\varepsilon_{FA}}FA,
&\varepsilon_{FA}\circ F\eta_A&=\operatorname{id}_{FA},\\
GB&\xrightarrow{\eta_{GB}}GFGB\xrightarrow{G\varepsilon_B}GB,
&G\varepsilon_B\circ\eta_{GB}&=\operatorname{id}_{GB}.
\end{aligned}
\]

**Exam Answer.** “A natural unit and counit satisfying the two triangle identities equivalently specify an adjunction.”

[The equivalence proof sketch](../theorems/category-theory.md) follows the textbook's \(1\Rightarrow3\Rightarrow2\Rightarrow1\) order.
