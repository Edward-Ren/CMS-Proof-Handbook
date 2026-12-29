# Recursion and type encodings

*Examples 11.7–11.10 and Exercises E11.2–E11.4, pp. 114–117; Problem 11.1, p. 122; Problem 13.1, p. 144.*

## Recursive functions

**Definition.** Primitive recursion determines \(h:\mathbb N\times Y\to Z\) from \(f:Y\to Z\) and \(g:\mathbb N\times Y\times Z\to Z\):

\[
h(0,y)=f(y),\qquad h(n+1,y)=g(n,y,h(n,y)).
\]

**Example.** The textbook's addition term is

\[
+\ =\lambda n.\mathbf{fix}\ f.\lambda m.\
\mathbf{if0}\ m\ \mathbf{then}\ n\
\mathbf{else}\ \mathbf{succ}(f(\mathbf{pred}\ m)).
\]

Its type is \(\mathbf N\to\mathbf N\to\mathbf N\). Recursion here constructs a function, not merely a natural number.

**Minimisation.** For \(g:\mathbb N\to\mathbb N\), search for the first \(k\geq n\) with \(g(k)=0\); if there is none, the result is bottom. E11.4 asks for its implementation by recursion. Together with primitive recursion this supports the textbook's discussion of computational universality.

**Exam Answer.** “Higher-order recursion takes fixed points at function types. Minimisation may diverge because a successful search value need not exist.”

## Arithmetic data encodings

**Setting.** Example 11.9 represents an integer by a pair \(\langle a,b\rangle:\mathbf N\times\mathbf N\), interpreted as \(a-b\).

**Condition.**

\[
\langle a,b\rangle\sim\langle c,d\rangle
\iff a+d=b+c.
\]

Componentwise addition represents integer addition. Swapping the two components represents negation.

**Exam Answer.** “An encoding may have several representations of the same value; the representation equality must be specified.”

## Removing product types

**Setting.** Problem 11.1 fixes a result type \(R\) and writes \(A^*=A\to R\). Its translation is

\[
A^\dagger=(A^u)^*,\qquad
\mathbf N^u=\mathbf N^*,\qquad
(A\times B)^u=A^\dagger\to B^\dagger\to R,
\]

\[
(A\to B)^u=(A^\dagger\to B^\dagger)^*.
\]

**Concrete example from the problem.**

\[
(\mathbf N\times\mathbf N)^\dagger
=(\mathbf N^{**}\to\mathbf N^{**}\to R)\to R.
\]

No product remains. The problem asks for a type-preserving term translation, rather than identifying these types literally.

**Exam Answer.** “The encoding passes a consumer of the components instead of returning a product directly.”

## Recursion-free fragment

**Setting.** Problem 13.1 removes fixed-point terms and considers semantics in \(\mathbf{Set}\). It asks for a logical-relation argument proving that every closed term evaluates to a value.

**Distinction.** Termination of this fragment does not imply termination of \(\lambda_Y\), which contains \(\Omega_A\). The source uses the symbol \(\lambda_\to\) differently in p. 113 and Problem 13.1; use the explicit fragment description.
