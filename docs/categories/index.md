# Categories &mdash; Mathematical Models and Proof Methods

This page is a compact reference for the concrete categories used in the CMS
handbook. It records the common categorical proof pattern and the extra
structure required by each model.

## Textbook orientation

The definitions and conventions below were checked against the local copy of
Henning Basold, *Two-Voice Semantics*, version 0.13.16:

- Section 2.2, printed pp. 13--16: categories, \(\mathbf{Set}\),
  \(\mathbf{Set}_{\bullet}\), \(\mathbf{Rel}\), preorders, and directed graphs
  (\(\mathbf{DiGr}\), Exercise E2.4).
- Problem 2.1, printed pp. 20--22: monoids, monoid homomorphisms, and
  \(\mathbf{Mon}\).
- Section 5.2, printed pp. 47--50: partial orders, monotone maps, and
  \(\mathbf{Pos}\).
- Section 5.3, printed pp. 52--53: based posets and strict maps.
- Section 6.1 and Definition 6.9, printed pp. 58--62: \(\omega\)-chains,
  \(\omega\mathbf{CPO}\), continuous maps, and the based variants.

## 1. Categories and proof methods

### Definition

A category \(\mathcal C\) consists of:

- a collection \(\lvert\mathcal C\rvert\) of objects;
- for objects \(A,B\), a collection \(\mathcal C(A,B)\) of morphisms
  \(f:A\to B\);
- an identity morphism \(\mathrm{id}_A:A\to A\) for every object \(A\);
- composition sending \(f:A\to B\) and \(g:B\to C\) to \(g\circ f:A\to C\).

The laws are

\[
  \mathrm{id}_B\circ f=f,\qquad f\circ\mathrm{id}_A=f,
\]

and, for \(f:A\to B\), \(g:B\to C\), and \(h:C\to D\),

\[
  h\circ(g\circ f)=(h\circ g)\circ f.
\]

The domain and codomain are part of the typing data.

### What must be proved

To show that a proposed collection of objects and arrows forms a category:

1. identities have the required type and are allowed morphisms;
2. composition has the required type and is closed among the allowed
   morphisms;
3. the two unit laws hold;
4. associativity holds.

Three proof methods recur:

- **Pointwise equality:** for functions, show \(f(x)=g(x)\) for every element
  \(x\) in the domain.
- **Componentwise equality:** for structured maps, prove equality of every
  component.
- **Uniqueness:** in a thin category, each hom-set has at most one morphism.
  Once the relevant morphisms exist, parallel composites are automatically
  equal.

## 2. \(\mathbf{Set}\): sets and functions

### Objects and morphisms

Objects are sets. A morphism \(f:X\to Y\) is a function. The identity is
\(\mathrm{id}_X:X\to X\), with \(\mathrm{id}_X(x)=x\), and composition is
\((g\circ f)(x)=g(f(x))\).

### Category-law proofs

???+ proof "Unit laws"

    Let \(f:X\to Y\) and \(x\in X\). Then

    \[
      (\mathrm{id}_Y\circ f)(x)=\mathrm{id}_Y(f(x))=f(x),
      \qquad
      (f\circ\mathrm{id}_X)(x)=f(\mathrm{id}_X(x))=f(x).
    \]

    Pointwise equality gives
    \(\mathrm{id}_Y\circ f=f=f\circ\mathrm{id}_X\).

???+ proof "Associativity"

    Let \(f:X\to Y\), \(g:Y\to Z\), and \(h:Z\to W\). For \(x\in X\),

    \[
    \begin{aligned}
    (h\circ(g\circ f))(x)
      &=h(g(f(x))),\\
    ((h\circ g)\circ f)(x)
      &=h(g(f(x))).
    \end{aligned}
    \]

    The composites are equal pointwise.

## 3. \(\mathbf{Set}_{\bullet}\): based sets

### Objects and morphisms

An object is a pair \((X,x_0)\), where \(X\) is a set and \(x_0\in X\) is its
basepoint. A morphism
\(f:(X,x_0)\to(Y,y_0)\) is a function \(f:X\to Y\) satisfying
\(f(x_0)=y_0\). The identity and composition are the underlying function
identity and composition.

???+ proof "Closure and category laws"

    The identity preserves the basepoint because
    \(\mathrm{id}_X(x_0)=x_0\).

    If \(f:(X,x_0)\to(Y,y_0)\) and
    \(g:(Y,y_0)\to(Z,z_0)\), then

    \[
      (g\circ f)(x_0)=g(f(x_0))=g(y_0)=z_0.
    \]

    Thus composition is closed. The unit and associativity laws are the
    pointwise function laws from \(\mathbf{Set}\), now applied to
    basepoint-preserving functions.

