# Stochastic IMP and partial maps

*Problems 4.1–4.2, pp. 41–43; Problem 8.1, pp. 84–85; Problem 12.1, p. 132.*

## Sampling semantics

**Setting.** Stochastic IMP adds \(\mathbf{flip}\ x\ p\), assigning \(1\) with probability \(p\) and \(0\) with probability \(1-p\).

**Types.** A sampling stream is \(s\in\{0,1\}^{\mathbb N}\). A weighted judgement

\[
(c\triangleright(\sigma,s))\Downarrow_w(\sigma',s')
\]

records the final state, unused stream and path weight. A flip consumes the stream's head; sequential composition multiplies weights.

**Example.** The two independent fair flips of Problem 4.2 assign mass \(1/4\) to each pair of bits. The dependent program in the same problem gives masses \(1/2,1/4,1/4\) to \((0,0),(1,0),(1,1)\).

**Exam Answer.** “A probabilistic execution records both a result and its probability; sequential path probabilities multiply.”

## Subdistribution sequencing

**Construction on sets.** For \(f:X\to SY\),

\[
f^\sharp:SX\to SY,\qquad
f^\sharp(\rho)(y)=\sum_x\rho(x)f(x)(y).
\]

Countable support follows from the countable union of the supports involved. Nonnegative summation gives total mass at most \(\sum_x\rho(x)\leq1\). Dirac insertion and this extension satisfy the three extension laws.

**Caution.** Problem 8.1 also proposes domain-theoretic stochastic semantics. The support-extension order of Problem 5.2 does not generally make this sequencing or pushforward monotone. Do not apply Kleene's theorem to it without resolving the [source issue](../quick/source-notes.md).

## Partial maps and based sets

**Setting.** A partial function \(f:X\rightharpoonup Y\) consists of \(\operatorname{dom}(f)\subseteq X\) and a function \(\operatorname{dom}(f)\to Y\).

**Category.** Objects are sets, identities are total identity functions, and

\[
\operatorname{dom}(g\circ f)
=\{x\in\operatorname{dom}(f)\mid f(x)\in\operatorname{dom}(g)\}.
\]

**Construction.** Adjoin a fresh basepoint to \(X,Y\). Extend \(f\) by sending undefined inputs and the new basepoint to the target basepoint. Conversely, restrict a based map to inputs whose output is not the basepoint.

**Verification.** Strict extensions preserve identities and composition. Adding and then removing a basepoint recovers the original data up to the canonical bijection, yielding \(\mathbf{Pfn}\simeq\mathbf{Set}_\bullet\).

**Exam Answer.** “A partial function can be represented as a total function that returns a designated basepoint when undefined.”
