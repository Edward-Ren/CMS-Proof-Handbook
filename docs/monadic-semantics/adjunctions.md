# Adjunctions Induce Extension Systems

<p class="exercise-meta">Theorem 12.2 · Lecture 12, handwritten page 2</p>

## Motivation

Chapter 10's universal mapping property extends a map uniquely along the
unit of an adjunction. Applying the right adjoint to that extension gives
the operation needed to sequence effects.

## Definition / Theorem Statement

**Theorem 12.2.** An adjunction

\[
F:\mathcal C\rightleftarrows\mathcal D:G,\qquad F\dashv G,
\]

with unit \(\eta:\operatorname{Id}_{\mathcal C}\Rightarrow GF\)
induces an extension system \((M,\eta,(-)^M)\), where

\[
M=GF,\qquad f^M_{A,B}=G(f^\sharp).
\]

Here \(f^\sharp:FA\to FB\) is the transpose of \(f:A\to GFB\),
characterised uniquely by

\[
G(f^\sharp)\circ\eta_A=f.
\]

## Notation and Types

| Expression | Type |
|---|---|
| \(f\) | \(A\to MB=GFB\) in \(\mathcal C\) |
| \(f^\sharp\) | \(FA\to FB\) in \(\mathcal D\) |
| \(G(f^\sharp)=f^M\) | \(MA=GFA\to MB=GFB\) in \(\mathcal C\) |
| \(\eta_A\) | \(A\to MA\) in \(\mathcal C\) |

The superscript \(\sharp\) refers to the adjunction transpose; the superscript
\(M\) refers to extension in \(\mathcal C\). The [Chapter 10 theory page](../adjunctions/chapter10.md)
proves the equivalence of the reflection and natural hom-set formulations.

## Proof Sketch

The reflection equation is (E1). The identity on \(FA\) is the transpose
of \(\eta_A\), giving (E2). The composite \(g^\sharp\circ f^\sharp\)
satisfies the transpose equation for \(g^M\circ f\); uniqueness gives (E3).
The same equation, together with naturality of the unit, proves extension
naturality in both variables.

## Complete Formal Proof

??? proof "Theorem 12.2 (expanded from the scan)"

    The composite \(M=GF\) is an endofunctor by functoriality of \(F,G\),
    and \(\eta\) is already a natural transformation. Each transpose
    is uniquely defined by the adjunction, so \(f\mapsto G(f^\sharp)\)
    is a well-defined map of the required hom-sets.

    **First law.** By the reflection property,
    \(f^M\circ\eta_A=G(f^\sharp)\circ\eta_A=f\).

    **Second law.** Identity preservation gives

    \[
    G(\operatorname{id}_{FA})\circ\eta_A
      =\operatorname{id}_{MA}\circ\eta_A=\eta_A.
    \]

    Uniqueness of transpose implies
    \((\eta_A)^\sharp=\operatorname{id}_{FA}\).
    Consequently
    \((\eta_A)^M=G(\operatorname{id}_{FA})=\operatorname{id}_{MA}\).

    **Third law.** For \(g:B\to MC\), the map
    \(g^\sharp\circ f^\sharp:FA\to FC\) satisfies

    \[
    \begin{aligned}
    G(g^\sharp\circ f^\sharp)\circ\eta_A
       &=G(g^\sharp)\circ G(f^\sharp)\circ\eta_A\\
       &=G(g^\sharp)\circ f\\
       &=g^M\circ f.
    \end{aligned}
    \]

    These equalities use functoriality, associativity, and the reflection
    equation for \(f\). Uniqueness gives
    \((g^M\circ f)^\sharp=g^\sharp\circ f^\sharp\).
    Applying \(G\) and its composition law yields

    \[
    (g^M\circ f)^M
       =G(g^\sharp\circ f^\sharp)
       =g^M\circ f^M.
    \]

    **Naturality of extension.** Take \(a:A'\to A\) and \(b:B\to B'\).
    Put \(h=Mb\circ f\circ a:A'\to MB'\).
    The proposed transpose \(Fb\circ f^\sharp\circ Fa:FA'\to FB'\)
    satisfies

    \[
    \begin{aligned}
    G(Fb\circ f^\sharp\circ Fa)\circ\eta_{A'}
       &=Mb\circ G(f^\sharp)\circ Ma\circ\eta_{A'}\\
       &=Mb\circ G(f^\sharp)\circ\eta_A\circ a\\
       &=Mb\circ f\circ a=h.
    \end{aligned}
    \]

    The second equality is naturality of \(\eta\) at \(a\).
    Uniqueness implies \(h^\sharp=Fb\circ f^\sharp\circ Fa\), hence

    \[
    (Mb\circ f\circ a)^M=Mb\circ f^M\circ Ma.
    \]

    This proves naturality in both arguments and completes the theorem.

### The two examples in the lecture

For exceptions, \(E:\mathbf{Set}\to\mathbf{Set}_{\bullet}\) adds a fresh
basepoint, and \(U:\mathbf{Set}_{\bullet}\to\mathbf{Set}\) forgets it.
Morphisms in \(\mathbf{Set}_{\bullet}\) preserve the basepoint.
The adjunction \(E\dashv U\) gives

\[
\mathbb E=(UE,\eta^E,(-)^{\mathbb E}),\qquad
\mathbb EX=X+\{\mathrm{err}\}.
\]

For \(f:X\to\mathbb EY\), its extension sends \(\mathrm{err}\) to
\(\mathrm{err}\) and sends an injected \(x\) to \(f(x)\).
This is the based-set construction of textbook Lemma 2.9, printed
pp. 18–19, v0.13.16.

For divergence, the scan writes

\[
\mathbb B=(U_s\operatorname{Flat},\eta^\bot,(-)^{\mathbb B})
\quad\text{on }\omega\mathbf{CPO}.
\]

Here \(\operatorname{Flat}:\omega\mathbf{CPO}\to\omega\mathbf{CPO}_s\)
denotes **lifting**: \(P_\bot\) adjoins a fresh least element while retaining
the order of \(P\). The inclusion \(U_s:\omega\mathbf{CPO}_s\to\omega\mathbf{CPO}\)
forgets the requirement that maps be strict. Its adjunction is stated
with these types in textbook Corollary 10.2, printed p. 98, v0.13.16.
For \(f:P\to Q_\bot\),

\[
f^{\mathbb B}(\bot)=\bot,\qquad
f^{\mathbb B}(\eta^\bot_P(x))=f(x).
\]

The unique strict continuous extension establishes the reflection property;
its continuity is proved on the [strong-extension page](strong-extension.md).
The set-based flat construction in textbook Theorem 8.5 is its discrete case.

## Common Mistakes

- For \(f:A\to GFB\), its transpose lands in \(FB\), not \(B\).
- Transpose uniqueness is used in \(\mathcal D\); it does not assert that \(G\) is faithful.
- Lifting an ordered domain preserves its existing order. It does not replace that order by a discrete one.
- \(\omega\mathbf{CPO}_s\) requires strict continuous maps; \(\omega\mathbf{CPO}_{\bot}\) allows all continuous maps between based objects.
