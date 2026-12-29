# Concrete adjunctions

*Example 10.11, pp. 104–105; Example 10.12 and E10.8, p. 105; official example exam.*

## Inclusion of integers into reals

**Setting.** Regard \(\mathbb Z\) and \(\mathbb R\), with their usual orders, as categories. Define \(i:\mathbb Z\to\mathbb R\) by \(i(n)=n\).

**Construction.** Its right adjoint is \(r(x)=\lfloor x\rfloor\), the greatest integer at most \(x\).

**Essential verification.** The Archimedean property and discreteness of integers give a unique \(k\) with \(k\leq x<k+1\), so \(r\) is well defined. Inclusion is monotone. If \(x\leq y\), then \(\lfloor x\rfloor\leq x\leq y\); greatestness of \(\lfloor y\rfloor\) gives \(\lfloor x\rfloor\leq\lfloor y\rfloor\).

For every integer \(n\) and real \(x\),

\[
i(n)\leq x\iff n\leq\lfloor x\rfloor\iff n\leq r(x).
\]

The forward direction uses greatestness; the reverse uses \(\lfloor x\rfloor\leq x\).

Thus \(\mathbb R(i(n),x)\cong\mathbb Z(n,r(x))\). Both Hom-sets are simultaneously empty or singleton. Every naturality square commutes because the target poset has at most one parallel arrow. Therefore \(i\dashv r\).

**Exam Answer.** “The right adjoint of inclusion is floor: \(n\leq x\) exactly when \(n\leq\lfloor x\rfloor\).”

## Discrete poset and underlying set

**Setting.** \(\operatorname{Disc}:\mathbf{Set}\to\mathbf{Pos}\) equips \(X\) with equality order; \(U:\mathbf{Pos}\to\mathbf{Set}\) forgets order.

**Verification.** Any function \(f:X\to UP\) is monotone from \(\operatorname{Disc}(X)\), since \(x\leq y\) there means \(x=y\). It has a unique lift with the same underlying function, and \(i_X=\operatorname{id}_X:X\to U\operatorname{Disc}(X)\).

\[
\mathbf{Pos}(\operatorname{Disc}(X),P)
\cong\mathbf{Set}(X,UP).
\]

Pre- and postcomposition are unchanged, so the correspondence is natural. Hence \(\operatorname{Disc}\dashv U\).

## Supremum and constant chain

**Setting.** For an \(\omega\)CPO \(P\), \(K:P\to[\omega,P]\) sends \(x\) to the constant chain at \(x\).

**Verification.**

\[
\sup c\leq x
\iff \forall n,\ c_n\leq x
\iff c\sqsubseteq K(x).
\]

Thus \(\sup\dashv K\). The middle condition is precisely the definition of upper bound.

**Exam Answer.** “To prove an adjunction between posets, prove monotonicity and the single order equivalence.”
