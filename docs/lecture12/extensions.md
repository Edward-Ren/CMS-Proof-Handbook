# Extension systems

*Handwritten Lecture 12, Definition 12.1, scan p. 1. This is not textbook Definition 12.1.*

## Definition

An extension system on a locally small category \(\mathcal C\) consists of an endofunctor \(F:\mathcal C\to\mathcal C\), a natural transformation \(\eta:\operatorname{Id}\Rightarrow F\), and a natural extension operation

\[
(-)^F_{A,B}:\mathcal C(A,FB)\to\mathcal C(FA,FB).
\]

**Notation and Types.** \(f:A\to FB\) acts on a pure input; \(f^F:FA\to FB\) acts on an effectful input. The component \(\eta_A:A\to FA\) inserts a pure result.

## Laws and naturality

For \(f:A\to FB,\ g:B\to FC\),

\[
f^F\circ\eta_A=f,\qquad
(\eta_A)^F=\operatorname{id}_{FA},\qquad
(g^F\circ f)^F=g^F\circ f^F.
\]

Naturality in both variables means that for \(a:A'\to A,\ b:B\to B'\),

\[
(Fb\circ f\circ a)^F=Fb\circ f^F\circ Fa.
\]

This is separate from naturality of the unit: \(Fh\circ\eta_A=\eta_B\circ h\).

**Exam Answer.** “An extension system has a functor, a natural unit and a natural extension operation satisfying the two unit laws and the associativity law.”

## Exam example: inhabited powerset

**Setting.** \(P^+X=\{U\subseteq X\mid U\neq\varnothing\}\), with \(P^+f(U)=f^\to(U)\). These subsets need not be finite.

**Construction.**

\[
\eta_X(x)=\{x\},\qquad
f^{P^+}(U)=\bigcup_{x\in U}f(x)
\quad(f:X\to P^+Y).
\]

**Well-definedness.** \(U\) contains some \(x\), and \(f(x)\) contains an element, so the union is inhabited. \(P^+\varnothing=\varnothing\); no global choice function is needed to prove one union is nonempty.

??? note "Proof sketch: laws and both naturalities"

    1. Direct images preserve nonempty sets, identities and composition, so \(P^+\) is a functor.
    2. \(P^+h(\{x\})=\{h(x)\}\), so \(\eta\) is natural.
    3. \(f^{P^+}(\{x\})=f(x)\), and \(\bigcup_{x\in U}\{x\}=U\).
    4. Both associativity expressions are \(\bigcup_{x\in U}\bigcup_{y\in f(x)}g(y)\).
    5. Direct image commutes with union, so extending \(P^+b\circ f\circ a\) equals \(P^+b\circ f^{P^+}\circ P^+a\).

**Exam Answer.** “Use singleton insertion as the unit and union of the image family as extension.”
