# Chapter 10: Adjunctions

<small>Henning Basold, <em>Two-Voice Semantics</em> v0.13.16 · Definitions 10.1 and 10.8, Theorem 10.9 · printed pp. 97, 102–104</small>

This page follows the definitions and proof order in Chapter 10 of the local
textbook. The formal statements and proofs are in English; short Chinese notes
are included only where a type distinction is easy to confuse.

## 1. Reflection and Adjunction

### Motivation

Universal mapping properties repeatedly construct an object together with a
canonical map into it. Adjunctions package this pattern across two categories:
the canonical map gives a universal way to translate every morphism of the
required type. Thus an adjunction is a functorial form of a universal mapping
property.

The textbook first introduces adjunctions through reflections. A reflection is
the universal property for one object \(A\). An adjunction is a compatible
family of such reflections, one for every object of a category.

### Definition / Theorem Statement: Definition 10.1

Let \(G:\mathcal D\to\mathcal C\) be a functor and \(A\in\lvert\mathcal C\rvert\). A
reflection of \(A\) along \(G\) is a pair \((R,i)\), with
\(R\in\lvert\mathcal D\rvert\) and \(i:A\to GR\), such that for every
\(B\in\lvert\mathcal D\rvert\) and every \(f:A\to GB\), there is a unique morphism
\(f^\sharp:R\to B\) in \(\mathcal D\) satisfying

\[
Gf^\sharp\circ i=f.
\]

A functor \(F:\mathcal C\to\mathcal D\) is left adjoint to \(G\) if there is a
natural transformation

\[
\eta:\operatorname{Id}_{\mathcal C}\Rightarrow G\circ F
\]

such that \((FA,\eta_A)\) is a reflection of \(A\) along \(G\) for every
\(A\in\lvert\mathcal C\rvert\). We write \(F\dashv G\), call \(F\) the left adjoint and
\(G\) the right adjoint.

### Notation and Types

The types in the reflection equation are:

| Symbol | Type | Meaning |
|---|---|---|
| \(G\) | \(G:\mathcal D\to\mathcal C\) | A functor sending objects and morphisms of \(\mathcal D\) to \(\mathcal C\). |
| \(A\) | \(A\in\lvert\mathcal C\rvert\) | The object being reflected. |
| \(R\) | \(R\in\lvert\mathcal D\rvert\) | The reflecting object. |
| \(i\) | \(i:A\to GR\) | The canonical morphism into the image of \(R\). |
| \(B\) | \(B\in\lvert\mathcal D\rvert\) | An arbitrary target object. |
| \(f\) | \(f:A\to GB\) | An arbitrary morphism to the image of \(B\). |
| \(f^\sharp\) | \(f^\sharp:R\to B\) | The unique lifted morphism in \(\mathcal D\). |
| \(Gf^\sharp\) | \(Gf^\sharp:GR\to GB\) | The image of \(f^\sharp\) under \(G\). |

Therefore \(Gf^\sharp\circ i\) is well typed:

\[
A\xrightarrow{i}GR\xrightarrow{Gf^\sharp}GB,
\]

so \(Gf^\sharp\circ i:A\to GB\), which can equal \(f\). The symbol
\(f^\sharp\) is a universal lift, not an inverse function.

“Existence” means that a suitable \(f^\sharp\) exists for every admissible
\(f\). “Uniqueness” means that any two morphisms \(u,v:R\to B\) satisfying
\(Gu\circ i=f=Gv\circ i\) are equal.

!!! note "类型直觉"
    Reflection is local data for one \(A\) and one functor \(G\). An adjunction
    also supplies a functor \(F\) and a natural family of reflections
    \((FA,\eta_A)\) for all \(A\). Naturality is the compatibility between
    these reflections.

### Proof Sketch

For an adjunction \(F\dashv G\), use \(R=FA\) and \(i=\eta_A\). Given
\(f:A\to GB\), the reflection property supplies the unique
\(f^\sharp:FA\to B\) with \(Gf^\sharp\circ\eta_A=f\). Conversely, a family of
such reflections that is natural in \(A\) determines the left adjoint and its
unit.

### Complete Formal Proof: The Discrete Poset Reflection

