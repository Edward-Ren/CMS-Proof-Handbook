# Official example exam topics

*Source: the teacher's local “Example Exam Question.html”. It describes oral-exam examples; the same definition-and-application format is useful for written revision. The prompts below are summaries, not substituted “original questions”.*

## Adjunctions

**Prompt.** Give an equivalent definition and find a right adjoint to \(i:\mathbb Z\to\mathbb R\).

**Answer route.** State the [natural Hom-set definition](../concepts/adjunctions.md), then prove monotonicity of floor and \(n\leq x\iff n\leq\lfloor x\rfloor\). Explain why this yields a natural correspondence between empty or singleton Hom-sets.

[Construction and verification](../examples/adjoints.md#inclusion-of-integers-into-reals)

## Fixed points

**Prompt.** State Kleene's theorem with a proof summary and apply it to the partial-integer-function functional.

**Answer route.** State all hypotheses, form the iterates from bottom, prove fixedness by continuity and leastness by induction. For the concrete functional, include the strict interpretation of addition and calculate the pointwise supremum.

[Theorem](../theorems/fixed-points.md) · [Calculation](../examples/iteration.md)

## Extension systems

**Prompt.** State the definition and give an extension system for inhabited powersets.

**Answer route.** Name the endofunctor, natural unit and natural extension operation; write all three laws. Use singleton insertion and union, and verify nonemptiness, unit naturality, extension naturality and the laws.

[Complete compact answer](../lecture12/extensions.md)

The original HTML has a malformed set-builder expression using adjacent braces. Its explanatory sentence specifies all nonempty subsets; the card uses that meaning, not finite subsets.

## Operational semantics

**Prompt.** Give the call-by-value big-step application rule, then extend the language with a function constant \(\mathrm{exp}\), including typing and evaluation rules.

**Answer route.** Reproduce the [three-premise call-by-value rule](../concepts/lambda.md#values-and-evaluation-strategies). A primitive constant must have a specified function type, be admitted as a value, and have an application evaluation rule.

**Source limitation.** The supplied question does not specify the numeric type or which exponential operation \(\mathrm{exp}\) denotes. Neither the local scan nor the textbook resolves that choice. Do not silently give it type \(\mathbf N\to\mathbf N\) while interpreting it as the real function \(e^x\). The exact primitive rule remains dependent on the lecturer's intended operation.
