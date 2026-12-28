# Cartesian Closed Categories and Representation

<p class="exercise-meta">Definition 12.4, Theorem 12.5, Lemma 12.6 · Lecture 12, handwritten page 3</p>

## Motivation

Higher-order values include functions. A Cartesian closed category supplies
an object \([A,B]\) of functions, so maps can be arguments and results of
other maps. Currying relates these internal function objects to ordinary
hom-sets.

## Definition / Theorem Statement

**Definition 12.4.** A category \(\mathcal C\) has **functorial products**
if the diagonal functor

\[
\Delta:\mathcal C\to\mathcal C\times\mathcal C,\qquad
\Delta A=(A,A),\quad\Delta f=(f,f)
\]

has a right adjoint \(\times\). An object \(1\) is **terminal** if
\(\mathcal C(A,1)\) is a singleton for every \(A\).
The category is **Cartesian closed** if it has functorial products,
a terminal object, and, for each \(A\), a right adjoint

\[
(-)\times A\dashv[A,-].
\]

The object \([A,B]\) is called an **exponential** or **internal hom**.
The scan identifies this definition with textbook Definitions 10.14
and 10.17 (v0.13.16, printed pp. 106–107).

**Theorem 12.5.** The categories
\(\mathbf{Set}\), \(\mathbf{Pos}\), \(\omega\mathbf{CPO}\), and
\(\omega\mathbf{CPO}_{\bot}\) are Cartesian closed.
This is textbook Theorem 10.18 (v0.13.16, printed pp. 107–108).
Here \(\omega\mathbf{CPO}_{\bot}\) has based objects and **all continuous
maps**, whereas \(\omega\mathbf{CPO}_s\) requires strictness.

**Lemma 12.6.** In a Cartesian closed category there is a natural
isomorphism

\[
\operatorname{rep}_{A,B}:\mathcal C(A,B)
\xrightarrow{\cong}\mathcal C(1,[A,B]).
\]

### Original Question

> Exerc.: Prove 12.6.

## Notation and Types

The product adjunction gives
\(\mathcal C(T,A\times B)\cong\mathcal C(T,A)\times\mathcal C(T,B)\);
a pair \((f,g)\) corresponds to \(\langle f,g\rangle\).
Currying gives

\[
\mathcal C(T\times A,B)\cong\mathcal C(T,[A,B]),\qquad h\longmapsto h^\flat.
\]

Its inverse sends \(k:T\to[A,B]\) to
\(\operatorname{ev}_{A,B}\circ(k\times\operatorname{id}_A)\), where
\(\operatorname{ev}_{A,B}:[A,B]\times A\to B\).
Write \(!_A:A\to1\) for the unique terminal map.
A morphism \(1\to[A,B]\) is a **global element** of the function object.

| Category | Product and terminal object | Internal hom \([A,B]\) |
|---|---|---|
| \(\mathbf{Set}\) | Pairs and a singleton | All functions \(A\to B\) |
| \(\mathbf{Pos}\) | Componentwise order and a singleton | Monotone functions, ordered pointwise |
| \(\omega\mathbf{CPO}\) | Componentwise order and joins; a singleton | Continuous functions, ordered pointwise |
| \(\omega\mathbf{CPO}_{\bot}\) | The same, with least pair | Continuous functions, with least constant function \(\bot_B\) |

For \(a:A'\to A\), \(b:B\to B'\), the internal hom map
\([a,b]:[A,B]\to[A',B']\) acts by \(h\mapsto b\circ h\circ a\)
in these concrete categories.

## Proof Sketch

For Cartesian closure, use pairing and currying. In the ordered cases,
verify their monotonicity; in the domain cases, use pointwise joins and
the diagonal argument for increasing double sequences to prove continuity.
For representation, first prove \(1\times A\cong A\), then curry
\(f\circ\pi_2:1\times A\to B\). Check its inverse and naturality.

## Complete Formal Proof

