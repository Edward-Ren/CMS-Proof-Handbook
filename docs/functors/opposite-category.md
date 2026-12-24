# Exercise E3.10(a) — Opposite Category Functor

## Textbook reference

| Item | Verified reference |
| --- | --- |
| Textbook | Henning Basold, *Two-Voice Semantics* |
| Version | v0.13.16 |
| Exercise | Exercise E3.10(a) |
| Printed page | 29 |
| PDF viewer page inspected | 39 |

The printed page number is the number printed in the textbook. The PDF viewer page is listed separately because the PDF includes ten pages before printed page 1.

## Original Question

The following introductory definition and part (a) are transcribed from the textbook. Part (b) is intentionally not included or solved.

!!! note "Original textbook question"

    **Exercise E3.10** — The opposite of a category \(\mathcal C\) is the category \(\mathcal C^{op}\) with object \(\lvert\mathcal C^{op}\rvert=\lvert\mathcal C\rvert\) and morphism \(\mathcal C^{op}(A,B)=\mathcal C(B,A)\), that is, \(\mathcal C^{op}\) has the same objects as \(\mathcal C\) but morphisms point in the reverse direction.

    Let \(A\) be a fixed set.

    **a)** Define a functor \(H:\mathbf{Set}^{op}\to\mathbf{Set}\) given on objects by mapping a set \(X\) to the set of maps \(X\to A\), that is, by \(HX=A^X\).

## Given

Let \(A\) be a fixed set. For every set \(X\), define

\[
HX=A^X=\{h\mid h:X\to A\}.
\]

Thus, \(A^X\) is the set of all functions from \(X\) to \(A\).

If \(f:X\to Y\) is a function in \(\mathbf{Set}\), then its corresponding opposite morphism is

\[
f^{op}:Y\to X
\]

in \(\mathbf{Set}^{op}\). The opposite category has the same objects as \(\mathbf{Set}\), but reverses the direction of every morphism.

## To Prove

We must define the action of \(H\) on opposite morphisms and prove that the resulting assignment \(H:\mathbf{Set}^{op}\to\mathbf{Set}\) is a functor. In particular, it must be well-defined and preserve identities and composition.

## Type discipline

The opposite-category notation changes the categorical direction of the input morphism; it does not require (f) to have an inverse. For an ordinary function (f:X\to Y), the corresponding morphism in (mathbf{Set}^{op}) is (f^{op}:Y\to X), while the induced function is precomposition:

| Item | Type |
| --- | --- |
| (f) | (X\to Y) in (mathbf{Set}) |
| (f^{op}) | (Y\to X) in (mathbf{Set}^{op}) |
| (h) | (Y\to A), hence (h\in A^Y) |
| (H(f^{op})(h)=h\circ f) | (X\to A), hence an element of (A^X) |
| (H(f^{op})) | (A^Y\to A^X) |

Thus (H) is contravariant with respect to ordinary functions, but covariant as a functor whose domain is the opposite category.

## Complete Proof

???+ proof "Step 1 — Object mapping"

    For every set \(X\), define the object mapping by

    \[
    HX=A^X=\{h\mid h:X\to A\}.
    \]

    The set \(A^X\) contains exactly the functions whose domain is \(X\) and whose codomain is \(A\). Therefore \(HX\) is a set and hence an object of \(\mathbf{Set}\).

???+ proof "Step 2 — Morphism mapping"

    Let \(f:X\to Y\) be an arbitrary morphism in \(\mathbf{Set}\). The corresponding opposite morphism is

    \[
    f^{op}:Y\to X
    \]

    in \(\mathbf{Set}^{op}\).

    Since

    \[
    HX=A^X,\qquad HY=A^Y,
    \]

    the functor must send \(f^{op}:Y\to X\) to a function from \(HY\) to \(HX\). We therefore construct

    \[
    H(f^{op}):A^Y\to A^X.
    \]

    Let \(h\in A^Y\). By definition of \(A^Y\), \(h\) is a function

    \[
    h:Y\to A.
    \]

    Define

    \[
    H(f^{op})(h)=h\circ f.
    \]

    The construction sends a function \(h:Y\to A\) to its composite with \(f:X\to Y\). Thus it reverses the direction on function spaces, as required by the opposite-category input \(f^{op}:Y\to X\).

