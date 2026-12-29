# Orders, chains and continuity

*Definitions 5.6, 5.11, 6.1, 6.7 and 6.9; pp. 50, 52, 58, 60–62.*

## Bottom and pointwise order

**Definition.** A based poset has a least element \(\bot\): \(\bot\leq x\) for every \(x\). A strict map preserves bottom.

A least element is unique by antisymmetry. A minimal element has no strictly smaller element, but need not be comparable with every element. Greatest and maximal elements are the order-dual notions. The dual order is \(x\leq^{op}y\iff y\leq x\).

**Types.** For functions \(f,g:X\to P\),

\[
f\sqsubseteq g\iff \forall x\in X,\ f(x)\leq_P g(x).
\]

The bottom function is \(x\mapsto\bot_P\), not the element \(\bot_P\) itself.

**Example.** The flat order on \(X_\bot=\{\bot\}\sqcup X\) is \(u\leq_\bot v\iff u=\bot\text{ or }u=v\). Partial functions are ordered by extending where they are defined, without changing an existing value.

**Exam Answer.** “The pointwise order compares the outputs at every input. In a flat codomain, an existing defined output cannot increase to a different value.”

## Upper bound and supremum

**Definition.** \(u\) is an upper bound of \(S\subseteq P\) if \(s\leq u\) for all \(s\in S\). The supremum \(\bigvee S\) is the least such upper bound.

**Conditions.** Prove both: every element is below the candidate, and the candidate is below every upper bound. Antisymmetry gives uniqueness.

**Example.** In \((\mathcal P(X),\subseteq)\), \(\bigvee\mathcal U=\bigcup\mathcal U\). In a flat order, two distinct nonbottom elements have no common upper bound.

**Exam Answer.** “A supremum is a least upper bound; it need not belong to the subset.”

## Ascending chains and omega-CPOs

**Definition.** An \(\omega\)-chain is a monotone map \(c:\omega\to P\), equivalently \(c_n\leq c_{n+1}\) for all \(n\). An \(\omega\)CPO is a poset in which every such chain has a supremum.

**Examples.** Discrete chains are constant. Flat chains are eventually constant. Powerset chains have their union as supremum. These are all \(\omega\)CPOs; being an \(\omega\)CPO does not require a bottom.

**Exam Answer.** “A based \(\omega\)CPO has a least element and suprema of all ascending countable chains.”

## Continuous maps

**Definition.** A map \(f:P\to Q\) between \(\omega\)CPOs is continuous in the textbook's sense if it is monotone and preserves chain suprema:

\[
f\left(\bigvee_n c_n\right)=\bigvee_n f(c_n).
\]

**Notation.** \(\boldsymbol{\omega}\mathbf{CPO}\) uses continuous maps. Its based-object subcategory \(\boldsymbol{\omega}\mathbf{CPO}_\bot\) still admits nonstrict maps; \(\boldsymbol{\omega}\mathbf{CPO}_s\) requires strictness.

**Exam Answer.** “Continuity is monotonicity together with preservation of suprema of ascending \(\omega\)-chains. Monotonicity alone is insufficient.”
