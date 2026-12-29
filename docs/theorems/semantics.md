# Semantic correspondence theorems

## Arithmetic safety and agreement

*Theorems 1.4, 1.6, 1.8, 1.10 and 1.11; pp. 3, 6–9.*

**Assumption.** \(\vdash e:A\) is derivable in the Arith type system.

**Conclusions.**

- Division by literal zero cannot be well typed (1.4).
- If \(e\to e'\), then \(\vdash e':A\) (subject reduction, 1.6).
- \(e\) evaluates to a numerical result (1.8).
- Untyped denotation is not \(\mathrm{err}\) (1.10).
- Big-step evaluation agrees with typed denotation (1.11).

**Proof sketch.** Induct on the appropriate typing or evaluation derivation. The division case uses positivity of the denominator. This safety theorem concerns Arith, not languages with unrestricted recursion.

## IMP operational–denotational equivalence

*Lemma 9.8, pp. 93–94; Theorem 9.9, p. 94; Corollary 9.10, p. 95.*

**Assumptions.** Use the IMP syntax, operational rules and denotational functors constructed in Chapters 4–9.

**Conclusion.** For a command \(c\),

\[
(c\triangleright\sigma)\Downarrow\sigma'
\iff \llbracket c\rrbracket(\sigma)=\eta_\Sigma(\sigma').
\]

The corresponding context functors \(O,D:\mathcal C_{\mathrm{Imp}}\to\boldsymbol{\omega}\mathbf{CPO}\) are naturally isomorphic.

??? note "Proof sketch"

    1. Arithmetic and Boolean cases follow by structural induction.
    2. Operational-to-denotational agreement for commands follows by induction on the finite evaluation derivation.
    3. For the converse use induction on contexts. In the while case, show the operational transformation is pre-fixed for the denotational unfolding functional.
    4. Leastness puts the denotation below the operational transformation; a nonbottom denotational result therefore has the same operational result.
    5. Components of the natural isomorphism are identities on the common semantic objects; agreement for every context proves naturality.

**Full abstraction.**

\[
\llbracket c_1\rrbracket=\llbracket c_2\rrbracket
\iff
\forall\chi,\sigma,\sigma',\
(\chi[c_1]\triangleright\sigma)\Downarrow\sigma'
\Longleftrightarrow
(\chi[c_2]\triangleright\sigma)\Downarrow\sigma'.
\]

**Exam Answer.** “For IMP, denotational equality agrees exactly with observational equivalence in every context.”

## Good semantics for the higher-order language

*Definition 12.16 and Theorem 12.17, pp. 130–131.*

**Assumptions.** A product-preserving \(D:\mathcal C_{\lambda_Y}\to\mathcal E\) and faithful \(D^0:c\mathcal C_{\lambda_Y}^0\to\mathcal E\) satisfy \(D i=D^0Q^0\). The superscript \(0\) restricts contexts to zero-order types, built from \(\mathbf N\) and products.

**Conclusion.** For closed substitutions, \(D\sigma=D\tau\Rightarrow\sigma\approx\tau\).

**Proof sketch.** Compose with any closing observation. Functoriality preserves the denotational equality; the observed terms have zero-order type. Faithfulness of \(D^0\) reflects equality to the contextual quotient.

**Full abstraction condition.** \(D\) must factor through a faithful functor on the entire contextual quotient, including higher-order types.

## Adequacy claims in Chapter 13

*Lemmas 13.4–13.5 and Theorems 13.6–13.7, pp. 137–139.*

The book states operational-to-denotational agreement, its converse at closed natural-number type, and equivalence of contextual and denotational equality at zero-order types. The converse is obtained via the logical relation and its fundamental property.

**Qualification.** The printed product rules conflict with this model; see [source notes](../quick/source-notes.md). These claims must not be memorised as validated for all printed rules without that qualification. Also, the terms “soundness” and “adequacy” are used with different implication directions on pp. 95 and 138. State the actual implication in an exam answer.