## 4. \(\mathbf{Rel}\): sets and relations

### Objects and morphisms

Objects are sets. A morphism \(R:X\to Y\) is a relation
\(R\subseteq X\times Y\). The identity is the diagonal relation

\[
  \Delta_X=\{(x,x)\mid x\in X\}.
\]

For \(R:X\to Y\) and \(S:Y\to Z\),

\[
  S\circ R=
  \{(x,z)\in X\times Z\mid
    \exists y\in Y.\ (x,y)\in R\land(y,z)\in S\}.
\]

### Category-law proofs

???+ proof "Unit laws"

    Let \(R:X\to Y\). For \(x\in X\) and \(y\in Y\),

    \[
    \begin{aligned}
    (x,y)\in\Delta_Y\circ R
      &\Longleftrightarrow
        \exists y'.\ (x,y')\in R\land(y',y)\in\Delta_Y\\
      &\Longleftrightarrow (x,y)\in R.
    \end{aligned}
    \]

    Similarly,

    \[
    \begin{aligned}
    (x,y)\in R\circ\Delta_X
      &\Longleftrightarrow
        \exists x'.\ (x,x')\in\Delta_X\land(x',y)\in R\\
      &\Longleftrightarrow (x,y)\in R.
    \end{aligned}
    \]

    Therefore \(\Delta_Y\circ R=R=R\circ\Delta_X\) by equality of relations.

???+ proof "Associativity"

    Let \(R:X\to Y\), \(S:Y\to Z\), and \(T:Z\to W\). For \(x\in X\)
    and \(w\in W\),

    \[
    \begin{aligned}
    (x,w)\in T\circ(S\circ R)
    &\Longleftrightarrow
      \exists z\in Z.\exists y\in Y.
      (x,y)\in R\land(y,z)\in S\land(z,w)\in T\\
    &\Longleftrightarrow (x,w)\in(T\circ S)\circ R.
    \end{aligned}
    \]

    This is equality by equivalent membership conditions.

## 5. \(\mathbf{Mon}\): monoids and homomorphisms

### Objects and morphisms

A monoid is a set \(M\) with a binary operation
\(\cdot_M:M\times M\to M\) and a unit \(e_M\in M\) such that

\[
  (a\cdot_M b)\cdot_M c=a\cdot_M(b\cdot_M c),
  \qquad e_M\cdot_M a=a=a\cdot_M e_M.
\]

A monoid homomorphism \(f:M\to N\) satisfies

\[
  f(e_M)=e_N,
  \qquad f(a\cdot_M b)=f(a)\cdot_N f(b).
\]

The identity and composition are the underlying function identity and
composition.

???+ proof "Closure under composition"

    Let \(f:M\to N\) and \(g:N\to P\) be homomorphisms. Then

    \[
      (g\circ f)(e_M)=g(f(e_M))=g(e_N)=e_P.
    \]

    For \(a,b\in M\),

    \[
    \begin{aligned}
    (g\circ f)(a\cdot_M b)
      &=g(f(a)\cdot_N f(b))\\
      &=g(f(a))\cdot_P g(f(b))\\
      &=(g\circ f)(a)\cdot_P(g\circ f)(b).
    \end{aligned}
    \]

    Hence \(g\circ f\) is a homomorphism.

???+ proof "Identity, units, and associativity"

    The identity function preserves the unit and multiplication immediately.
    The unit and associativity equations are pointwise equations of
    underlying functions, inherited from \(\mathbf{Set}\).

## 6. \(\mathbf{DiGr}\): directed graphs

### Objects and morphisms

A directed graph is
\(G=(V_G,E_G,s_G,t_G)\), with source and target maps
\(s_G,t_G:E_G\to V_G\).

A graph homomorphism \(f:G\to H\) is a pair

\[
  f_V:V_G\to V_H,\qquad f_E:E_G\to E_H
\]

such that

\[
  s_H\circ f_E=f_V\circ s_G,\qquad
  t_H\circ f_E=f_V\circ t_G.
\]

### Componentwise category-law proofs

The identity is \((\mathrm{id}_{V_G},\mathrm{id}_{E_G})\). For
\(f:G\to H\) and \(g:H\to K\), define

\[
  g\circ f=(g_V\circ f_V,\ g_E\circ f_E).
\]

???+ proof "Closure under composition"

    For the source maps,

    \[
    \begin{aligned}
    s_K\circ(g_E\circ f_E)
      &=(s_K\circ g_E)\circ f_E\\
      &=(g_V\circ s_H)\circ f_E\\
      &=g_V\circ(f_V\circ s_G)\\
      &=(g_V\circ f_V)\circ s_G.
    \end{aligned}
    \]

    The target equation is identical with \(t\) in place of \(s\). Thus
    composition is closed.

