# Extension Systems

<p class="exercise-meta">Definition 12.1 · Lecture 12, handwritten page 1</p>

## Motivation

An effectful map \(f:A\to FB\) accepts a pure input. Extension makes it
applicable after an earlier computation has produced an effectful input
in \(FA\). The laws ensure that inserting pure values and composing
computations behave consistently.

## Definition / Theorem Statement

Let \(\mathcal C\) be a locally small category. An **extension system** is
a triple \((F,\eta,(-)^F)\), where \(F:\mathcal C\to\mathcal C\) is a
functor, \(\eta:\operatorname{Id}_{\mathcal C}\Rightarrow F\) is a natural
transformation, and

\[
(-)^F_{A,B}:\mathcal C(A,FB)\longrightarrow\mathcal C(FA,FB)
\]

is a family of maps natural in \(A,B\), satisfying, for all objects
\(A,B,C\), \(f:A\to FB\), and \(g:B\to FC\),

\[
\begin{aligned}
f^F_{A,B}\circ\eta_A&=f, &&\text{(E1)}\\
(\eta_A)^F_{A,A}&=\operatorname{id}_{FA}, &&\text{(E2)}\\
(g^F_{B,C}\circ f)^F_{A,C}
&=g^F_{B,C}\circ f^F_{A,B}. &&\text{(E3)}
\end{aligned}
\]

Naturality of \(\eta\) says, for every \(h:A\to B\),

\[
Fh\circ\eta_A=\eta_B\circ h.
\]

Naturality of extension says, for \(a:A'\to A\), \(b:B\to B'\), and \(f:A\to FB\),

\[
\boxed{(Fb\circ f\circ a)^F_{A',B'}
       =Fb\circ f^F_{A,B}\circ Fa.}
\]

Both sides are morphisms \(FA'\to FB'\). Taking either \(a\) or \(b\)
to be an identity gives naturality in the other variable.

## Notation and Types

Local smallness means that each collection \(\mathcal C(A,B)\) of morphisms
with source \(A\) and target \(B\) is a set. The extension operator is a
function between these **external hom-sets**, not itself a morphism
\(A\to B\) in \(\mathcal C\).

| Expression | Domain | Codomain |
|---|---|---|
| \(f\) | \(A\) | \(FB\) |
| \(f^F_{A,B}\) | \(FA\) | \(FB\) |
| \(Ff\) | \(FA\) | \(FFB\) |
| \(\eta_A\) | \(A\) | \(FA\) |
| \(g^F_{B,C}\circ f\) | \(A\) | \(FC\) |
| \((g^F_{B,C}\circ f)^F_{A,C}\) | \(FA\) | \(FC\) |

In (E1), \(A\xrightarrow{\eta_A}FA\xrightarrow{f^F}FB\) gives the original
computation. In (E2), extending pure insertion leaves an effectful input
unchanged. In (E3), both sides have type \(FA\to FC\), expressing consistent
sequencing. Subscripts may be omitted when their objects are determined
by the displayed types.

## Proof Sketch

The teacher's hint relates the existing functor action to extension:
for an ordinary morphism \(h:A\to B\), extend \(\eta_B\circ h\).
Naturality in the first variable and (E2) identify the result with \(Fh\).

## Complete Formal Proof

??? proof "Functor action from extension (supplementary derivation)"

    Apply naturality of extension to \(\eta_B:B\to FB\) and
    \(h:A\to B\), with the target variable fixed. Then

    \[
    (\eta_B\circ h)^F_{A,B}
    =(\eta_B)^F_{B,B}\circ Fh
    =\operatorname{id}_{FB}\circ Fh
    =Fh.
    \]

    The first equality is contravariant naturality in the source;
    the second is (E2), and the last is the identity law.
    Both sides have type \(FA\to FB\).

## Common Mistakes

- The input to \((- )^F_{A,B}\) is a whole morphism \(f\), not an element of \(A\).
- Applying \(F\) to \(f:A\to FB\) adds another \(F\) to its codomain.
- The unit is a natural transformation; \(\eta_A\) is one of its components.
- Stating (E1)–(E3) alone omits the naturality requirements in Definition 12.1.