???+ proof "Step 3 — Well-definedness"

    Let \(h\in A^Y\). Then, by definition of the function space \(A^Y\),

    \[
    h:Y\to A.
    \]

    The original morphism has type

    \[
    f:X\to Y.
    \]

    The codomain of \(f\) is \(Y\), which is the domain of \(h\). Therefore the composite \(h\circ f\) is well-defined and has type

    \[
    h\circ f:X\to A.
    \]

    By the definition of \(A^X\), this means \(h\circ f\in A^X\). Hence

    \[
    h\in A^Y\implies H(f^{op})(h)=h\circ f\in A^X.
    \]

    Therefore the construction is well-defined as a function

    \[
    H(f^{op}):A^Y\to A^X.
    \]

???+ proof "Step 4 — Preservation of identities"

    Let \(X\) be a set. We prove

    \[
    H(\mathrm{id}_X^{op})=\mathrm{id}_{HX}.
    \]

    Let \(h\in A^X\). Then \(h:X\to A\). By the definition of the morphism mapping,

    \[
    \begin{aligned}
    H(\mathrm{id}_X^{op})(h)
    &=h\circ \mathrm{id}_X\\
    &=h\\
    &=\mathrm{id}_{A^X}(h).
    \end{aligned}
    \]

    The first equality is the definition of \(H\) on the opposite identity morphism. The second equality is the identity law for ordinary function composition: composing \(h\) with \(\mathrm{id}_X:X\to X\) leaves \(h\) unchanged. The last equality is the definition of the identity function on the set \(A^X=HX\).

    Thus \(H(\mathrm{id}_X^{op})(h)=\mathrm{id}_{HX}(h)\) for every \(h\in A^X=HX\). By pointwise equality of functions,

    \[
    H(\mathrm{id}_X^{op})=\mathrm{id}_{HX}.
    \]

???+ proof "Step 5 — Preservation of composition"

    Let

    \[
    f:X\to Y,\qquad g:Y\to Z
    \]

    be arbitrary morphisms in \(\mathbf{Set}\). In the opposite category, these become

    \[
    f^{op}:Y\to X,\qquad g^{op}:Z\to Y.
    \]

    The composition rule in the opposite category reverses the order of the corresponding ordinary composition:

    \[
    f^{op}\circ g^{op}=(g\circ f)^{op}.
    \]

    Indeed, both sides are the opposite morphism from \(Z\) to \(X\) corresponding to the ordinary morphism \(g\circ f:X\to Z\).

    We prove

    \[
    H(f^{op}\circ g^{op})
    =H(f^{op})\circ H(g^{op}).
    \]

    Let \(h\in A^Z\). By definition of \(A^Z\),

    \[
    h:Z\to A.
    \]

    Now calculate:

    \[
    \begin{aligned}
    H(f^{op}\circ g^{op})(h)
    &=H((g\circ f)^{op})(h)\\
    &=h\circ(g\circ f)\\
    &=(h\circ g)\circ f\\
    &=H(f^{op})(h\circ g)\\
    &=H(f^{op})(H(g^{op})(h))\\
    &=(H(f^{op})\circ H(g^{op}))(h).
    \end{aligned}
    \]

    The first equality uses the opposite-category composition rule \(f^{op}\circ g^{op}=(g\circ f)^{op}\). The second equality uses the definition of \(H\) on an opposite morphism corresponding to \(g\circ f:X\to Z\). The third equality is associativity of ordinary function composition. The fourth equality uses the definition of \(H(f^{op})\), applied to the function \(h\circ g:Y\to A\). The fifth equality uses the definition \(H(g^{op})(h)=h\circ g\). The final equality is the definition of ordinary composition of the two functions \(H(f^{op})\) and \(H(g^{op})\).

    The element \(h\in A^Z\) was arbitrary. Therefore the two functions have equal values at every element of \(A^Z\), and pointwise equality gives

    \[
    H(f^{op}\circ g^{op})
    =H(f^{op})\circ H(g^{op}).
    \]

## Conclusion

The object assignment \(X\mapsto HX=A^X\) is well-defined. For every opposite morphism \(f^{op}:Y\to X\), the assignment

\[
H(f^{op}):A^Y\to A^X,\qquad h\longmapsto h\circ f
\]

is well-defined. The assignment preserves identity morphisms and composition. Therefore

\[
H:\mathbf{Set}^{op}\to\mathbf{Set}
\]

is a functor.

The required result has been proved.
