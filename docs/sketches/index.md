# Short proof patterns

Use these patterns with the hypotheses of the relevant result. Each pattern records the reasoning that a one-line answer would omit.

## Prove a functor

1. Give the object map and correctly typed morphism map.
2. Prove the morphism map is well defined, including support, mass or continuity where applicable.
3. Apply the construction to an identity.
4. Apply it to a composite and compare with composing the constructed maps.
5. For function-valued results, finish with pointwise equality.

[Distribution example](../examples/distributions.md)

## Prove naturality

1. State the types of the functors and the component.
2. Fix an arbitrary source morphism \(f:A\to B\).
3. Write \(Gf\circ\alpha_A=\alpha_B\circ Ff\), checking the common type \(FA\to GB\).
4. In \(\mathbf{Set}\), evaluate at an input. If the output is itself a function, evaluate at its argument too.
5. Identify which definition or preservation law makes the two expressions equal.

[Inclusion and Dirac](../examples/naturality.md)

## Prove a supremum

1. Define a candidate and prove it belongs to the poset.
2. Show that every chain element is below it.
3. Let \(u\) be an arbitrary upper bound.
4. Show the candidate is below \(u\).
5. Use antisymmetry when comparing two proposed suprema.

[Subdistribution chains](../examples/distributions.md#suprema-of-chains)

## Prove continuity

1. Prove monotonicity so images of chains are chains.
2. Fix an arbitrary ascending chain.
3. Compute the image of its supremum.
4. Compare with the supremum of its images, pointwise or componentwise.
5. For two varying indices, justify exchanging suprema with the diagonal argument.

[Domain theorems](../theorems/fixed-points.md)

## Prove a least fixed point

1. Check bottom, chain completeness and continuity.
2. Construct the ascending iterates from bottom.
3. Use continuity to show their supremum is fixed.
4. Bound every iterate by any pre-fixed point using induction.
5. Apply the least-upper-bound property.

[Kleene theorem](../theorems/fixed-points.md#kleenes-fixed-point-theorem)

## Prove an adjunction

1. Type both functors.
2. Construct forward and backward Hom-set maps.
3. Prove they are inverse.
4. Check compatibility with precomposition and postcomposition.
5. For posets, replace the Hom-set calculation by an order equivalence; parallel-arrow uniqueness proves naturality.

[Adjunction characterisations](../theorems/category-theory.md)

## Induction in semantic proofs

1. Decide whether the induction is on syntax, a typing derivation, or an evaluation derivation.
2. State the property for all environments or substitutions needed in recursive cases.
3. In each rule, apply the induction hypothesis only to its smaller premises.
4. For recursion, use least-fixed-point induction or a logical relation closed under chain suprema.
5. Separate the two directions of an equivalence.

[Operational–denotational correspondence](../theorems/semantics.md)
