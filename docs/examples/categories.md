# Concrete categories

*Examples 2.4 and 2.6, pp. 13–17; E2.4, p. 16; Problem 2.1, pp. 20–21; Definition 5.3, p. 48.*

## Sets, relations and monoids

| Category | Objects | Morphisms | Identity | Composition |
|---|---|---|---|---|
| \(\mathbf{Set}\) | Sets | Functions | \(x\mapsto x\) | Function composition |
| \(\mathbf{Rel}\) | Sets | Relations \(R\subseteq X\times Y\) | Equality relation | Relational composition |
| \(\mathbf{Mon}\) | Monoids \((M,e,\cdot)\) | Unit- and multiplication-preserving functions | Identity function | Function composition |

**Concrete verification for relations.** If \(R\subseteq X\times Y\) and \(S\subseteq Y\times Z\),

\[
(S\circ R)(x,z)\iff\exists y,\ xRy\land ySz.
\]

Both ways to compose three relations assert the existence of the same two intermediate elements. Equality relations eliminate the intermediate element, giving the identity laws.

**Concrete verification for monoids.** If \(f,g\) are homomorphisms, \((g\circ f)(e)=e\) and \((g\circ f)(ab)=g(f(a))g(f(b))\).

**Exam Answer.** “To specify a category, identify objects, morphisms, identities and composition, then verify the two identity laws and associativity.”

## Posets and based sets

| Category | Objects | Morphisms | Identity | Composition |
|---|---|---|---|---|
| \(\mathbf{Pos}\) | Posets | Monotone functions | Identity function | Function composition |
| \(\mathbf{Set}_\bullet\) | Pairs \((X,x_0)\) | \(f\) with \(f(x_0)=y_0\) | Identity function | Function composition |
| A poset \(P\) as a category | Elements of \(P\) | Unique arrow \(a\to b\) iff \(a\leq b\) | Reflexivity | Transitivity |

**Distinction.** An object of \(\mathbf{Pos}\) is an entire poset. An object of the category associated with one poset is one of its elements.

**Verification.** Monotone maps compose because \(x\leq y\Rightarrow f(x)\leq f(y)\Rightarrow g(f(x))\leq g(f(y))\). In a poset category, all parallel arrows agree, so associativity and identities hold automatically once the arrows exist.

## Directed graphs

**Setting.** A graph is \((N,E,s,t)\) with source and target maps \(s,t:E\to N\).

**Morphisms.** A graph morphism \((f_0,f_1)\) consists of \(f_0:N\to N'\), \(f_1:E\to E'\), satisfying

\[
s'\circ f_1=f_0\circ s,\qquad t'\circ f_1=f_0\circ t.
\]

**Identity and composition.** Use \((\operatorname{id}_N,\operatorname{id}_E)\) and compose each component. For example,

\[
s''\circ g_1\circ f_1
=g_0\circ s'\circ f_1
=g_0\circ f_0\circ s.
\]

The target equation is analogous; function laws give category laws.

## Lists and free monoids

**Setting.** \(\operatorname{List}(X)\) contains finite lists over \(X\), with concatenation and empty list as unit.

**Construction.** A function \(f:X\to UM\) into a monoid extends uniquely to

\[
f^\sharp([x_1,\ldots,x_n])=f(x_1)\cdots f(x_n),\qquad f^\sharp([])=e_M.
\]

**Verification.** Concatenation maps to multiplication. A homomorphism extending \(f\) must have these values, since every list is a concatenation of singletons. This is the free-monoid universal property (Problem 2.1).

**Exam Answer.** “The free monoid extends a map on generators uniquely to a monoid homomorphism.”
