# IMP: states and commands

*Definitions 4.1, 4.4 and 4.5, pp. 34, 36–37; Chapters 7–9.*

## Syntax and state

**Definition and Types.** A memory state is \(\sigma\in\Sigma=\mathrm{Loc}\to\mathbb Z\). The update \(\sigma[x\mapsto n]\) changes \(x\) to \(n\) and leaves all other locations unchanged.

Commands are \(\mathbf{noop}\), \(x:=a\), \(c_1;c_2\), conditionals and while-loops. Arithmetic expressions use integer constants, locations, addition, subtraction and multiplication; Boolean expressions use comparisons and Boolean connectives.

**Exam Answer.** “A state maps locations to integers; a command may transform a state or diverge.”

## Big-step operational semantics

**Judgements.** \((a\triangleright\sigma)\Downarrow n\), \((b\triangleright\sigma)\Downarrow v\), and \((c\triangleright\sigma)\Downarrow\sigma'\) have different result types.

**Rules to reproduce.**

\[
\frac{(a\triangleright\sigma)\Downarrow n}
{(x:=a\triangleright\sigma)\Downarrow\sigma[x\mapsto n]}
\qquad
\frac{(c_1\triangleright\sigma)\Downarrow\sigma'
\quad(c_2\triangleright\sigma')\Downarrow\sigma''}
{(c_1;c_2\triangleright\sigma)\Downarrow\sigma''}.
\]

\[
\frac{(b\triangleright\sigma)\Downarrow\mathrm{ff}}
{(\mathbf{while}\ b\ \mathbf{do}\ c\triangleright\sigma)\Downarrow\sigma}
\]

\[
\frac{(b\triangleright\sigma)\Downarrow\mathrm{tt}
\quad(c\triangleright\sigma)\Downarrow\sigma'
\quad(\mathbf{while}\ b\ \mathbf{do}\ c\triangleright\sigma')\Downarrow\sigma''}
{(\mathbf{while}\ b\ \mathbf{do}\ c\triangleright\sigma)\Downarrow\sigma''}.
\]

**Condition.** A derivation is finite. Divergence means there is no final-state derivation, not that there is a derivation returning “diverge”.

**Example.** \(\Omega=\mathbf{while}\ \mathrm{tt}\ \mathbf{do}\ \mathbf{noop}\) diverges (Definition 5.1 and E5.1, p. 45).

**Determinism.** Lemma 5.2, p. 46, states that two terminating derivations from the same configuration yield the same result. Prove it by induction on one derivation and inspection of the other derivation's last rule.

**Small-step contrast.** Problem 4.1, p. 41, uses configurations \((c,\sigma)\), one-step transitions and their reflexive-transitive closure. Sequencing propagates a step of the first command and continues with the second after the first has finished. A big-step derivation can be expanded into finitely many small steps; divergence admits no final-state big step.

## Denotational semantics

**Types.** \(\llbracket a\rrbracket:\Sigma\to\mathbb Z\), \(\llbracket b\rrbracket:\Sigma\to\mathbb B\), \(\llbracket c\rrbracket:\Sigma\to\Sigma_\bot\). Write \(\eta_\Sigma\) for the injection, and \(h^\sharp:\Sigma_\bot\to\Sigma_\bot\) for strict extension of \(h:\Sigma\to\Sigma_\bot\).

**Laws.**

\[
\begin{aligned}
\llbracket\mathbf{noop}\rrbracket&=\eta_\Sigma,\\
\llbracket x:=a\rrbracket(\sigma)&=\eta_\Sigma(\sigma[x\mapsto\llbracket a\rrbracket(\sigma)]),\\
\llbracket c_1;c_2\rrbracket&=\llbracket c_2\rrbracket^\sharp\circ\llbracket c_1\rrbracket.
\end{aligned}
\]

For a while-loop, define the continuous functional

\[
\Phi(w)(\sigma)=
\begin{cases}
\eta_\Sigma(\sigma)&\llbracket b\rrbracket(\sigma)=\mathrm{ff},\\
w^\sharp(\llbracket c\rrbracket(\sigma))&\llbracket b\rrbracket(\sigma)=\mathrm{tt}.
\end{cases}
\]

Then \(\llbracket\mathbf{while}\ b\ \mathbf{do}\ c\rrbracket=\mu\Phi\). Conditionals choose the denotation of the selected branch at the same state.

**Exam Answer.** “The denotation of a while-loop is the least fixed point of its one-step unfolding functional on \([\Sigma,\Sigma_\bot]\).”

## Context semantics

The classifying category has arithmetic, Boolean and command objects, same-sort contexts as morphisms, and substitution as composition. The semantic objects are \([\Sigma,\mathbb Z]\), \([\Sigma,\mathbb B]\), and \([\Sigma,\Sigma_\bot]\).

A command context denotes a map **between state-transformer spaces**, not merely a map \(\Sigma_\bot\to\Sigma_\bot\). [The equivalence theorem](../theorems/semantics.md) connects this semantics to execution.