???+ proof "Identity, units, and associativity"

    The identity components commute with \(s_G\) and \(t_G\). Unit and
    associativity follow by equality of vertex components and edge components;
    each component equality is the ordinary function law in \(\mathbf{Set}\).

## 7. \(\mathbf{Pos}\): posets and monotone maps

### Objects and morphisms

A poset is a pair \((P,\leq_P)\) whose relation is reflexive, transitive, and
antisymmetric. A morphism
\(f:(P,\leq_P)\to(Q,\leq_Q)\) is monotone:

\[
  x\leq_P y\Longrightarrow f(x)\leq_Q f(y).
\]

### Category-law proofs

???+ proof "Identity and composition are monotone"

    If \(x\leq_P y\), then
    \(\mathrm{id}_P(x)=x\leq_P y=\mathrm{id}_P(y)\), so the identity is
    monotone.

    If \(f:P\to Q\) and \(g:Q\to R\) are monotone, then
    \(x\leq_P y\) implies

    \[
      (g\circ f)(x)=g(f(x))\leq_R g(f(y))=(g\circ f)(y).
    \]

    Therefore composition is closed. Units and associativity are pointwise
    function equalities inherited from \(\mathbf{Set}\).

## 8. Preorders as thin categories

Let \((P,\leq)\) be a preorder: \(\leq\) is reflexive and transitive, without
requiring antisymmetry. Define a category \(\mathcal P_{\leq}\) by:

- objects: the elements \(x\in P\);
- a unique morphism \(x\to y\) exactly when \(x\leq y\);
- no morphism \(x\to y\) when \(x\leq y\) is false.

Reflexivity supplies \(\mathrm{id}_x\). Transitivity supplies the composite of
the arrows \(x\to y\) and \(y\to z\). Any two unit composites, or any two
bracketings of a triple composite, are parallel arrows and therefore equal
because the category is thin.

### Relation to \(\mathbf{Pos}\)

Every poset is a preorder, so a poset can be viewed as a thin category. This
is different from \(\mathbf{Pos}\): \(\mathbf{Pos}\) has entire posets as
objects and monotone functions as morphisms. The preorder category associated
with \(P\) has the elements of \(P\) as objects and at most one arrow between
two elements.

## 9. Opposite categories

For a category \(\mathcal C\), the opposite category \(\mathcal C^{op}\) has
the same objects, reverses all morphisms, keeps the same identities, and
reverses composition:

\[
  f^{op}\circ_{op}g^{op}=(g\circ f)^{op}.
\]

If \(f:A\to B\) and \(g:B\to C\) in \(\mathcal C\), then
\(f^{op}:B\to A\) and \(g^{op}:C\to B\) in \(\mathcal C^{op}\), and their
composite is \((g\circ f)^{op}:C\to A\).

???+ proof "Opposite category laws"

    The unit laws in \(\mathcal C^{op}\) are the corresponding unit laws in
    \(\mathcal C\):

    \[
      f^{op}\circ_{op}\mathrm{id}_B
        =(\mathrm{id}_B\circ f)^{op}=f^{op},
      \qquad
      \mathrm{id}_A\circ_{op}f^{op}
        =(f\circ\mathrm{id}_A)^{op}=f^{op}.
    \]

    Associativity follows from associativity in \(\mathcal C\) after reversing
    the order of the composite. Equality in \(\mathcal C^{op}\) is inherited
    from equality in \(\mathcal C\).

## 10. \(\omega\mathbf{CPO}\): omega-complete partial orders

### Objects and chains

Write \(\omega\) for the poset \((\mathbb N,\leq)\). An \(\omega\)-chain in a
poset \(P\) is a monotone map \(c:\omega\to P\); write \(c_n=c(n)\).

An omega-complete partial order, or \(\omega\mathbf{CPO}\), is a poset \(P\)
in which every \(\omega\)-chain has a supremum \(\sup c\). It is the least
upper bound:

\[
  c_n\leq\sup c\quad\text{for all }n,
\]

and if \(u\) is another upper bound, then \(\sup c\leq u\).

### Morphisms and based variants

A morphism \(f:P\to Q\) between \(\omega\mathbf{CPO}\)s is monotone and
preserves suprema:

\[
  f(\sup c)=\sup(f_*c),
  \qquad (f_*c)_n=f(c_n).
\]

Such a map is continuous (Scott-continuous). The category of
\(\omega\mathbf{CPO}\)s and continuous maps is \(\omega\mathbf{CPO}\).

