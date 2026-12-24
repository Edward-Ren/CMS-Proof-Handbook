# Exercise E3.8 — Inclusion as a Natural Transformation

## Textbook reference

| Item | Verified reference |
| --- | --- |
| Textbook | Henning Basold, *Two-Voice Semantics* |
| Version | v0.13.16 |
| Chapter | 3, Natural Transformations |
| Exercise | Exercise E3.8 |
| Printed page | 27 |
| PDF viewer page inspected | 37 |
| Supporting result | Lemma 2.9, printed page 18 |

The PDF viewer page is listed separately from the printed page. The local PDF contains ten pages before printed page 1.

## Original Question

> Prove that the family of inclusions \(i_X:X\to U(EX)\) from lemma 2.9 form a natural transformation \(i:\mathrm{Id}_{\mathrm{Set}}\to U\circ E\).

This wording and notation are reproduced from the local textbook PDF. The lowercase “lemma” is retained exactly as printed.

## Understanding the Mathematical Objects

### Inclusion map

An inclusion map embeds a set into a larger set without changing any of its original elements. For example, let

\[
X=\{1,2,3\},\qquad Y=\{1,2,3,4\}.
\]

The inclusion map is

\[
i:X\to Y,\qquad i(x)=x.
\]

An identity function and an inclusion map can have the same elementwise rule \(x\mapsto x\), but their codomains can differ. The identity function \(\mathrm{id}_X:X\to X\) has codomain \(X\), while the inclusion above has codomain \(Y\). The codomain is part of the function's type.

### Extension functor \(E\)

The extension functor is

\[
E:\mathbf{Set}\to\mathbf{Set}_{\bullet}.
\]

It adds one fresh distinguished base point to a set. The textbook represents the fresh point by \(0\) and tags each original element. Thus Lemma 2.9 defines

\[
EX=\bigl(\{0\}\cup\{(1,x)\mid x\in X\},0\bigr).
\]

The first component is the underlying set and the second component is its distinguished base point. For example, if \(X=\{1,2,3\}\), then

\[
EX=\bigl(\{0,(1,1),(1,2),(1,3)\},0\bigr).
\]

The element \(0\) is fresh, while \((1,1),(1,2),(1,3)\) are tagged copies of the original elements. The informal notation \(X\cup\{*\}\) describes the same idea, but the tagged representation above is the notation used by the textbook.

For a function \(f:X\to Y\), the extended based function

\[
Ef:EX\to EY
\]

is defined by

\[
(Ef)(0)=0,\qquad (Ef)(1,x)=(1,f(x))\quad(x\in X).
\]

Thus \(Ef\) preserves the original function on tagged original elements and maps the new base point to the new base point.

### Forgetful functor \(U\)

The forgetful functor is

\[
U:\mathbf{Set}_{\bullet}\to\mathbf{Set}.
\]

It forgets which element has been distinguished as the base point but retains the entire underlying set. In the notation of Example 2.8,

\[
U(X,x_0)=X,\qquad Uf=f.
\]

For the example above,

\[
U(EX)=\{0,(1,1),(1,2),(1,3)\}.
\]

Forgetting the base-point structure does not delete the base-point element \(0\); it only forgets that \(0\) was distinguished.

### The composite \(U\circ E\)

The two functors compose to give

\[
U\circ E:\mathbf{Set}\to\mathbf{Set}.
\]

For \(X=\{1,2,3\}\), the three stages are:

<div class="object-flow" role="img" aria-label="A set is extended to a based set and then its underlying set is taken">
  <div class="flow-box">\(X=\{1,2,3\}\)<br><span>set</span></div>
  <div class="flow-arrow" aria-hidden="true">\(E\) &rarr;</div>
  <div class="flow-box">\(EX=(\{0,(1,1),(1,2),(1,3)\},0)\)<br><span>based set</span></div>
  <div class="flow-arrow" aria-hidden="true">\(U\) &rarr;</div>
  <div class="flow-box">\(U(EX)=\{0,(1,1),(1,2),(1,3)\}\)<br><span>set</span></div>
</div>

### The inclusion map \(i_X\)

The inclusion from Lemma 2.9 is the function

\[
i_X:X\to U(EX),\qquad i_X(x)=(1,x).
\]

For \(X=\{1,2,3\}\), this gives

\[
i_X(1)=(1,1),\qquad i_X(2)=(1,2),\qquad i_X(3)=(1,3).
\]

The map includes every original element as its tagged copy in the underlying set of \(EX\). It does not map any original element to the fresh base point \(0\).

| Notation | Mathematical type | Meaning |
| --- | --- | --- |
| \(X\) | Set | Original set |
| \(EX\) | Based set | Original set with a fresh base point \(0\) |
| \(U(EX)\) | Set | Underlying set of \(EX\) |
| \(E\) | Functor \(\mathbf{Set}\to\mathbf{Set}_{\bullet}\) | Adds a fresh base point |
| \(U\) | Functor \(\mathbf{Set}_{\bullet}\to\mathbf{Set}\) | Forgets the distinguished base-point structure |
| \(i_X\) | Function \(X\to U(EX)\) | Includes \(x\) as \((1,x)\) |

## Given and Goal

Let

\[
F=\mathrm{Id}_{\mathbf{Set}},\qquad G=U\circ E.
\]

For every set \(X\),

\[
FX=X,\qquad GX=U(EX).
\]

The family of functions \(i_X:X\to U(EX)\) therefore has the component type

\[
i_X:FX\to GX.
\]

