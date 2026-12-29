# Naturality and contravariance

*E3.8, p. 27; Example 3.9 and E3.10, pp. 28–29; Theorem 3.7, pp. 27–28.*

## Inclusion into an adjoined basepoint

**Setting.** \(E:\mathbf{Set}\to\mathbf{Set}_\bullet\) adjoins a fresh basepoint; \(U\) forgets it. Use tagged elements:

\[
UE X=\{0\}\sqcup\{(1,x)\mid x\in X\},\qquad i_X(x)=(1,x).
\]

For \(f:X\to Y\), \(UEf(0)=0\) and \(UEf(1,x)=(1,f(x))\).

**Verification.**

\[
(UEf\circ i_X)(x)=(1,f(x))=(i_Y\circ f)(x).
\]

Thus \(i:\operatorname{Id}\Rightarrow UE\).

**Exam Answer.** “The component \(i_X\) inserts an element. Naturality says that insertion commutes with every function.”

## A family that is not natural

**Setting.** Example 3.9 chooses the minimum of a nonempty finite subset of a linearly ordered set.

**Calculation.** Take \(X=\{0,1\}\), \(Y=\{2,3\}\), and \(f(0)=3,\ f(1)=2\). Mapping the minimum of \(X\) yields \(3\); choosing the minimum of its image yields \(2\).

**Conclusion.** Being able to define components does not prove naturality. Arbitrary functions need not preserve the chosen ordering.

## Contravariant function space

**Setting.** Fix a set \(A\). Let \(HX=A^X\), and for \(f:X\to Y\),

\[
Hf:A^Y\to A^X,\qquad Hf(u)=u\circ f.
\]

**Verification.** \(H(\operatorname{id})=\operatorname{id}\), and for \(g:Y\to Z\),

\[
H(g\circ f)(u)=u\circ g\circ f=(Hf\circ Hg)(u).
\]

Hence \(H:\mathbf{Set}^{op}\to\mathbf{Set}\). Writing \(Hg\circ Hf\) would reverse the required types.

**Exam Answer.** “Precomposition reverses the direction of the function-space map.”

## Operational versus denotational Arith

**Construction.** For the functors on [Arith contexts](../concepts/arith.md), set \(\sigma(\mathrm{err})=\varnothing\) and \(\sigma(a)=\{a\}\).

**Naturality.** \(\sigma\circ Sc=Oc\circ\sigma\) for each context \(c\). On a number this follows from agreement between evaluation and denotation; on error both sides are empty. This is Theorem 3.7.

**Distinction.** This compares two semantic functors. It is a different naturality statement from comparing distributions across functions between underlying sets.