If an \(\omega\mathbf{CPO}\) has a least element \(\bot_P\), it is based. A
continuous map is strict when \(f(\bot_P)=\bot_Q\). The textbook distinguishes:

- \(\omega\mathbf{CPO}_{\bot}\): based \(\omega\mathbf{CPO}\)s with all
  continuous maps;
- \(\omega\mathbf{CPO}_{s}\): based \(\omega\mathbf{CPO}\)s with strict
  continuous maps.

Basedness is an object condition; strictness is an additional morphism
condition. A continuous map need not be strict.

???+ proof "Identity is continuous"

    For every \(\omega\)-chain \(c\),

    \[
      \mathrm{id}_P(\sup c)=\sup c=\sup((\mathrm{id}_P)_*c).
    \]

    Thus \(\mathrm{id}_P\) is continuous. If \(P\) is based, then
    \(\mathrm{id}_P(\bot_P)=\bot_P\), so it is strict.

???+ proof "Composition is continuous"

    Let \(f:P\to Q\) and \(g:Q\to R\) be continuous. For an \(\omega\)-chain
    \(c\) in \(P\),

    \[
    \begin{aligned}
    (g\circ f)(\sup c)
      &=g(f(\sup c))\\
      &=g(\sup(f_*c))\\
      &=\sup(g_*f_*c)\\
      &=\sup((g\circ f)_*c).
    \end{aligned}
    \]

    Thus \(g\circ f\) is continuous. If \(f\) and \(g\) are strict, then

    \[
      (g\circ f)(\bot_P)=g(\bot_Q)=\bot_R,
    \]

    so strict maps are closed under composition.

## 11. Master table

| Model | Objects | Morphisms | Identity | Composition | Equality method |
|---|---|---|---|---|---|
| \(\mathbf{Set}\) | Sets | Functions | \(\mathrm{id}\) | Function composition | Pointwise |
| \(\mathbf{Set}_{\bullet}\) | Based sets \((X,x_0)\) | Basepoint-preserving functions | \(\mathrm{id}\) | Function composition | Pointwise; basepoint preservation is a morphism condition |
| \(\mathbf{Rel}\) | Sets | Relations \(R\subseteq X\times Y\) | Diagonal relation | Existential relational composition | Membership equivalence |
| \(\mathbf{Mon}\) | Monoids | Unit- and multiplication-preserving functions | Identity homomorphism | Function composition | Pointwise; structure preservation is a morphism condition |
| \(\mathbf{DiGr}\) | Graphs \((V,E,s,t)\) | Vertex/edge maps commuting with \(s,t\) | Pair of identities | Componentwise composition | Componentwise |
| \(\mathbf{Pos}\) | Posets | Monotone functions | Identity function | Function composition | Pointwise; monotonicity is a morphism condition |
| Preorder category | Elements of a preorder | Unique arrow \(x\to y\) iff \(x\leq y\) | Unique \(x\to x\) | Transitivity | Uniqueness |
| \(\mathcal C^{op}\) | Objects of \(\mathcal C\) | Reversed morphisms | Same identity | Reversed composition | Inherited |
| \(\omega\mathbf{CPO}\) | \(\omega\mathbf{CPO}\)s | Continuous maps | Identity map | Function composition | Pointwise equality; supremum preservation is continuity |

In the last row, equality of two already valid continuous functions is ordinary
pointwise equality on elements. Preservation of \(\omega\)-chain suprema is a
separate condition used to prove that a function is continuous. The same
distinction applies to basepoint preservation, monotonicity, and preservation
of monoid operations: these are conditions for being a valid morphism, not
extra conditions for equality between valid morphisms.

## 12. General proof strategies

A reliable template for structured categories is:

1. **Type the data.** State every object, domain, codomain, and structure map.
2. **Define identity and composition.** Give the underlying function, relation,
   or all components explicitly.
3. **Prove closure.** Check basepoints, units, multiplication, endpoints,
   order, or suprema.
4. **Choose the equality method.** Use pointwise equality for functions,
   componentwise equality for tuples, membership equivalence for relations,
   or uniqueness for thin categories.
5. **Apply the ordinary laws.** After closure, unit and associativity usually
   reduce to \(\mathbf{Set}\) or to the original category.

For domain-theoretic proofs, keep two obligations separate:

- monotonicity compares individual elements of ordered domains;
- continuity compares the image of an entire \(\omega\)-chain with the supremum
  of its image chain.

For based models, state explicitly whether a morphism is merely continuous or
is required to be strict. That distinction is essential in
\(\omega\mathbf{CPO}_{\bot}\) versus \(\omega\mathbf{CPO}_{s}\).
