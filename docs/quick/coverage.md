# Course coverage inventory

Coverage means definitions, principal constructions, representative source examples and exam-relevant proof sketches. It does not mean reproducing every exercise solution or every further-reading reference.

**Verified edition: v0.13.16. Requested v0.16 is unavailable.** All fourteen chapters and both appendices of the available book, all four Lecture 12 scan pages and all four example-exam topics were reviewed before writing the cards.

## Textbook map

| Source and printed pages | Concepts covered | Revision pages |
|---|---|---|
| Ch. 1, 1–10 | Syntax, typing, reduction, big-step semantics, denotation, safety, environments | [Arithmetic](../concepts/arith.md), [Semantic theorems](../theorems/semantics.md) |
| Ch. 2, 11–22 | Extension properties, categories, generalised elements, isomorphisms, functors, graphs, monoids, powersets, distributions, Problem 2.3(b–e) | [Categories](../concepts/categories.md), [Examples](../examples/categories.md), [Probability](../foundations/probability.md), [Essential Problem 2.3](essential-problem-2-3.md) |
| Ch. 3, 23–32 | Context substitution, classifying category, functorial models, natural transformations, opposite category, Dirac, flattening, Problem 3.4(a–c) | [Functors](../concepts/functors.md), [Naturality](../examples/naturality.md), [Pushforwards](../examples/distributions.md), [Essential Problem 3.4](essential-problem-3-4.md) |
| Ch. 4, 33–44 | IMP, states, operational rules, factorial, small-step closure, stochastic sampling | [IMP](../concepts/imp.md), [Iteration](../examples/iteration.md), [Stochastic examples](../examples/stochastic.md) |
| Ch. 5, 45–56 | Divergence, determinism, orders, monotonicity, discrete/flat/pointwise order, bottom, subdistributions | [Domains](../concepts/domains.md), [Relations](../foundations/relations.md), [Subdistributions](../examples/distributions.md) |
| Ch. 6, 57–66 | Chains, bounds, suprema, pre-fixed points, continuity, Kleene, subdistribution chains | [Domains](../concepts/domains.md), [Fixed-point theorems](../theorems/fixed-points.md), [Iteration](../examples/iteration.md) |
| Ch. 7, 67–74 | IMP contexts, function spaces, discrete maps, products, expression semantics | [Products](../concepts/products.md), [IMP](../concepts/imp.md) |
| Ch. 8, 75–86 | Currying, diagonal suprema, joint continuity, strict extension, parameterised fixed points, loops, Kleene star | [Domain theorems](../theorems/fixed-points.md), [IMP](../concepts/imp.md), [Iteration](../examples/iteration.md) |
| Ch. 9, 87–96 | Context execution, functor categories, semantic agreement, observational equivalence, full abstraction | [Functors](../concepts/functors.md), [Semantic theorems](../theorems/semantics.md) |
| Ch. 10, 97–108 | Reflections, sizes, Hom-functor, Yoneda, horizontal composition, adjunction characterisations, Galois connections, CCC | [Adjunctions](../concepts/adjunctions.md), [Category theorems](../theorems/category-theory.md), [Products](../concepts/products.md) |
| Ch. 11, 109–122 | Higher-order syntax, substitution, values, recursion, evaluation strategies, arithmetic/encoding examples | [Lambda language](../concepts/lambda.md), [Recursion](../concepts/recursion.md) |
| Ch. 12, 123–132 | Contextual equivalence, congruence, quotients, full/faithful, equivalence, good semantics, partial maps | [Equivalence](../concepts/equivalence.md), [Semantic theorems](../theorems/semantics.md), [Partial maps](../examples/stochastic.md) |
| Ch. 13, 133–144 | Type/term interpretation, fix naturality, logical relations, inductiveness, fundamental property, adequacy, parallel or, recursion-free fragment | [Lambda model](../concepts/lambda-model.md), [Theorems](../theorems/semantics.md), [Source qualifications](source-notes.md) |
| Ch. 14, 145–146 | Essential surjectivity, weak equivalence, choice-dependent quasi-inverse | [Equivalence](../concepts/equivalence.md), [Category theorems](../theorems/category-theory.md) |
| Appendix A, 149–152 | Function spaces, countability, image/preimage, relations, extensionality, unique/arbitrary choice, Zorn | [Functions](../foundations/functions.md), [Relations](../foundations/relations.md) |
| Appendix B, 153 | Graphs, relations, categories, preorders and posets | [Relations](../foundations/relations.md), [Category examples](../examples/categories.md) |

## Lecture 12 map

| Scan page | Actual material | Revision page |
|---|---|---|
| 1 | Definition 12.1, extension laws, naturality, monad laws, equivalence exercise | [Extension systems](../lecture12/extensions.md), [Monads](../lecture12/monads.md) |
| 2 | Theorems 12.2–12.3, adjunction-induced extension, Kleisli adjunction, exception/Arith semantics | [Monads](../lecture12/monads.md), [Kleisli](../lecture12/kleisli.md) |
| 3 | Definitions 12.4/12.7, Theorems 12.5/12.8, Lemma 12.6, representation and strong extension | [Strength](../lecture12/strength.md), [Products](../concepts/products.md) |
| 4 | Four effects, Theorem 12.9, effect inclusions, naturality exercise, effectful arrow semantics | [Effects](../lecture12/effects.md) |

## Example exam map

- The first two questions from the Adjunctions, Fixed Points and Extension
  Systems groups, together with the first Operational Semantics question, are
  reproduced in [Essential Exam Questions](essential-exam-questions.md).
- Adjunction definition and integer inclusion: [adjoints](../examples/adjoints.md).
- Kleene theorem and the integer recurrence: [iteration](../examples/iteration.md).
- Extension-system definition and inhabited powerset: [extensions](../lecture12/extensions.md).
- Call-by-value application: [lambda rules](../concepts/lambda.md). The exponential-constant prompt has an unresolved specification, documented in the [exam topic map](exam.md).

## Scope and limitations

Long derivations and duplicate legacy exercise pages were replaced by cards and selected sketches. Further-reading discussions of game semantics, traced categories and alternative models are not expanded into unsupported course lessons. The later chapters' source inconsistencies are explicitly recorded; coverage does not certify their unresolved assertions.
