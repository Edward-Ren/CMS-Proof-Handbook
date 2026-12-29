# Kleisli categories

*Handwritten Lecture 12, Theorem 12.3 and exercise, scan p. 2.*

## Construction

**Definition.** For an extension system \(M\) on \(\mathcal C\), the Kleisli category \(\operatorname{Kl}(M)\) has the same objects as \(\mathcal C\), with

\[
\operatorname{Kl}(M)(A,B)=\mathcal C(A,MB).
\]

**Identity and composition.**

\[
\operatorname{id}^{\operatorname{Kl}}_A=\eta_A,\qquad
g\star f=g^M\circ f:A\to MC,
\]

where \(f:A\to MB\) and \(g:B\to MC\).

**Verification.** \(f\star\eta_A=f\) and \(\eta_B\star f=f\) are the unit laws. The extension associativity law gives

\[
h\star(g\star f)
=h^M\circ g^M\circ f
=(h^M\circ g)^M\circ f
=(h\star g)\star f.
\]

**Exam Answer.** “Kleisli morphisms are effectful computations. Composition extends the second computation before applying it to the first result.”

## Canonical adjunction

**Theorem.** There is an adjunction \(L:\mathcal C\rightleftarrows\operatorname{Kl}(M):R\).

**Types and construction.**

\[
LA=A,\quad Lh=\eta_B\circ h,
\qquad RA=MA,\quad Rf=f^M.
\]

Here \(h:A\to B\) is in \(\mathcal C\), whereas \(f:A\to MB\) represents a Kleisli morphism \(A\to B\).

**Hom correspondence.**

\[
\operatorname{Kl}(M)(LA,B)
=\mathcal C(A,MB)
=\mathcal C(A,RB).
\]

The identity correspondence is natural because precomposition uses \(L\) and postcomposition uses extension. The unit is \(\eta\); the counit at \(B\) is the Kleisli arrow \(MB\to B\) represented by \(\operatorname{id}_{MB}\).

**Exam Answer.** “Every extension system has a Kleisli adjunction whose induced monad is the original one.”

## Arithmetic example

**Setting.** For the exception monad \(\mathbb E=UE\), a Kleisli map \(X\to Y\) is an ordinary function \(X\to Y+\{\mathrm{err}\}\).

**Construction in the scan.** Arithmetic contexts define \(S:\mathcal C_{\mathrm{Arith}}\to\operatorname{Kl}(\mathbb E)\), with \(S(*)=\mathbb Q_{\geq0}\) and \(S(c)(a)=\llbracket c[a]\rrbracket\).

**Verification.** The hole inserts its input without error. Substitution agrees with Kleisli composition because extension propagates an error and otherwise continues with the numerical result.
