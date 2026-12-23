# Categories &mdash; Mathematical Models and Proof Methods

This page is a compact reference for the concrete categories used in the CMS
handbook. It records the common categorical proof pattern and the extra
structure required by each model.

## Textbook orientation

The definitions and conventions below were checked against the local copy of
Henning Basold, *Two-Voice Semantics*, version 0.13.16:

- Section 2.2, printed pp. 13-16: categories, Set, Set_bullet, Rel,
  preorders, and directed graphs (DiGr, Exercise E2.4).
- Problem 2.1, printed pp. 20-22: monoids, monoid homomorphisms, and Mon.
- Section 5.2, printed pp. 47-50: partial orders, monotone maps, and Pos.
- Section 5.3, printed pp. 52-53: based posets and strict maps.
- Section 6.1 and Definition 6.9, printed pp. 58-62: omega-chains, omegaCPOs,
  continuous maps, and the categories omegaCPO, omegaCPO_bottom, and
  omegaCPO_strict.

The textbook uses the notation omegaCPO for the category of omega-complete
partial orders and continuous maps. This page writes the same interface with
ASCII-safe names where a symbol would otherwise be ambiguous in source text.

## 1. Categories and proof methods

### Definition

A category C consists of:

- a collection |C| of objects;
- for objects A and B, a collection C(A,B) of morphisms f : A -> B;
- an identity morphism id_A : A -> A for every object A;
- composition sending f : A -> B and g : B -> C to g o f : A -> C.

The laws are

\[
  id_B \circ f = f, \qquad f \circ id_A = f,
\]

and, for f : A -> B, g : B -> C, and h : C -> D,

