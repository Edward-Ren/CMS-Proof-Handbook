# Relations and orders

*Appendix A, pp. 149–151; Definition 5.3, p. 48; Appendix B, p. 153.*

## Binary relations

**Definition.** A relation between \(X\) and \(Y\) is a subset \(R\subseteq X\times Y\). Write \(xRy\) for \((x,y)\in R\).

**Conditions on a relation on \(X\).**

| Property | Condition |
|---|---|
| Reflexive | \(xRx\) for every \(x\) |
| Transitive | \(xRy\land yRz\Rightarrow xRz\) |
| Symmetric | \(xRy\Rightarrow yRx\) |
| Antisymmetric | \(xRy\land yRx\Rightarrow x=y\) |

An equivalence relation is reflexive, symmetric and transitive. Its equivalence class is \([x]=\{y\mid xRy\}\).

**Exam Answer.** “Antisymmetry permits both directions only between equal elements; it is different from symmetry.”

## Preorders, posets and monotone functions

**Definition.** A preorder is reflexive and transitive. A partial order is also antisymmetric. A poset is a set equipped with a partial order.

**Types and condition.** A monotone map \(f:(P,\leq_P)\to(Q,\leq_Q)\) satisfies

\[
x\leq_P y\ \Longrightarrow\ f(x)\leq_Q f(y).
\]

**Examples.** \((\mathcal P(X),\subseteq)\) and \((\mathbb N,\mid)\) are posets. Logical entailment is generally only a preorder. The discrete order is \(x\leq_{\mathrm{disc}}y\iff x=y\); every function out of a discrete poset is monotone.

**Exam Answer.** “A poset is a reflexive, transitive and antisymmetric relation. A monotone map preserves that relation.”

## Closure and quotient

**Construction.** The reflexive-transitive closure \(\operatorname{rt}(R)\) is the least preorder containing \(R\) (Problem 4.1, p. 41; Example 6.5, p. 60). On a preorder, define \(x\sim y\iff x\leq y\land y\leq x\). Its quotient becomes a poset with \([x]\leq[y]\iff x\leq y\) (Problem 10.1, p. 108).

**Structural distinction.** A directed graph allows multiple edges. A category adds identities and composition. A preorder, viewed as a category, has at most one morphism between each pair of objects. Antisymmetry makes it a poset.

**Choice theorem.** Zorn's lemma (Lemma A.2, p. 151) assumes every totally ordered subset has an upper bound and concludes that a maximal element exists, under AC. These chains are not restricted to countable ascending sequences.