???+ proof "Discrete poset reflection"

    Let \(\mathbf{Set}\) have sets as objects and functions as morphisms. Let
    \(\mathbf{Pos}\) have posets as objects and monotone functions as morphisms.
    A function \(h:P\to Q\) is monotone when
    \(x\le_P x'\Rightarrow h(x)\le_Q h(x')\).

    Define the discrete-poset functor

    \[
    \operatorname{Disc}:\mathbf{Set}\to\mathbf{Pos}
    \]

    by letting \(\operatorname{Disc}(X)\) have carrier \(X\) and order
    \(x\le x'\) exactly when \(x=x'\). On a function \(u:X\to Y\), define
    \(\operatorname{Disc}(u)\) to be the same underlying function \(u\). It is
    monotone because \(x\le x'\) in the discrete order implies \(x=x'\), hence
    \(u(x)=u(x')\).

    Define the forgetful functor

    \[
    U:\mathbf{Pos}\to\mathbf{Set}
    \]

    by forgetting the order of a poset and taking the same underlying function on
    morphisms.

    Fix \(X\in\lvert\mathbf{Set}\rvert\) and \(P\in\lvert\mathbf{Pos}\rvert\). Set

    \[
    R=\operatorname{Disc}(X),\qquad
    i=\operatorname{id}_X:X\to U(\operatorname{Disc}(X))=X.
    \]

    Take any function \(f:X\to UP\). Regard the same function as

    \[
    f^\sharp:\operatorname{Disc}(X)\to P.
    \]

    This is monotone: if \(x\le_{\operatorname{Disc}(X)}x'\), then \(x=x'\), so
    \(f^\sharp(x)=f^\sharp(x')\), and therefore \(f^\sharp(x)\le_P f^\sharp(x')\) by
    reflexivity of \(\le_P\). The defining equation is

    \[
    Uf^\sharp\circ i=Uf^\sharp\circ\operatorname{id}_X=f.
    \]

    If \(g:\operatorname{Disc}(X)\to P\) also satisfies
    \(Ug\circ i=f\), then \(Ug=f\), because \(i=\operatorname{id}_X\). A monotone
    map is determined by its underlying function, so \(g=f^\sharp\). Hence the
    lift exists and is unique, and \((\operatorname{Disc}(X),i)\) is a reflection
    of \(X\) along \(U\).

    The same construction gives the hom-set correspondence

    \[
    \mathbf{Pos}(\operatorname{Disc}(X),P)\cong\mathbf{Set}(X,UP),
    \]

    which is the identity correspondence on underlying functions. It is natural
    in \(X\) and \(P\), so

    \[
    \operatorname{Disc}\dashv U.
    \]

    The v0.13.16 textbook states the corresponding formal corollary for
    \(\operatorname{Disc}:\mathbf{Set}\to\boldsymbol{\omega}\mathbf{CPO}\) on printed
    p. 98 and gives the \(\mathbf{Pos}\) equality above as Example 10.11 on printed
    p. 105. The proof here is the requested discrete-poset specialization.

### Key Takeaways

- A reflection represents every map \(A\to GB\) uniquely as \(Gf^\sharp\circ i\).
- An adjunction is a natural family of reflections.
- In the discrete-poset example, every function out of a discrete poset is
  monotone, so the hom-set correspondence is equality of underlying functions.

### Common Mistakes

- Writing \(f^\sharp\) as though it were \(f^{-1}\). It is a morphism supplied
  by a universal property.
- Omitting \(G\) from \(Gf^\sharp\), which changes the codomain and makes the
  composition ill typed.
- Forgetting that the \(\mathbf{Pos}\) morphisms are monotone functions.

## 2. Unit, Counit and Triangle Identities

### Motivation

The unit records the universal map \(A\to GFA\) for each object \(A\) of
\(\mathcal C\). The counit records the corresponding canonical map
\(FGB\to B\) for each object \(B\) of \(\mathcal D\). The triangle identities
state that these two canonical maps cancel in the two possible ways.

### Definition / Theorem Statement: Definition 10.8

Let \(F:\mathcal C\to\mathcal D\) and \(G:\mathcal D\to\mathcal C\) be
functors. A pair of natural transformations

\[
\eta:\operatorname{Id}_{\mathcal C}\Rightarrow G\circ F,\qquad
\varepsilon:F\circ G\Rightarrow\operatorname{Id}_{\mathcal D}
\]

is a unit-counit pair when the two triangle identities hold:

\[
\varepsilon_{FA}\circ F\eta_A=\operatorname{id}_{FA}\qquad(A\in\lvert\mathcal C\rvert),
\]

\[
G\varepsilon_B\circ\eta_{GB}=\operatorname{id}_{GB}\qquad(B\in\lvert\mathcal D\rvert).
\]

### Notation and Types

For \(A\in\lvert\mathcal C\rvert\) and \(B\in\lvert\mathcal D\rvert\), the components have types

\[
\eta_A:A\to GFA,\qquad \varepsilon_B:FGB\to B.
\]

The first triangle is well typed because

\[
FA\xrightarrow{F\eta_A}FGFA\xrightarrow{\varepsilon_{FA}}FA.
\]

The second is well typed because

\[
GB\xrightarrow{\eta_{GB}}GFGB\xrightarrow{G\varepsilon_B}GB.
\]

Here \(\eta\) and \(\varepsilon\) are natural transformations, while
\(\eta_A\) and \(\varepsilon_B\) are their individual components. In Chinese:
\(\eta\) 是整族自然变换，\(\eta_A\) 是在对象 \(A\) 上的一个 morphism。

### Proof Sketch

The first triangle says that applying \(F\) to the unit and then using the
counit returns \(FA\). The second says that using the unit and then applying
\(G\) to the counit returns \(GB\). These identities are exactly what is
needed to recover the universal lift from a unit-counit pair and to prove that
the two hom-set translations are inverse.

### Complete Formal Type Check

Since \(\eta:\operatorname{Id}_{\mathcal C}\Rightarrow GF\), its component is
\(\eta_A:A\to GFA\). Applying \(F\) gives

\[
F\eta_A:FA\to F(GFA)=FGFA.
\]

Since \(\varepsilon:FG\Rightarrow\operatorname{Id}_{\mathcal D}\), its
component at \(FA\) is

\[
\varepsilon_{FA}:FGFA\to FA.
\]

Thus \(\varepsilon_{FA}\circ F\eta_A:FA\to FA\), and the first triangle
requires this endomorphism to be \(\operatorname{id}_{FA}\).

Similarly,

\[
\eta_{GB}:GB\to GFGB,\qquad
G\varepsilon_B:GFGB\to GB,
\]

so \(G\varepsilon_B\circ\eta_{GB}:GB\to GB\), and the second triangle
requires it to be \(\operatorname{id}_{GB}\).

### Key Takeaways

- \(\eta_A\) has type \(A\to GFA\), while \(\varepsilon_B\) has type
  \(FGB\to B\).
- Each triangle is an equality between endomorphisms of \(FA\) or \(GB\).
- The component indices determine which object is inserted into a natural
  transformation.

### Common Mistakes

- Writing \(\eta_{FA}\) instead of \(\eta_A\). The unit is indexed by objects
  of \(\mathcal C\), whereas \(FA\) is an object of \(\mathcal D\).
- Writing \(\varepsilon_B:FGB\to GB\). Its codomain is \(B\), because
  \(\varepsilon\) targets \(\operatorname{Id}_{\mathcal D}\).
- Omitting the functor \(F\) or \(G\) when whiskering a component.

## 3. Theorem 10.9: Characterisations of Adjunctions

### Definition / Theorem Statement: Theorem 10.9

Let \(\mathcal C\) and \(\mathcal D\) be locally small categories, and let
\(F:\mathcal C\to\mathcal D\) and \(G:\mathcal D\to\mathcal C\) be functors. The
following are equivalent:

1. \(F\) is left adjoint to \(G\).
2. There is a unit-counit pair for \(F\) and \(G\).
3. There is a natural isomorphism
   \(\rho:\mathcal D(F-,+)\Rightarrow\mathcal C(-,G+)\). Equivalently, there
   are bijections

   \[
   \rho_{A,B}:\mathcal D(FA,B)\xrightarrow{\cong}\mathcal C(A,GB)
   \]

   natural in \(A\) and \(B\), meaning that for all
\(f:A'\to A\), \(g:B\to B'\), and \(h:FA\to B\),

   \[
   Gg\circ\rho_{A,B}(h)\circ f
   =\rho_{A',B'}(g\circ h\circ Ff).
   \]

The proof is given in the textbook order

\[
1\Longrightarrow3\Longrightarrow2\Longrightarrow1.
\]

### Notation and Types

Local smallness ensures that \(\mathcal D(FA,B)\) and \(\mathcal C(A,GB)\)
are sets, so “isomorphism of hom-sets” means a bijection. The first variable
is contravariant: \(f:A'\to A\) is precomposition by \(f\). The second is
covariant: \(g:B\to B'\) is postcomposition by \(Gg\).

### Proof Sketch

From reflections, send \(h:FA\to B\) to \(Gh\circ\eta_A\); its inverse sends
\(k:A\to GB\) to the unique reflection lift \(k^\sharp\). From a natural
hom-set isomorphism, obtain \(\eta\) and \(\varepsilon\) by transporting
identity morphisms. The two triangle identities follow by naturality and the
fact that the transported identity is mapped back to an identity. Finally,
given \((\eta,\varepsilon)\), define the lift of \(f:A\to GB\) by
\(\varepsilon_B\circ Ff\), and use the triangles to prove existence and
uniqueness.

### Complete Formal Proof

???+ proof "Theorem 10.9 characterisations"

    #### \(1\Longrightarrow3\): reflections give a natural hom-set isomorphism

    Assume \(F\dashv G\). Thus there is a natural transformation
    \(\eta:\operatorname{Id}_{\mathcal C}\Rightarrow GF\) such that
    \((FA,\eta_A)\) reflects \(A\) along \(G\) for every \(A\).

    For \(h:FA\to B\), define

    \[
    \rho_{A,B}(h)=Gh\circ\eta_A:A\to GB.
    \]

    This is well typed because \(\eta_A:A\to GFA\) and
    \(Gh:GFA\to GB\).

    For \(k:A\to GB\), let \(k^\sharp:FA\to B\) be the unique reflection lift
    with \(Gk^\sharp\circ\eta_A=k\), and define

    \[
    \lambda_{A,B}(k)=k^\sharp.
    \]

    The reflection property gives

    \[
    \rho_{A,B}(\lambda_{A,B}(k))
    =Gk^\sharp\circ\eta_A=k,
    \]

    so \(\rho_{A,B}\circ\lambda_{A,B}=\operatorname{id}\). Conversely, for
    \(h:FA\to B\), the morphism \(h\) itself satisfies

    \[
    Gh\circ\eta_A=\rho_{A,B}(h).
    \]

    By uniqueness of the reflection lift,
    \(\lambda_{A,B}(\rho_{A,B}(h))=h\). Hence each \(\rho_{A,B}\) is a bijection
    with inverse \(\lambda_{A,B}\).

    It remains to prove naturality. Let \(f:A'\to A\), \(g:B\to B'\), and
    \(h:FA\to B\). Then, using functoriality, naturality of \(\eta\), and
    associativity,

    \[
    \begin{aligned}
    \rho_{A',B'}(g\circ h\circ Ff)
    &=G(g\circ h\circ Ff)\circ\eta_{A'}\\
    &=Gg\circ Gh\circ GFf\circ\eta_{A'}\\
    &=Gg\circ Gh\circ\eta_A\circ f\\
    &=Gg\circ\rho_{A,B}(h)\circ f.
    \end{aligned}
    \]

    Thus \(\rho\) is a natural isomorphism.

    #### \(3\Longrightarrow2\): a natural hom-set isomorphism gives a unit-counit pair

    Assume the natural isomorphism \(\rho\) in item 3, and write
    \(\lambda_{A,B}=\rho_{A,B}^{-1}\). Since \(\rho\) is a natural isomorphism,
    its inverse is natural as well; explicitly,

    \[
    \lambda_{A',B'}(Gg\circ k\circ f)
    =g\circ\lambda_{A,B}(k)\circ Ff
    \]

    for \(f:A'\to A\), \(g:B\to B'\), and \(k:A\to GB\). This follows by
    applying \(\rho_{A',B'}\) to both sides and using naturality and injectivity of
    \(\rho_{A',B'}\).

    Define

    \[
    \eta_A=\rho_{A,FA}(\operatorname{id}_{FA}):A\to GFA,
    \]

    and

    \[
    \varepsilon_B=\lambda_{GB,B}(\operatorname{id}_{GB}):FGB\to B.
    \]

    We first prove naturality of \(\eta\). For \(f:A\to A'\), naturality of
    \(\rho\) gives

    \[
    \begin{aligned}
    \eta_{A'}\circ f
    &=\rho_{A',FA'}(\operatorname{id}_{FA'})\circ f\\
    &=\rho_{A,FA'}(Ff)\\
    &=GFf\circ\rho_{A,FA}(\operatorname{id}_{FA})\\
    &=GFf\circ\eta_A.
    \end{aligned}
    \]

    The first equality is the definition of \(\eta_{A'}\); the middle equalities
    are naturality with identity morphisms and the identity laws. Hence
    \(\eta:\operatorname{Id}_{\mathcal C}\Rightarrow GF\) is natural.

    To prove naturality of \(\varepsilon\), let \(g:B\to B'\). By naturality of
    \(\lambda\), applied in the two ways shown below,

    \[
    \begin{aligned}
    g\circ\varepsilon_B
    &=g\circ\lambda_{GB,B}(\operatorname{id}_{GB})\\
    &=\lambda_{GB,B'}(Gg)\\
    &=\lambda_{GB',B'}(\operatorname{id}_{GB'})\circ FGg\\
    &=\varepsilon_{B'}\circ FGg.
    \end{aligned}
    \]

    Thus \(\varepsilon:FG\Rightarrow\operatorname{Id}_{\mathcal D}\) is natural.

    Now prove the first triangle. By naturality of \(\lambda\),

    \[
    \lambda_{A,FA}(\eta_A)
    =\lambda_{GFA,FA}(\operatorname{id}_{GFA})\circ F\eta_A
    =\varepsilon_{FA}\circ F\eta_A.
    \]

    On the other hand, \(\eta_A=\rho_{A,FA}(\operatorname{id}_{FA})\), so
    \(\lambda_{A,FA}(\eta_A)=\operatorname{id}_{FA}\). Therefore

    \[
    \varepsilon_{FA}\circ F\eta_A=\operatorname{id}_{FA}.
    \]

    For the second triangle, naturality of \(\rho\) gives

    \[
    \begin{aligned}
    G\varepsilon_B\circ\eta_{GB}
    &=G\varepsilon_B\circ\rho_{GB,FGB}(\operatorname{id}_{FGB})\\
    &=\rho_{GB,B}(\varepsilon_B)\\
    &=\operatorname{id}_{GB},
    \end{aligned}
    \]

    because \(\varepsilon_B=\lambda_{GB,B}(\operatorname{id}_{GB})\). Hence
    \((\eta,\varepsilon)\) is a unit-counit pair.

    #### \(2\Longrightarrow1\): a unit-counit pair gives reflections

    Assume a unit-counit pair

    \[
    \eta:\operatorname{Id}_{\mathcal C}\Rightarrow GF,\qquad
    \varepsilon:FG\Rightarrow\operatorname{Id}_{\mathcal D}
    \]

    satisfying both triangle identities. Fix \(A\in\lvert\mathcal C\rvert\). Given
    \(f:A\to GB\), define

    \[
    f^\sharp=\varepsilon_B\circ Ff:FA\to FGB\to B.
    \]

    This is a lift because naturality of \(\eta\) gives
    \(GFf\circ\eta_A=\eta_{GB}\circ f\). Hence

    \[
    \begin{aligned}
    Gf^\sharp\circ\eta_A
    &=G\varepsilon_B\circ GFf\circ\eta_A\\
    &=G\varepsilon_B\circ\eta_{GB}\circ f\\
    &=\operatorname{id}_{GB}\circ f\\
    &=f.
    \end{aligned}
    \]

    For uniqueness, suppose \(g:FA\to B\) also satisfies
    \(Gg\circ\eta_A=f\). Using the first triangle, naturality of \(\varepsilon\),
    functoriality of \(F\), and the assumption on \(g\),

    \[
    \begin{aligned}
    g
    &=g\circ\operatorname{id}_{FA}\\
    &=g\circ\varepsilon_{FA}\circ F\eta_A\\
    &=\varepsilon_B\circ FGg\circ F\eta_A\\
    &=\varepsilon_B\circ F(Gg\circ\eta_A)\\
    &=\varepsilon_B\circ Ff\\
    &=f^\sharp.
    \end{aligned}
    \]

    Thus \(f^\sharp\) exists and is unique. Therefore
    \((FA,\eta_A)\) is a reflection of \(A\) along \(G\) for every \(A\), so
    \(F\dashv G\).

### Key Takeaways

- The three equivalent descriptions are universal lifts, unit-counit
  transformations with triangles, and a natural family of hom-set bijections.
- The hom-set correspondence must be natural in both variables, not merely a
  collection of unrelated bijections.
- The standard translations are
  \(\rho(h)=Gh\circ\eta_A\), \(\lambda(k)=k^\sharp\), and
  \(f^\sharp=\varepsilon_B\circ Ff\).

### Common Mistakes

- Proving bijectivity of \(\rho_{A,B}\) but not its naturality.
- Confusing the component \(\eta_A\) with the natural transformation \(\eta\).
- Reversing the order in \(\varepsilon_B\circ Ff\).
- Using a triangle identity before checking that every composition is typed.
