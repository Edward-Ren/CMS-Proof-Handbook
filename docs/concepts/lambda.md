# Higher-order language and evaluation

*Definitions 11.1, 11.3, 11.5, 11.11–11.12; pp. 110–118; Digression 11.13, p. 119.*

## Types, contexts and terms

**Definition.**

\[
A::=\mathbf N\mid A\times A\mid A\to A.
\]

Products bind more tightly than arrows; arrows associate to the right. A context \(\Gamma=x_1:A_1,\ldots,x_n:A_n\) lists distinct variables. \(\Gamma\vdash t:A\) is a typing judgement; a closed term has empty context.

**Rules.**

\[
\frac{\Gamma,x:A\vdash t:B}{\Gamma\vdash\lambda x.t:A\to B}
\qquad
\frac{\Gamma\vdash t:A\to B\quad\Gamma\vdash s:A}{\Gamma\vdash ts:B}
\qquad
\frac{\Gamma,x:A\vdash t:A}{\Gamma\vdash\mathbf{fix}\ x.t:A}.
\]

Terms also include \(0,\mathbf{succ},\mathbf{pred},\mathbf{if0}\), pairs and projections.

**Example.** \(\lambda x.\mathbf{succ}(\mathbf{succ}\ x):\mathbf N\to\mathbf N\) adds two (p. 109). \(\Omega_A=\mathbf{fix}\ x.x\) diverges at every type (Example 11.10).

**Exam Answer.** “Higher-order programs accept or return functions. The recursion rule permits fixed points at any type.”

## Substitution

**Types.** A substitution \(\sigma:\Gamma\to\Delta\) assigns a \(\Gamma\)-term to each variable in \(\Delta\). Thus \(\Delta\vdash t:A\) gives \(\Gamma\vdash t[\sigma]:A\). Bound variables are renamed to avoid capture.

**Laws.**

\[
t[\operatorname{id}]=t,\qquad
t[\tau][\sigma]=t[\tau\circ\sigma],\qquad
(\tau\circ\sigma)_x=\tau_x[\sigma].
\]

These make contexts and substitutions a category \(\mathcal C_{\lambda_Y}\) (Definition 12.1, p. 123). Context concatenation gives products; the empty context is terminal.

**Exam Answer.** “A substitution supplies terms for the variables of its codomain context, so applying it moves a term back to its domain context.”

## Values and evaluation strategies

**Definition.** Closed values are numerals, lambda-abstractions and pairs of values. The judgement \(t\Downarrow_A v\) records evaluation to a value.

**Textbook function rule: call-by-name.**

\[
\frac{t\Downarrow_{A\to B}\lambda x.t'\quad t'[s]\Downarrow_B v}
{ts\Downarrow_B v}.
\]

**Exam function rule: call-by-value.**

\[
\frac{t\Downarrow_{A\to B}\lambda x.t'
\quad s\Downarrow_A u
\quad t'[u]\Downarrow_B v}
{ts\Downarrow_B v}.
\]

**Example.** \((\lambda y.\lambda x.y)\Omega_{\mathbf N}\) evaluates to \(\lambda x.\Omega_{\mathbf N}\) under call-by-name, but diverges under call-by-value (Digression 11.13).

**Exam Answer.** “Call-by-value evaluates the argument before substitution. Call-by-name substitutes the unevaluated argument.”

The textbook's p. 117 introductory label says call-by-value, but its rule and p. 119 explicitly use call-by-name for functions. Products in Figure 11.4 evaluate both components. See [the source consistency note](../quick/source-notes.md).

## Recursion and small steps

**Rule.**

\[
\frac{t[\mathbf{fix}\ x.t]\Downarrow_A v}
{\mathbf{fix}\ x.t\Downarrow_A v}.
\]

Evaluation contexts (Problem 11.2, p. 122) specify where a small step may occur; they do not evaluate under lambda-abstraction. They differ from arbitrary observing contexts, which may bind variables.

**Example.** The recursive arithmetic of Example 11.7 implements addition and truncated subtraction. Example 11.15 derives \(1\mathbin{\dot-}2\Downarrow_{\mathbf N}0\).