\[
  h \circ (g \circ f) = (h \circ g) \circ f.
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

- **Pointwise equality:** for functions, show f(x)=g(x) for every x in the
  domain. For relations, use equivalent membership statements.
- **Componentwise equality:** for structured maps, prove equality of every
  component.
- **Uniqueness:** in a thin category, each hom-set has at most one morphism.
  Once the relevant morphisms exist, parallel composites are automatically
  equal.

## 2. Set: sets and functions

### Objects and morphisms

Objects are sets. A morphism f : X -> Y is a function. The identity is
id_X(x)=x, and composition is (g o f)(x)=g(f(x)).

### Category-law proofs

???+ proof "Unit laws"

    Let f : X -> Y and x in X. Then

    \[
      (id_Y \circ f)(x)=id_Y(f(x))=f(x),
      \qquad
      (f \circ id_X)(x)=f(id_X(x))=f(x).
    \]

    Pointwise equality gives id_Y o f=f=f o id_X.

???+ proof "Associativity"

    Let f : X -> Y, g : Y -> Z, and h : Z -> W. For x in X,

    \[
    \begin{aligned}
    (h \circ (g \circ f))(x)
      &=h(g(f(x))),\\
    ((h \circ g) \circ f)(x)
      &=h(g(f(x))).
    \end{aligned}
    \]

    The composites are equal pointwise.

## 3. Set_bullet: based sets

### Objects and morphisms

An object is a pair (X,x0), where X is a set and x0 in X is its basepoint.
A morphism f:(X,x0)->(Y,y0) is a function f:X->Y satisfying
f(x0)=y0. The identity and composition are the underlying function identity
and composition.

???+ proof "Closure and category laws"

    The identity preserves the basepoint because id_X(x0)=x0.

    If f:(X,x0)->(Y,y0) and g:(Y,y0)->(Z,z0), then

    \[
      (g \circ f)(x0)=g(f(x0))=g(y0)=z0.
    \]

    Thus composition is closed. The unit and associativity laws are the
    pointwise function laws from Set, now applied to basepoint-preserving
    functions.

## 4. Rel: sets and relations

### Objects and morphisms

Objects are sets. A morphism R:X->Y is a relation R subseteq X times Y.
The identity is the diagonal relation

\[
  Delta_X = \{(x,x) \mid x\in X\}.
\]

For R:X->Y and S:Y->Z,

\[
  S \circ R =
  \{(x,z) \mid \exists y\in Y.\ (x,y)\in R \mathrel{\land} (y,z)\in S\}.
\]

### Category-law proofs

???+ proof "Unit laws"

    Let R:X->Y. For x in X and y in Y,

    \[
    \begin{aligned}
    (x,y)\in Delta_Y\circ R
      &\Longleftrightarrow \exists y'.\ (x,y')\in R
        \mathrel{\land} (y',y)\in Delta_Y\\
      &\Longleftrightarrow (x,y)\in R.
    \end{aligned}
    \]

    The second unit law is analogous:

    \[
    (x,y)\in R\circ Delta_X
      \Longleftrightarrow \exists x'.\ (x,x')\in Delta_X
        \mathrel{\land} (x',y)\in R
      \Longleftrightarrow (x,y)\in R.
    \]

    Therefore Delta_Y o R=R=R o Delta_X by equality of relations.

???+ proof "Associativity"

    Let R:X->Y, S:Y->Z, and T:Z->W. For x in X and w in W,

    \[
    \begin{aligned}
    (x,w)\in T\circ(S\circ R)
    &\Longleftrightarrow \exists z\in Z.\exists y\in Y.\
      (x,y)\in R \land (y,z)\in S \land (z,w)\in T\\
    &\Longleftrightarrow (x,w)\in (T\circ S)\circ R.
    \end{aligned}
    \]

    This is equality by equivalent membership conditions.

## 5. Mon: monoids and homomorphisms

### Objects and morphisms

A monoid is a set M with a binary operation dot_M:M times M -> M and a
unit e_M in M such that

\[
  (a\mathbin{\cdot_M}b)\mathbin{\cdot_M}c
    =a\mathbin{\cdot_M}(b\mathbin{\cdot_M}c),
  \qquad e_M\mathbin{\cdot_M}a=a=a\mathbin{\cdot_M}e_M.
\]

A monoid homomorphism f:M->N satisfies

\[
  f(e_M)=e_N,
  \qquad f(a\mathbin{\cdot_M}b)=f(a)\mathbin{\cdot_N}f(b).
\]

The identity and composition are the underlying function identity and
composition.

???+ proof "Closure under composition"

    Let f:M->N and g:N->P be homomorphisms. Then

    \[
      (g\circ f)(e_M)=g(f(e_M))=g(e_N)=e_P.
    \]

    For a,b in M,

    \[
    \begin{aligned}
    (g\circ f)(a\cdot_M b)
      &=g(f(a)\cdot_N f(b))\\
      &=g(f(a))\cdot_P g(f(b))\\
      &=(g\circ f)(a)\cdot_P(g\circ f)(b).
    \end{aligned}
    \]

    Hence g o f is a homomorphism.

???+ proof "Identity, units, and associativity"

    The identity function preserves the unit and multiplication immediately.
    The unit and associativity equations are pointwise equations of
    underlying functions, inherited from Set.

## 6. DiGr: directed graphs

### Objects and morphisms

A directed graph is G=(V_G,E_G,s_G,t_G), with source and target maps
s_G,t_G:E_G->V_G.

A graph homomorphism f:G->H is a pair

\[
  f_V:V_G\to V_H,\qquad f_E:E_G\to E_H
\]

such that

\[
  s_H\circ f_E=f_V\circ s_G,\qquad
  t_H\circ f_E=f_V\circ t_G.
\]

### Componentwise category-law proofs

The identity is (id_V,id_E). For f:G->H and g:H->K define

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

    The target equation is identical with t in place of s. Thus composition
    is closed.

???+ proof "Identity, units, and associativity"

    The identity components commute with s_G and t_G. Unit and associativity
    follow by equality of vertex components and edge components; each
    component equality is the ordinary function law in Set.

## 7. Pos: posets and monotone maps

### Objects and morphisms

A poset is a pair (P, <=_P) whose relation is reflexive, transitive, and
antisymmetric. A morphism f:(P,<=_P)->(Q,<=_Q) is monotone:

\[
  x\le_P y \Longrightarrow f(x)\le_Q f(y).
\]

### Category-law proofs

???+ proof "Identity and composition are monotone"

    If x<=_P y, then id_P(x)=x<=_P y=id_P(y), so the identity is
    monotone.

    If f:P->Q and g:Q->R are monotone, then x<=_P y implies

    \[
      (g\circ f)(x)=g(f(x))\le_R g(f(y))=(g\circ f)(y).
    \]

    Therefore composition is closed. Units and associativity are pointwise
    function equalities inherited from Set.

## 8. Preorders as thin categories

Let (P,<=) be a preorder: <= is reflexive and transitive, without requiring
antisymmetry. Define a category P_<= by:

- objects: the elements x in P;
- a unique morphism x->y exactly when x<=y;
- no morphism x->y when x<=y is false.

Reflexivity supplies id_x. Transitivity supplies the composite of the arrows
x->y and y->z. Any two unit composites, or any two bracketings of a triple
composite, are parallel arrows and therefore equal because the category is
thin.

### Relation to Pos

Every poset is a preorder, so a poset can be viewed as a thin category.
This is different from Pos: Pos has entire posets as objects and monotone
functions as morphisms. The preorder category associated with P has the
elements of P as objects and at most one arrow between two elements.

## 9. Opposite categories

For a category C, the opposite category C^op has the same objects, reverses
all morphisms, keeps the same identities, and reverses composition:

\[
  f^{op}\circ_{op}g^{op}=(g\circ f)^{op}.
\]

If f:A->B and g:B->C in C, then f^op:B->A and g^op:C->B in C^op,
and their composite is (g o f)^op:C->A.

???+ proof "Opposite category laws"

    The unit laws in C^op are the corresponding unit laws in C:

    \[
      f^{op}\circ_{op}id_B=(id_B\circ f)^{op}=f^{op},
      \qquad
      id_A\circ_{op}f^{op}=(f\circ id_A)^{op}=f^{op}.
    \]

    Associativity follows from associativity in C after reversing the order
    of the composite. Equality in C^op is inherited from equality in C.

## 10. omegaCPO: omega-complete partial orders

### Objects and chains

Write omega for the poset (N,<=). An omega-chain in a poset P is a monotone
map c:omega->P; write c_n for c(n).

An omega-complete partial order, or omegaCPO, is a poset P in which every
omega-chain has a supremum sup c. It is the least upper bound:

\[
  c_n\le \sup c\quad\text{for all }n,
\]

and if u is another upper bound, then sup c<=u.

### Morphisms and based variants

A morphism f:P->Q between omegaCPOs is monotone and preserves suprema:

\[
  f(\sup c)=\sup(f_*c),
  \qquad (f_*c)_n=f(c_n).
\]

Such a map is continuous (Scott-continuous). The category of omegaCPOs and
continuous maps is omegaCPO.

If an omegaCPO has a least element bottom_P, it is based. A continuous map is
strict when f(bottom_P)=bottom_Q. The textbook distinguishes:

- omegaCPO_bottom: based omegaCPOs with all continuous maps;
- omegaCPO_strict: based omegaCPOs with strict continuous maps.

Basedness is an object condition; strictness is an additional morphism
condition. A continuous map need not be strict.

???+ proof "Identity is continuous"

    For every omega-chain c,

    \[
      id_P(\sup c)=\sup c=\sup(id_P{}_*(c)).
    \]

    Thus id_P is continuous. If P is based, id_P is strict.

???+ proof "Composition is continuous"

    Let f:P->Q and g:Q->R be continuous. For an omega-chain c in P,

    \[
    \begin{aligned}
    (g\circ f)(\sup c)
      &=g(f(\sup c))\\
      &=g(\sup(f_*c))\\
      &=\sup(g_*f_*c)\\
      &=\sup((g\circ f)_*c).
    \end{aligned}
    \]

    Thus g o f is continuous. If f and g are strict, then

    \[
      (g\circ f)(bottom_P)=g(bottom_Q)=bottom_R,
    \]

    so strict maps are closed under composition.

## 11. Master table

| Model | Objects | Morphisms | Identity | Composition | Equality method |
|---|---|---|---|---|---|
| Set | Sets | Functions | Identity function | Function composition | Pointwise |
| Set_bullet | Based sets (X,x0) | Basepoint-preserving functions | Identity function | Function composition | Pointwise plus basepoint |
| Rel | Sets | Relations R subseteq X times Y | Diagonal relation | Existential relational composition | Membership equivalence |
| Mon | Monoids | Unit- and multiplication-preserving functions | Identity homomorphism | Function composition | Pointwise plus structure |
| DiGr | Graphs (V,E,s,t) | Vertex/edge maps commuting with s,t | Pair of identities | Componentwise composition | Componentwise |
| Pos | Posets | Monotone functions | Identity function | Function composition | Pointwise plus order |
| Preorder category | Elements of a preorder | Unique arrow x->y iff x<=y | Unique x->x | Transitivity | Uniqueness |
| C^op | Objects of C | Reversed morphisms | Same identity | Reversed composition | Inherited |
| omegaCPO | omegaCPOs | Continuous maps | Identity map | Function composition | Pointwise on chains |

The based variants add the distinction that omegaCPO_bottom allows all
continuous maps, while omegaCPO_strict restricts to strict continuous maps.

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
   reduce to Set or to the original category.

For domain-theoretic proofs, keep two obligations separate:

- monotonicity compares individual elements of ordered domains;
- continuity compares the image of an entire omega-chain with the supremum of
  its image chain.

For based models, state explicitly whether a morphism is merely continuous or
is required to be strict. That distinction is essential in
omegaCPO_bottom versus omegaCPO_strict.
