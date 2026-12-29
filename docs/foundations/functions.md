# Functions, images and fibres

*Textbook Appendix A, printed pp. 149–151.*

## Functions and function spaces

**Definition.** A function \(f:X\to Y\) assigns exactly one \(f(x)\in Y\) to each \(x\in X\). The function space \(Y^X\) is the set of all such functions.

**Notation and Types.** \(f\in Y^X\) is a function; \(f(x)\in Y\) is a value. For \(g:Y\to Z\), \(g\circ f:X\to Z\).

**Laws.**

\[
(g\circ f)(x)=g(f(x)),\qquad \operatorname{id}_X(x)=x.
\]

Composition is associative; identities do not change a function. Extensionality gives \(f=g\) exactly when \(f(x)=g(x)\) for every \(x\).

**Exam Answer.** “Two functions with the same domain and codomain are equal if they agree at every input.”

## Image, preimage and fibre

**Definition and Types.**

\[
\begin{aligned}
f^\to &: \mathcal P(X)\to\mathcal P(Y),
& f^\to(U)&=\{f(x)\mid x\in U\},\\
f^\leftarrow &: \mathcal P(Y)\to\mathcal P(X),
& f^\leftarrow(V)&=\{x\in X\mid f(x)\in V\}.
\end{aligned}
\]

The textbook writes \(f^\leftarrow(y)\) for the fibre \(f^\leftarrow(\{y\})\). Earlier handbook pages used the equivalent notation \(f^{-1}(\{y\})\):

\[
f^{-1}(\{y\})=\{x\in X\mid f(x)=y\}.
\]

The fibre contains **all original inputs mapped to the selected output \(y\)**. Preimage acts on subsets, not individual outputs as an inverse function would; \(f\) need not be invertible.

**Example.** In a distribution pushforward, the probability of \(y\) is the sum of the probabilities of the inputs in this fibre. See [the calculation](../examples/distributions.md).

**Exam Answer.** “The preimage of \(V\subseteq Y\) consists of all \(x\in X\) whose image belongs to \(V\).”

## Countability and choice

**Definition.** \(X\) is countable if an injection \(X\to\mathbb N\) exists. Finite sets, including the empty set, count as countable; the textbook uses \(0\in\mathbb N\).

**Conditions.** A total functional relation has one output for every input and defines a unique function (Definition A.1, p. 150). Choosing from arbitrary nonempty sets is stronger: it invokes a choice principle.

**Example.** For nonempty subsets \(f(x)\subseteq\mathbb N\), selecting \(\min f(x)\) needs no arbitrary choice, since the minimum is unique.

**Exam Answer.** “Countable includes finite. A unique output can define a function by map comprehension; arbitrary choices need a separate assumption.”