??? proof "Theorem 12.5 (supplementary derivation)"

    **Products and the terminal object.** In all four categories take
    the usual pair set and the singleton \(1=\{*\}\).
    In the ordered categories equip pairs with the componentwise order.
    Projections and pairing are monotone. In the domain categories
    joins of increasing sequences are computed componentwise, so
    projections and pairing are continuous as well.
    The map to \(1\) is unique and continuous. For based objects
    the product has least element \((\bot_A,\bot_B)\).
    The inverse assignments
    \(h\mapsto(\pi_1h,\pi_2h)\) and \((f,g)\mapsto\langle f,g\rangle\)
    are natural, since pre- and postcomposition commute with pairing
    componentwise. They prove \(\Delta\dashv\times\).
    The product action \((u,v)\mapsto u\times v\) preserves identities
    and composition by equality of the two coordinates.

    **Sets and posets.** For sets, take \([A,B]=B^A\).
    Currying \(h^\flat(t)(a)=h(t,a)\) and uncurrying
    \(k^\natural(t,a)=k(t)(a)\) are inverse by pointwise equality.
    For posets use the set of monotone functions with pointwise order.
    If \(h:T\times A\to B\) is monotone, each \(h^\flat(t)\) is monotone,
    and \(t\le t'\) implies \(h(t,a)\le h(t',a)\) for every \(a\).
    Thus \(h^\flat\) is monotone.
    Conversely, if \(k:T\to[A,B]\) is monotone, then

    \[
    t\le t',\ a\le a'
    \quad\Longrightarrow\quad
    k(t)(a)\le k(t')(a)\le k(t')(a'),
    \]

    so uncurrying is monotone.

    **Function spaces of domains.** If \((f_n)\) is an increasing sequence
    of continuous maps \(A\to B\), define \(f(a)=\sup_n f_n(a)\).
    This is monotone. For an increasing sequence \((a_m)\),

    \[
    f(\sup_m a_m)
      =\sup_n\sup_m f_n(a_m)
      =\sup_m\sup_n f_n(a_m)
      =\sup_m f(a_m).
    \]

    The middle equality follows because both iterated suprema equal
    \(\sup_k f_k(a_k)\): each term \(f_n(a_m)\) is bounded by the
    diagonal term with \(k\ge n,m\), and every diagonal term occurs
    among the double sequence. Thus \(f\) is continuous and is the
    least upper bound in the pointwise order.
    Hence the continuous function space is an \(\omega\)CPO.
    When \(B\) is based, its least element is \(a\mapsto\bot_B\).

    **Continuous currying and evaluation.** A continuous
    \(h:T\times A\to B\) has continuous sections, since maps
    \(a\mapsto(t,a)\) are continuous. For an increasing \((t_n)\),

    \[
    h^\flat(\sup_n t_n)(a)
       =h(\sup_n t_n,a)
       =\sup_n h(t_n,a)
       =(\sup_n h^\flat(t_n))(a).
    \]

    Hence \(h^\flat:T\to[A,B]\) is continuous.
    Conversely evaluation is monotone by the poset argument above.
    For an increasing sequence \((f_n,a_n)\),

    \[
    \operatorname{ev}(\sup_n f_n,\sup_n a_n)
      =\sup_i\sup_j f_i(a_j)
      =\sup_n f_n(a_n).
    \]

    The last equality is the same diagonal argument. Evaluation is
    continuous, so the uncurrying
    \(\operatorname{ev}\circ(k\times\operatorname{id}_A)\) of a continuous
    \(k\) is continuous. These constructions apply also to based objects,
    without requiring their morphisms to be strict.

    **Functoriality and naturality.** Postcomposition defines
    \([A,b](f)=b\circ f\). It preserves identities and composition.
    For continuous \(b\), it preserves increasing joins because
    \(b(\sup_n f_n(a))=\sup_n b(f_n(a))\); thus it is a morphism
    in the domain cases. The corresponding monotonicity proof applies
    to posets. For \(u:T'\to T\), \(v:B\to B'\),

    \[
    (v\circ h\circ(u\times\operatorname{id}_A))^\flat(t')(a)
      =v(h(u(t'),a))
      =([A,v]\circ h^\flat\circ u)(t')(a).
    \]

    Thus the currying bijection is natural. This proves
    \((-)\times A\dashv[A,-]\) in each category, hence the theorem.

??? proof "Lemma 12.6, including naturality (supplementary derivation)"

    Put \(p_A=\pi_2:1\times A\to A\) and
    \(j_A=\langle!_A,\operatorname{id}_A\rangle:A\to1\times A\).
    By the product equations, \(p_Aj_A=\operatorname{id}_A\).
    The composites \(j_Ap_A\) and \(\operatorname{id}_{1\times A}\)
    have the same second projection. Their first projections agree
    because both are maps to the terminal object. Product uniqueness
    gives \(j_Ap_A=\operatorname{id}_{1\times A}\).
    These isomorphisms are natural: for \(a:A'\to A\),

    \[
    p_A\circ(\operatorname{id}_1\times a)=a\circ p_{A'},
    \qquad
    (\operatorname{id}_1\times a)\circ j_{A'}=j_A\circ a,
    \]

    as follows by comparing projections.

    Precomposition with \(p_A\), followed by currying, gives bijections

    \[
    \mathcal C(A,B)\cong\mathcal C(1\times A,B)
       \cong\mathcal C(1,[A,B]).
    \]

    Define

    \[
    \operatorname{rep}_{A,B}(f)=(f\circ p_A)^\flat.
    \]

    Its inverse sends \(q:1\to[A,B]\) to

    \[
    \operatorname{ev}_{A,B}\circ
    (q\times\operatorname{id}_A)\circ j_A:A\to B.
    \]

    The inverse identities follow from the inverse equations for
    currying and \(p_A,j_A\).

    For \(a:A'\to A\), \(b:B\to B'\), naturality of the unit-product
    isomorphism and of currying gives

    \[
    \begin{aligned}
    \operatorname{rep}_{A',B'}(b\circ f\circ a)
      &=(b\circ f\circ a\circ p_{A'})^\flat\\
      &=(b\circ f\circ p_A\circ
           (\operatorname{id}_1\times a))^\flat\\
      &=[a,b]\circ(f\circ p_A)^\flat\\
      &=\mathcal C(1,[a,b])(\operatorname{rep}_{A,B}(f)).
    \end{aligned}
    \]

    Here \([a,b]\) is the map induced by contravariance in \(A\) and
    covariance in \(B\) of the internal hom. This proves naturality
    in both variables, completing the lemma.

## Common Mistakes

- \(\mathcal C(A,B)\) is a set; \([A,B]\) is an object of \(\mathcal C\).
- A global element \(1\to[A,B]\) corresponds to a morphism \(A\to B\), not to an arbitrary element of \(B\).
- The product functor is right adjoint to \(\Delta\); the exponential functor is right adjoint to \((-)\times A\).
- Replacing all continuous maps by strict maps changes the category and invalidates the stated Cartesian-closure conclusion.
