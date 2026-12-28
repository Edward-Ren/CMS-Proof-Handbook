# Kleisli Categories

<p class="exercise-meta">Theorem 12.3 and its exercise · Lecture 12, handwritten page 2</p>

## Motivation

The Kleisli category treats an effectful map \(A\to FB\) as a morphism
from \(A\) to \(B\). Extension provides its composition, so the category
laws express the laws of sequencing computations.

## Definition / Theorem Statement

**Theorem 12.3.** Let \((F,\eta,(-)^F)\) be an extension system on
\(\mathcal C\). There is a category \(\operatorname{Kl}(F)\), called
its Kleisli category, with an adjunction

\[
L:\mathcal C\rightleftarrows\operatorname{Kl}(F):R,\qquad L\dashv R,
\]

such that

\[
\lvert\operatorname{Kl}(F)\rvert=\lvert\mathcal C\rvert,\qquad
\operatorname{Kl}(F)(A,B)=\mathcal C(A,FB).
\]

Its identities and composition are

\[
\operatorname{id}^{\operatorname{Kl}}_A=\eta_A,\qquad
g\star f=g^F\circ f.
\]

Define \(LA=A\), \(Lf=\eta_B\circ f\) for \(f:A\to B\) in \(\mathcal C\);
define \(RA=FA\), \(Rf=f^F\) for \(f:A\to FB\) representing a Kleisli map.

### Original Question

> Exerc.: Prove 12.3.

## Notation and Types

| Kleisli expression | Underlying morphism in \(\mathcal C\) |
|---|---|
| \(f:A\to B\) | \(f:A\to FB\) |
| \(g:B\to C\) | \(g:B\to FC\) |
| \(g\star f:A\to C\) | \(g^F\circ f:A\to FC\) |
| \(Lf:A\to B\), for \(f:A\to B\) in \(\mathcal C\) | \(\eta_B\circ f:A\to FB\) |
| \(Rf:RA\to RB\) | \(f^F:FA\to FB\) |

The symbol \(\circ\) below always denotes composition in \(\mathcal C\);
\(\star\) denotes composition in \(\operatorname{Kl}(F)\).

## Proof Sketch

Check the category laws using (E1)–(E3). Prove the functor laws for \(L\)
with \((\eta_B\circ f)^F=Ff\), and those for \(R\) directly with
(E2)–(E3). The adjunction's hom-set bijection is the identity on
\(\mathcal C(A,FB)\); its naturality still needs verification because
Kleisli composition differs from composition in \(\mathcal C\).

## Complete Formal Proof

??? proof "Theorem 12.3 (supplementary derivation)"

    **Category structure.** For \(f:A\to FB\), \(g:B\to FC\),
    \(g^F:FB\to FC\) makes \(g^F\circ f:A\to FC\) a well-defined
    Kleisli map \(A\to C\). Identities have the required underlying
    type \(A\to FA\). The identity laws are

    \[
    \eta_B\star f=(\eta_B)^F\circ f=f,\qquad
    f\star\eta_A=f^F\circ\eta_A=f,
    \]

    by (E2), respectively (E1).
    For \(h:C\to FD\),

    \[
    \begin{aligned}
    (h\star g)\star f
       &=(h^F\circ g)^F\circ f\\
       &=(h^F\circ g^F)\circ f\\
       &=h^F\circ(g^F\circ f)
        =h\star(g\star f).
    \end{aligned}
    \]

    The second equality is (E3); the third is associativity in
    \(\mathcal C\). Thus \(\operatorname{Kl}(F)\) is a category.

    **The functor \(L\).** Its action has the required types, and
    \(L(\operatorname{id}_A)=\eta_A=\operatorname{id}^{\operatorname{Kl}}_A\).
    For ordinary morphisms \(f:A\to B\), \(g:B\to C\), the functor-action
    identity and unit naturality give

    \[
    \begin{aligned}
    Lg\star Lf
       &=(\eta_C\circ g)^F\circ\eta_B\circ f\\
       &=Fg\circ\eta_B\circ f\\
       &=\eta_C\circ g\circ f
        =L(g\circ f).
    \end{aligned}
    \]

    **The functor \(R\).** By (E2),
    \(R(\operatorname{id}^{\operatorname{Kl}}_A)
      =(\eta_A)^F=\operatorname{id}_{FA}=\operatorname{id}_{RA}\).
    By (E3),

    \[
    R(g\star f)=(g^F\circ f)^F=g^F\circ f^F=Rg\circ Rf.
    \]

    Moreover \(RLA=FA\) and \(R(Lf)=(\eta_B\circ f)^F=Ff\),
    so \(RL=F\).

    **Adjunction and naturality.** Define

    \[
    \rho_{A,B}:\operatorname{Kl}(F)(LA,B)
       \longrightarrow\mathcal C(A,RB),\qquad \rho_{A,B}(h)=h.
    \]

    Both sets are \(\mathcal C(A,FB)\), so this is a bijection with
    itself as inverse. Let \(a:A'\to A\) be in \(\mathcal C\),
    \(k:B\to B'\) in \(\operatorname{Kl}(F)\), and \(h:LA\to B\)
    in \(\operatorname{Kl}(F)\). The underlying morphism of \(k\)
    is \(k:B\to FB'\). By (E1) and associativity,

    \[
    \begin{aligned}
    \rho_{A',B'}(k\star h\star La)
       &=k^F\circ h^F\circ\eta_A\circ a\\
       &=k^F\circ h\circ a\\
       &=Rk\circ\rho_{A,B}(h)\circ a.
    \end{aligned}
    \]

    This is naturality in both variables. Therefore \(L\dashv R\);
    its unit is \(\eta\), since the identity Kleisli arrow on \(LA\)
    corresponds to \(\eta_A:A\to RLA\).

### Arith semantics

The scan reinterprets Arith semantics as a functor

\[
S:\mathcal C_{\mathrm{Arith}}\to\operatorname{Kl}(\mathbb E),
\qquad S(*)=\mathbb Q_{\ge0},
\qquad S(c)(a)=\mathcal E\llbracket c[a]\rrbracket.
\]

An expression context \(c\) denotes a function
\(\mathbb Q_{\ge0}\to\mathbb Q_{\ge0}+\{\mathrm{err}\}\).
The identity context returns its input through \(\eta\).
Substitution composes such functions using extension: an error remains an
error, and a successful result is passed to the next context. This is the
composition property referenced as Theorem 3.4 in the scan.

## Common Mistakes

- The Kleisli identity is \(\eta_A\), not the ordinary identity on \(A\).
- \(g\circ f\) is generally ill-typed; the composite is \(g^F\circ f\).
- An identity hom-set bijection still requires naturality with respect to the actual composition laws.
- \(R\) sends an object \(A\) to \(FA\), not to \(A\).
