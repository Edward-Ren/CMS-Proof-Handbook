# Category-theoretic theorems

## Flat-domain extension property

*Theorem 8.5, p. 79.*

**Assumptions.** \(X\) is a set, \(P\) a based \(\omega\)CPO, and \(f:X\to U_sP\) a function.

**Conclusion.** A unique strict continuous \(f^\sharp:\operatorname{Flat}X\to P\) extends \(f\):

\[
f^\sharp(\bot)=\bot_P,\qquad f^\sharp(\eta_X(x))=f(x).
\]

**Proof sketch.** These equations force every value, giving uniqueness. They define a monotone map because only bottom lies strictly below another element in the flat order. Every flat chain is eventually constant, so the extension preserves its supremum.

**Exam Answer.** “A function from a set into a based domain extends uniquely to a strict continuous function from the flat domain.”

## Characterisations of adjunctions

*Theorem 10.9, printed pp. 102–104.*

**Assumptions.** \(\mathcal C,\mathcal D\) are locally small; \(F:\mathcal C\to\mathcal D,\ G:\mathcal D\to\mathcal C\) are functors.

**Equivalent conclusions.**

1. \(F\dashv G\) by reflections \((FA,\eta_A)\).
2. A natural unit and counit satisfy the triangle identities.
3. \(\mathcal D(FA,B)\cong\mathcal C(A,GB)\), naturally in both variables.

??? note "Proof sketch: textbook order 1 → 3 → 2 → 1"

    1. From reflections define \(\rho(h)=Gh\circ\eta_A\); the unique lift \(f^\sharp\) is its inverse. Uniqueness proves both inverse equations.
    2. Naturality follows from \(GF(a)\circ\eta_{A'}=\eta_A\circ a\) and functoriality:

        \[
        \rho(bhFa)=Gb\circ\rho(h)\circ a.
        \]

    3. From \(\rho\), put \(\eta_A=\rho_{A,FA}(\operatorname{id}_{FA})\) and \(\varepsilon_B=\rho^{-1}_{GB,B}(\operatorname{id}_{GB})\). Naturality of \(\rho\) and its inverse gives naturality of both families.
    4. The same naturality identities give \(\rho(h)=Gh\eta_A\) and \(\rho^{-1}(f)=\varepsilon_BFf\). Applying the inverse equations to identities gives both triangles.
    5. Conversely define \(f^\sharp=\varepsilon_B\circ Ff\). Naturality of \(\eta\) and the \(G\)-triangle give \(Gf^\sharp\eta_A=f\). If \(Gg\eta_A=f\), counit naturality and the \(F\)-triangle give \(g=\varepsilon_BFf=f^\sharp\).

**Exam Answer.** “Reflections, unit–counit triangles and natural Hom-set bijections are equivalent descriptions of an adjunction.”

## Essential uniqueness of adjoints

*Theorem 10.15, p. 106.*

**Assumptions.** \(F,F'\) are left adjoint to the same \(G\), with units \(\eta,\eta'\) and counits \(\varepsilon,\varepsilon'\).

**Conclusion.** There is a unique natural isomorphism \(\varphi:F\Rightarrow F'\) compatible with both adjunctions:

\[
G\varphi\circ\eta=\eta',
\qquad \varepsilon'\circ\varphi G=\varepsilon.
\]

**Proof sketch.** Lift \(\eta'_A\) through the reflection for \(F\), and \(\eta_A\) through the reflection for \(F'\). Uniqueness proves that the composites are identities and that the family is natural.

## Yoneda lemma

*Lemma 10.4, p. 100; marked optional in the textbook.*

**Assumptions.** \(\mathcal C\) is locally small, \(H:\mathcal C\to\mathbf{Set}\), and \(A\in\lvert\mathcal C\rvert\).

**Conclusion and formula.**

\[
\operatorname{Nat}(\mathcal C(A,-),H)\cong HA,
\qquad \alpha\longmapsto\alpha_A(\operatorname{id}_A).
\]

**Proof sketch.** Given \(u\in HA\), define \(\alpha_B(h)=Hh(u)\). Functoriality proves naturality. Naturality at \(h:A\to B\) and the identity law prove the two constructions inverse.

**Consequence.** Objects \(A,B\) are isomorphic iff their covariant representable functors \(\mathcal C(A,-)\) and \(\mathcal C(B,-)\) are naturally isomorphic.

## Weak equivalence versus equivalence

*Theorem 14.2, p. 145.*

**Assumptions.** \(F:\mathcal C\to\mathcal D\) is fully faithful and essentially surjective. Assume choice for the relevant collections of objects.

**Conclusion.** \(F\) has a quasi-inverse and is an equivalence.

**Proof sketch.** Choose \(GB\) and an isomorphism \(FGB\cong B\). Full faithfulness lifts each conjugated morphism uniquely to define \(G\). Uniqueness proves functor laws and the required natural isomorphisms.

**Exam Answer.** “Under the stated choice assumption, a fully faithful, essentially surjective functor is an equivalence.”
