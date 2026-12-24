# Categories and Proof Methods

This guide summarises the nine category models used in the handbook. For each
model, identify the objects, type the morphisms, check the extra morphism
condition, and choose the right equality test.

## Category laws

A category has objects, typed morphisms, identities, and composition. For
\(f:A\to B\), \(g:B\to C\), and \(h:C\to D\),

\[
\mathrm{id}_B\circ f=f,\qquad
f\circ\mathrm{id}_A=f,\qquad
h\circ(g\circ f)=(h\circ g)\circ f.
\]

The domain and codomain are part of each morphism's type.

| Equality situation | Proof method |
| --- | --- |
| Functions | Pointwise equality: \(f(x)=g(x)\) for every \(x\) |
| Structured maps | Componentwise equality |
| Relations | Equivalent membership conditions |
| Thin categories | Uniqueness of parallel morphisms |

For a proposed category, prove that identities and composition have the
required types and satisfy any extra morphism condition. Unit and associativity
usually reduce to the corresponding laws in \(\mathbf{Set}\).

## Reference table

| Category | Objects | Morphisms and extra condition | Identity and composition | Equality |
| --- | --- | --- | --- | --- |
| \(\mathbf{Set}\) | Sets | Functions \(f:X\to Y\) | Ordinary identity and composition | Pointwise |
| \(\mathbf{Set}_{\bullet}\) | Based sets \((X,x_0)\) | Functions \(f:X\to Y\) with \(f(x_0)=y_0\) | Underlying identity and composition | Pointwise |
| \(\mathbf{Rel}\) | Sets | Relations \(R\subseteq X\times Y\) | Diagonal relation and existential composition | Membership equivalence |
| \(\mathbf{Mon}\) | Monoids \((M,\cdot_M,e_M)\) | Functions preserving \(e\) and multiplication | Underlying identity and composition | Pointwise |
| \(\mathbf{DiGr}\) | Graphs \((V,E,s,t)\) | Vertex and edge maps commuting with \(s,t\) | Componentwise identity and composition | Componentwise |
| \(\mathbf{Pos}\) | Posets \((P,\leq_P)\) | Monotone functions | Underlying identity and composition | Pointwise |
| Preorder category | Elements of a preorder | Unique arrow \(x\to y\) when \(x\leq y\) | Reflexivity and transitivity | Uniqueness |
| \(\mathcal C^{op}\) | Objects of \(\mathcal C\) | Reversed morphisms | Same identities, reversed composition | Inherited |
| \(\omega\mathbf{CPO}\) | \(\omega\)-complete partial orders | Continuous maps preserving chain suprema | Underlying identity and composition | Pointwise |

## \(\mathbf{Set}\)

Objects are sets and morphisms are functions. For \(f:X\to Y\) and
\(g:Y\to Z\),

\[
(\mathrm{id}_X)(x)=x,\qquad (g\circ f)(x)=g(f(x)).
\]

All category-law proofs are pointwise.

## \(\mathbf{Set}_{\bullet}\)

An object is \((X,x_0)\), with \(x_0\in X\). A morphism
\(f:(X,x_0)\to(Y,y_0)\) is a function \(f:X\to Y\) satisfying
\(f(x_0)=y_0\). The identity preserves the basepoint, and if \(f\) and \(g\)
preserve basepoints, then

\[
(g\circ f)(x_0)=g(f(x_0))=g(y_0)=z_0.
\]

## \(\mathbf{Rel}\)

A morphism \(R:X\to Y\) is a relation \(R\subseteq X\times Y\). The identity
is

\[
\Delta_X=\{(x,x)\mid x\in X\}.
\]

For \(R:X\to Y\) and \(S:Y\to Z\),

\[
S\circ R=
\{(x,z)\in X\times Z\mid
\exists y\in Y.\ (x,y)\in R\land(y,z)\in S\}.
\]

Unit and associativity proofs expand both sides to equivalent membership
conditions.

## \(\mathbf{Mon}\)

A monoid is a set \(M\) with \(\cdot_M:M\times M\to M\) and
\(e_M\in M\), satisfying