To prove that this family forms a natural transformation \(i:F\Rightarrow G\), we must prove that for every function \(f:X\to Y\), the following naturality condition holds:

\[
U(Ef)\circ i_X=i_Y\circ f.
\]

The corresponding commutative diagram is:

<table class="commutative-diagram" aria-label="Naturality square for the inclusions">
  <tr>
    <td class="diagram-object">\(X\)</td>
    <td class="diagram-horizontal" aria-label="i sub X">&mdash;&mdash; \(i_X\) &mdash;&mdash;&rarr;</td>
    <td class="diagram-object">\(U(EX)\)</td>
  </tr>
  <tr>
    <td class="diagram-vertical" aria-label="f">\(f\)<br>&darr;</td>
    <td class="diagram-center">&nbsp;</td>
    <td class="diagram-vertical" aria-label="U of E f">\(U(Ef)\)<br>&darr;</td>
  </tr>
  <tr>
    <td class="diagram-object">\(Y\)</td>
    <td class="diagram-horizontal" aria-label="i sub Y">&mdash;&mdash; \(i_Y\) &mdash;&mdash;&rarr;</td>
    <td class="diagram-object">\(U(EY)\)</td>
  </tr>
</table>

The top path is \(U(Ef)\circ i_X\), and the bottom path is \(i_Y\circ f\).

## Concrete Mathematical Example

Let

\[
X=\{1,2,3\},\qquad Y=\{2,4,6\},
\]

and define

\[
f:X\to Y,\qquad f(x)=2x.
\]

Using the textbook's tagged construction,

\[
U(EX)=\{0,(1,1),(1,2),(1,3)\},
\]

\[
U(EY)=\{0,(1,2),(1,4),(1,6)\}.
\]

Choose \(x=2\). Along the first path,

\[
(1,2)\xmapsto{i_X}(1,2)\xmapsto{U(Ef)}(1,4).
\]

Along the second path,

\[
2\xmapsto{f}4\xmapsto{i_Y}(1,4).
\]

Both paths produce the same element \((1,4)\in U(EY)\). This example illustrates naturality for one particular function and one particular input. The formal proof must establish equality for every element of every set and every function of the required type.

## Independent Practice

Before opening the proof below, use the following retake-preparation workflow:

1. Identify the types of \(i_X\), \(f\), and \(U(Ef)\).
2. Write the naturality condition \(U(Ef)\circ i_X=i_Y\circ f\).
3. Choose an arbitrary \(x\in X\) and evaluate both sides at \(x\).
4. Explain aloud why both paths produce the tagged element \((1,f(x))\).
5. Reveal the formal proof and compare it with your proof.

The functor laws for \(E\) and \(U\) are already established. They do not need to be reproved for this exercise.

## Complete Proof

???+ proof "Exam version — Naturality of the inclusion family"

    Let \(X\) and \(Y\) be sets and let \(f:X\to Y\) be an arbitrary function.

    For every set \(X\), consider the inclusion map

    \[
    i_X:X\to U(EX),\qquad i_X(x)=(1,x).
    \]

    To prove that the family of inclusions forms a natural transformation, we need to establish the naturality condition

    \[
    U(Ef)\circ i_X=i_Y\circ f.
    \]

    Let \(x\in X\). By the definition of function composition,

    \[
    \begin{aligned}
    (U(Ef)\circ i_X)(x)
    &=U(Ef)(i_X(x))\\
    &=U(Ef)((1,x))\\
    &=(1,f(x))\\
    &=i_Y(f(x))\\
    &=(i_Y\circ f)(x).
    \end{aligned}
    \]

    The first and last equalities follow from the definition of function composition. The second equality uses the definition of the inclusion map \(i_X\). The third equality follows from the definition of the extension functor: \(Ef\) maps \((1,x)\) to \((1,f(x))\), and the forgetful functor \(U\) retains this underlying function. The fourth equality uses the definition of the inclusion map \(i_Y\).

    Since the equality holds for every \(x\in X\), pointwise equality gives

    \[
    U(Ef)\circ i_X=i_Y\circ f.
    \]

    Therefore, the family of inclusions forms a natural transformation

    \[
    i:\mathrm{Id}_{\mathbf{Set}}\Rightarrow U\circ E.
    \]

## Key Proof Ideas

- Inclusion maps preserve the original elements by tagging \(x\) as \((1,x)\).
- The extension functor preserves the original function's behaviour on tagged original elements:
  \[
  (Ef)(1,x)=(1,f(x)).
  \]
- The forgetful functor retains the underlying function, so \(U(Ef)\) has the same action on these elements.
- Naturality means that both paths in the commutative square produce the same result.
- Pointwise equality establishes equality between the two composite functions.

There is no need to prove the identity and composition laws of \(E\) or \(U\) again, because those functors are already established.

## Conclusion

For every function \(f:X\to Y\), the equality

\[
U(Ef)\circ i_X=i_Y\circ f
\]

holds. Hence the family of inclusions from Lemma 2.9 is a natural transformation

\[
i:\mathrm{Id}_{\mathbf{Set}}\Rightarrow U\circ E.
\]

The required result has been proved.

## Key Difficulties

- The component (i_X) has codomain (U(EX)), not (X); the tagged value ((1,x)) is essential to its type.
- Naturality is an equality of functions (X\to U(EY)), so it must be checked at an arbitrary (x\in X).
- The equality follows from the action of (Ef) on tagged elements, not from treating (i_X) as an identity function.
