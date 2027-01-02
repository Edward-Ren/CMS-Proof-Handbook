# Source versions and consistency notes

## Available sources

- Henning Basold, *Two-Voice Semantics*, **v0.13.16**, tag on the local PDF title page; base revision e23048a. All textbook citations here refer to this edition.
- Handwritten scan_lecture_12.pdf, four pages. Scan pages are numbered 1–4 here for reference; they are not textbook printed pages.
- Teacher's Example Exam Question.html, containing adjunction, fixed-point, extension-system and operational-semantics examples.

The first two questions in the Adjunctions, Fixed Points and Extension Systems
groups, and the first Operational Semantics question, are reproduced verbatim
on the [Essential Exam Questions](essential-exam-questions.md) page. The
adjunction, Kleene and operational-semantics notation was checked against the
textbook; the extension-system definition and laws were checked against
Lecture 12, Definition 12.1, scan p. 1.

Requested **v0.16 was not found** and has not been checked. The whole available textbook was read, including its appendices. For this PDF, main-text printed page \(p\) is PDF viewer page \(p+10\). Printed references were checked in the text, not copied from the stale symbol index.

Cards are condensed restatements and calculations, not quotations of original exercise questions. The PDF and scan remain private local inputs. The textbook credits Henning Basold and carries a CC BY-SA 4.0 notice; adapted mathematical summaries are identified here as such.

## Problem 2.3 scope

The original Problem 2.3 is on printed pp. 21–22. The Essential Exercises page
reproduces parts (b)–(e). Part (d) asks about four value sets, but this revision
proves only \(\mathbb R_{\geq0}\) and \(\mathbb R_{>0}\), the two cases in the
owner's stated assignment scope. The omitted \(\mathbb R\) and new-base-point
cases are not presented as proved here.

## Subdistribution order

Problem 5.2(d), pp. 54–55, orders subdistributions by support inclusion and unchanged positive values. That is the order used in this handbook.

**Suspected source error.** Part (f) asks for functoriality into based posets. Pushforward can merge an old support point and a newly added point into the same output fibre. Its already-positive probability then increases, violating the required equality on support. Thus the set functor need not be monotone for this order.

The stochastic-domain proposal in Problem 8.1, pp. 84–85, inherits the issue. No replacement order is silently substituted. Its claim of a Hom-set isomorphism for extension is also too strong: an extension operation is not generally a bijection. Lecture 12 supplies the correctly typed operation and its laws.

**Countability convention.** The chain proof for Problem 6.1 uses that a countable union of countable sets is countable. This is a conventional countable-choice assumption in the presented set-theoretic proof; the textbook's constructive discussion in Appendix A does not itself justify arbitrary such choices.

## Function versus product evaluation

**Label mismatch.** Page 117 calls the forthcoming semantics call-by-value. Figure 11.4 on p. 118 passes an unevaluated function argument, and Digression 11.13 on p. 119 explicitly calls that rule call-by-name and separately gives the call-by-value rule.

**Substantive consistency problem.** Figure 11.4 requires both components of a pair to evaluate before a projection can return. Section 13.1 instead interprets a pair as an ordinary pair in a product domain and a projection as the corresponding mathematical projection.

A direct check using the source's zero, pair and diverging term illustrates the conflict: \(\mathbf{fst}\langle0,\Omega_{\mathbf N}\rangle\) has no evaluation derivation under those strict pair rules, but its denotation under the printed product interpretation is \(\eta(0)\). This contradicts the unrestricted use of Lemma 13.5 for the printed language. The logical-relation and adequacy claims are therefore labelled as source statements requiring clarification, not certified results. No altered operational rule is presented as the original.

## Types and local transcription errors

The cards use well-typed formulas. These are editorial corrections to the indicated draft passages, not claims about another edition:

| Source | Printed issue | Typed reading used here |
|---|---|---|
| Lemma 6.2, p. 58 | Pushforward of chains has reversed displayed type | \(f_*:[\omega,P]\to[\omega,Q]\) for \(f:P\to Q\) |
| Theorem 7.5 proof, p. 69 | Leastness inequality is reversed | \(\sup c\sqsubseteq g\) for an upper bound \(g\) |
| Definition 7.3, p. 68 | Arithmetic object repeated in the object list | Arithmetic, Boolean and command objects, as in its diagram |
| Lemma 9.8(3), p. 93 | Command-hole parameter has Boolean codomain | \(f:\Sigma\to\Sigma_\bot\) |
| Theorem 10.9 proof, p. 103 | Composite labelled with target \(GA\) | \(Gg\circ\eta_A:A\to GB\) |
| Definition 11.5, p. 112 | Substitution application reverses contexts | \(\Delta\vdash t:A\) and \(\sigma:\Gamma\to\Delta\) give \(\Gamma\vdash t[\sigma]:A\) |
| Abstraction semantics, p. 135 | Domain and result type both labelled \(A\) | \(\llbracket t\rrbracket:D\Gamma\times\llbracket A\rrbracket\to\llbracket B\rrbracket\) |
| Lemma 13.10 successor case, p. 141 | Result numeral not incremented | \(\mathbf{succ}\ t[\sigma]\Downarrow n+1\) |

Corollary 10.2 uses Flat for adding bottom to an existing domain, while Theorem 8.5 starts from a set and builds a flat domain. The cards distinguish these constructions.

## Terminology qualifications

- Definition 6.4 uses the least **pre-fixed** point. Example 6.5's \(x\mapsto x^3\) on all reals has a smallest fixed point but no least pre-fixed point; it is not used as an instance of Kleene's theorem.
- Pages 95 and 138 assign different implication directions to “soundness” and “adequacy”. Cards state the direction rather than relying on the label alone.
- The recursion-free language symbol changes between p. 113 and Problem 13.1; cards specify the fragment explicitly.
- The exam's exponential constant lacks a specified numeric interpretation. Its exact typing and evaluation rule require clarification.

## Problem 3.4 scope

Problem 3.4 is printed on p. 31. The Essential Exercises page reproduces and
proves parts (a)–(c): Dirac naturality, distribution multiplication, and the
product distribution. The calculations use the finite-support definition from
Problem 2.3 and the preimage fibre notation used throughout the handbook.
