# Lecture 12: Monadic Semantics for Effects

<p class="exercise-meta">Lecture 12, handwritten pages 1–4 · Definitions 12.1, 12.4, 12.7; Theorems 12.2, 12.3, 12.5, 12.8, 12.9; Lemma 12.6</p>

## Motivation

Arith computations can raise an exception when division has a zero divisor.
IMP computations can update memory or fail to terminate. The higher-order
language \(\lambda_{\mathcal E}\) also passes functions as values, so its
semantics must account for the effects of applying those functions.

A morphism \(A\to B\) describes a computation returning a value in \(B\).
To include the chosen effects, use \(A\to FB\), where \(F\) constructs an
object of effectful results. Given \(f:A\to FB\) and \(g:B\to FC\),
ordinary composition \(g\circ f\) is not typed: \(f\) returns an element
of \(FB\), whereas \(g\) takes an element of \(B\).
An extension \(g^F:FB\to FC\) makes \(g^F\circ f\) possible.

## Definition / Theorem Statement

An extension system provides a functor \(F\), a pure-result map \(\eta\),
and an extension operation satisfying unit and associativity laws.
It is equivalent to a monad. Adjunctions produce extension systems, and
every extension system defines a Kleisli category of effectful computations.
Cartesian closure and strong extension systems allow these operations to
act on higher-order values.

## Notation and Types

| Expression | Type and meaning |
|---|---|
| \(F\) | An endofunctor \(\mathcal C\to\mathcal C\) |
| \(\eta_A\) | \(A\to FA\), returning a pure value |
| \(f\) | \(A\to FB\), a computation on a pure input |
| \(f^F\) | \(FA\to FB\), the extended computation |
| \([A,B]\) | An internal hom-object, when \(\mathcal C\) is Cartesian closed |
| \(M_{\mathcal E}\) | The endofunctor for effects \(\mathcal E\subseteq\{\mathrm{Div},\mathrm{Mem}\}\) |

## Proof Sketch

The [official inhabited-powerset question](exam-inhabited-powerset.md) is the
exam starting point: construct singleton insertion and union, then verify
well-definedness, both naturality requirements, and all three extension laws.
The remaining pages develop the lecture's abstract constructions.

## Complete Formal Proof

The proofs are organised by the order of the four handwritten pages.

| Scan page | Topic and proof |
|---|---|
| 1 | [Extension systems and the functor-action identity](extension-systems.md) |
| 1 | [Monads and extension systems: both constructions and their inverses](monads.md) |
| 2 | [Adjunctions induce extension systems](adjunctions.md) |
| 2 | [Kleisli categories and their canonical adjunction](kleisli.md) |
| 3 | [Cartesian closure and the representation isomorphism](cartesian-closed.md) |
| 3 | [Strong extension systems and continuity of lifting](strong-extension.md) |
| 4 | [Effect combinations and naturality of effect inclusion](effect-monads.md) |
| 2, 4 | [Monadic semantics of higher-order languages](higher-order.md) |

### Source convention

Lecture numbers and page references refer to the four handwritten pages
of the locally available **scan_lecture_12.pdf**. They are not the numbering
of Chapter 12 in the textbook. Original exercises are transcribed from this
scan and the teacher's **Example Exam Question.html**.
Expanded proofs supplied here are labelled as supplementary derivations.
Background textbook references identify **Two-Voice Semantics v0.13.16**,
the local authoritative edition; they do not claim verification against v0.16.

## Common Mistakes

- \(Ff:FA\to FFB\) and \(f^F:FA\to FB\) have different codomains when \(f:A\to FB\).
- A bijection of hom-sets or an extension operation also needs the specified naturality.
- A based \(\omega\)CPO has a least element. Its continuous maps need not preserve that element unless strictness is required.
- A value of function type is an internalised effectful map; its effect is incurred on application.
