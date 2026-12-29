# State, divergence and effectful functions

*Handwritten Lecture 12, Theorem 12.9 and concluding semantics, scan p. 4.*

## Four effect functors

**Setting.** Work in \(\boldsymbol{\omega}\mathbf{CPO}\). The scan uses \(\Sigma=[\mathrm{Loc},\mathbb N]\), with discrete natural numbers. The IMP textbook instead uses integer-valued states.

| Effects \(E\) | Object \(M_E P\) |
|---|---|
| \(\varnothing\) | \(P\) |
| \(\{\mathrm{Div}\}\) | \(P_\bot\) |
| \(\{\mathrm{Mem}\}\) | \([\Sigma,\Sigma\times P]_c\) |
| \(\{\mathrm{Div},\mathrm{Mem}\}\) | \([\Sigma,(\Sigma\times P)_\bot]_c\) |

The scan abbreviates these function spaces by exponent notation.

**Exam Answer.** “State computations consume a state and return a new state with a value. Divergence adds a bottom outcome.”

## Memory extension

**Types.** \(k:\Sigma\to\Sigma\times A\), and \(f:A\to[\Sigma,\Sigma\times B]_c\).

**Construction.**

\[
\eta_A(x)(\sigma)=(\sigma,x),\qquad
M_{\mathrm{Mem}}h(k)=(\operatorname{id}_\Sigma\times h)\circ k,
\]

\[
f^{\mathrm{Mem}}(k)(\sigma)=f(x)(\sigma')
\quad\text{where }k(\sigma)=(\sigma',x).
\]

**Verification.** Inserting a value leaves the state unchanged. Extending the unit returns the original state–value pair. Both associations of three computations pass the same intermediate states in the same order.

With divergence, extension returns bottom if the first computation diverges; otherwise it runs the continuation on the returned state.

## Effect inclusion

**Theorem 12.9.** The scan states these constructions are strong extension systems. For \(E\subseteq E'\), maps \(i_A:M_EA\to M_{E'}A\) preserve units and extensions:

\[
i_A\circ\eta_A^E=\eta_A^{E'},
\qquad
i_B\circ f^{M_E}=(i_B\circ f)^{M_{E'}}\circ i_A.
\]

**Example.** From memory to memory-and-divergence, apply the bottom injection to each state–value result. From divergence to both effects, keep the current state when a value exists and preserve bottom.

**Proof sketch of naturality.** For \(h:A\to B\), use \(M_Eh=(\eta_B^E h)^{M_E}\), then apply extension and unit preservation:

\[
i_B\circ M_Eh=M_{E'}h\circ i_A.
\]

## Higher-order effectful types

**Definition and Types.**

\[
\begin{aligned}
\llbracket\mathbf{unit}\rrbracket&=1,&
\llbracket\mathbf N\rrbracket&=\operatorname{Disc}(\mathbb N),\\
\llbracket A\times B\rrbracket&=\llbracket A\rrbracket\times\llbracket B\rrbracket,&
\llbracket A\xrightarrow{E}B\rrbracket
&=[\llbracket A\rrbracket,M_E\llbracket B\rrbracket]_c.
\end{aligned}
\]

A judgement \(\Gamma\vdash_E t:A\) denotes a map \(\llbracket\Gamma\rrbracket\to M_E\llbracket A\rrbracket\).

**Condition.** When \(\mathrm{Div}\in E\), the computation object has a bottom, so continuous recursive functionals can be interpreted by Kleene's theorem.

**Exam Answer.** “The arrow type records the effect in its codomain: an effectful function maps a value to a computation.”