\[
(a\cdot_M b)\cdot_M c=a\cdot_M(b\cdot_M c),\qquad
e_M\cdot_M a=a=a\cdot_M e_M.
\]

A morphism \(f:M\to N\) satisfies

\[
f(e_M)=e_N,\qquad
f(a\cdot_M b)=f(a)\cdot_N f(b).
\]

To prove closure, apply these two equations to \(g\circ f\). Equality between
valid homomorphisms is equality of their underlying functions.

## \(\mathbf{DiGr}\)

A directed graph is \(G=(V_G,E_G,s_G,t_G)\), with
\(s_G,t_G:E_G\to V_G\). A graph morphism \(f:G\to H\) has components

\[
f_V:V_G\to V_H,\qquad f_E:E_G\to E_H
\]

and satisfies

\[
s_H\circ f_E=f_V\circ s_G,\qquad
t_H\circ f_E=f_V\circ t_G.
\]

Composition is componentwise:
\(g\circ f=(g_V\circ f_V,g_E\circ f_E)\). Closure is proved by using the
two commuting equations and associativity in \(\mathbf{Set}\).

## \(\mathbf{Pos}\)

A poset \((P,\leq_P)\) is a reflexive, transitive, antisymmetric relation. A
morphism \(f:P\to Q\) is monotone:

\[
x\leq_P y\Longrightarrow f(x)\leq_Q f(y).
\]

Identities and composites are monotone. Equality is pointwise equality of the
underlying functions.

## Preorder categories

A preorder has a reflexive and transitive relation \(\leq\), without requiring
antisymmetry. Its associated thin category has:

- objects \(x\in P\);
- one morphism \(x\to y\) exactly when \(x\leq y\);
- no morphism when \(x\leq y\) is false.

Reflexivity gives identities and transitivity gives composition. Any parallel
morphisms are equal by uniqueness.

This differs from \(\mathbf{Pos}\), whose objects are whole posets and whose
morphisms are monotone functions.

## Opposite categories

The opposite category \(\mathcal C^{op}\) has the same objects as
\(\mathcal C\), but reverses morphisms. If \(f:A\to B\) and \(g:B\to C\), then

\[
f^{op}:B\to A,\qquad
g^{op}:C\to B,\qquad
f^{op}\circ_{op}g^{op}=(g\circ f)^{op}:C\to A.
\]

Identities are unchanged. Equality in \(\mathcal C^{op}\) is inherited from
\(\mathcal C\).

## \(\omega\mathbf{CPO}\)

Write \(\omega=(\mathbb N,\leq)\). An \(\omega\)-chain in a poset \(P\) is a
monotone map \(c:\omega\to P\). An \(\omega\)-complete partial order has a
supremum \(\sup c\) for every chain, characterised by

\[
c_n\leq\sup c\quad\text{for all }n,
\qquad
u\text{ an upper bound}\Longrightarrow\sup c\leq u.
\]

A morphism \(f:P\to Q\) is continuous when it preserves these suprema:

\[
f(\sup c)=\sup(f_*c),\qquad (f_*c)_n=f(c_n).
\]

If \(P\) has a least element \(\bot_P\), a continuous map is strict when
\(f(\bot_P)=\bot_Q\). Thus
\(\omega\mathbf{CPO}_{\bot}\) allows all continuous maps, while
\(\omega\mathbf{CPO}_{s}\) requires strict maps.

For a chain \(c\), the composite of continuous maps satisfies

\[
\begin{aligned}
(g\circ f)(\sup c)
&=g(f(\sup c))\\
&=g(\sup(f_*c))\\
&=\sup((g\circ f)_*c).
\end{aligned}
\]

The distinction between monotonicity and continuity matters: monotonicity
compares elements, while continuity compares a chain with its supremum.

## General proof checklist

1. State the objects and the full types of the morphisms.
2. Define identities and composition.
3. Check closure under the model's extra morphism condition.
4. Choose pointwise, componentwise, membership, or uniqueness equality.
5. Apply the ordinary category laws.
