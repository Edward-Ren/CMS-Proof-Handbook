# Contextual equivalence and quotient categories

*Definitions 12.3, 12.5 and 12.9; Theorem 12.10; pp. 124–128.*

## Contextual equivalence

**Definition.** A \((\Gamma,A)\)-closing context \(C\) turns any \(\Gamma\vdash t:A\) into a closed term \(C[t]:\mathbf N\). Two terms \(t_1,t_2\) are contextually equivalent when every such observation agrees:

\[
t_1\approx_{\Gamma;A}t_2
\iff
\forall C,\forall n\in\mathbb N,\
C[t_1]\Downarrow_{\mathbf N}n
\Longleftrightarrow C[t_2]\Downarrow_{\mathbf N}n.
\]

**Types.** A typing context lists variables; an observing context is syntax with holes. They are different objects despite sharing the word “context”.

**Example.** For \(x:\mathbf N\), \(C=(\lambda x.-)\,0\) distinguishes \(\mathbf{pred}(\mathbf{succ}\ x)\) from \(\mathbf{succ}\ x\), yielding \(0\) and \(1\) (Example 12.6, p. 125).

**Exam Answer.** “Contextually equivalent terms cannot be distinguished by any well-typed closing context observing a natural-number result.”

## Congruence and quotient

**Definition.** A congruence is a family of equivalence relations on Hom-sets stable under composition:

\[
f\sim g\ \Longrightarrow\ h\circ f\circ k\sim h\circ g\circ k.
\]

**Construction.** \(\mathcal C/{\sim}\) has the same objects, equivalence classes \([f]\) as morphisms, identities \([\operatorname{id}_A]\), and \([g]\circ[f]=[g\circ f]\). Congruence ensures independence of representatives.

**Universal property.** If \(F:\mathcal C\to\mathcal D\) identifies congruent morphisms, there is a unique \(F^\sharp:\mathcal C/{\sim}\to\mathcal D\) satisfying \(F^\sharp Q=F\), where \(Qf=[f]\).

**Example.** Contextual equivalence is a congruence (Lemma 12.11), giving \(c\mathcal C_{\lambda_Y}=\mathcal C_{\lambda_Y}/{\approx}\).

**Exam Answer.** “Quotienting makes congruent morphisms equal while preserving composition.”

## Full, faithful and equivalent

*Definitions 12.12 and 12.14, p. 129; Definition 14.1, p. 145.*

**Conditions.** For \(F:\mathcal C\to\mathcal D\), inspect each map

\[
F_{A,B}:\mathcal C(A,B)\to\mathcal D(FA,FB).
\]

- **Full:** each map is surjective.
- **Faithful:** each map is injective.
- **Fully faithful:** each map is bijective.
- **Essentially surjective:** every \(B\in\lvert\mathcal D\rvert\) is isomorphic to some \(FA\).

An equivalence has a quasi-inverse \(G\) with natural isomorphisms \(GF\cong\operatorname{Id}\) and \(FG\cong\operatorname{Id}\). A weak equivalence is fully faithful and essentially surjective.

**Example.** The forgetful functor \(\mathbf{Pos}\to\mathbf{Set}\) is faithful. The inclusion of based posets with all monotone maps into \(\mathbf{Pos}\) is full and faithful, although not surjective on objects (Example 12.13).

**Exam Answer.** “Full and faithful concern morphisms between fixed objects, not surjectivity or injectivity of the object map.”
