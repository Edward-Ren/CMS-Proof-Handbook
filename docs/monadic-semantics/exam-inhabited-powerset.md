# Official Exam Question: Inhabited Powerset

<p class="exercise-meta">Example Exam Question, “Extension Systems” · Definition 12.1, Lecture 12, handwritten page 1</p>

## Motivation

The inhabited powerset represents a nonempty collection of possible outcomes.
Singleton insertion represents a pure result. Extending an outcome-producing
function takes the union of its results over all possible inputs.

## Original Question

1. Give the definition of an extension system.
2. Let \(P^{+} : \mathbf{Set} \to \mathbf{Set}\) be the inhabited powerset functor with \(P^{+}_0(X) = \{U \subseteq X\}\{U \text{ is inhabited}\}\) that is, it maps a set X to the set of all subsets with at least one element. Provide the structure for an extension system on P+.

!!! note "Original notation"

    The adjacent braces in \(P^{+}_0(X)\) above reproduce the teacher's HTML.
    Its accompanying sentence specifies the intended set
    \(\{U\subseteq X\mid U\ne\varnothing\}\).
    The subscript \(0\) denotes the object action of the functor.

## Definition / Theorem Statement

### Question 1: Standard Exam Answer

Let \(\mathcal C\) be a locally small category. An **extension system**
is a triple \((F,\eta,(-)^F)\) consisting of an endofunctor
\(F:\mathcal C\to\mathcal C\), a natural transformation
\(\eta:\operatorname{Id}_{\mathcal C}\Rightarrow F\), and a family

\[
(-)^F_{A,B}:\mathcal C(A,FB)\to\mathcal C(FA,FB)
\]

natural in \(A\) and \(B\), such that

\[
f^F\circ\eta_A=f,\qquad
(\eta_A)^F=\operatorname{id}_{FA},\qquad
(g^F\circ f)^F=g^F\circ f^F
\]

for every \(f:A\to FB\) and \(g:B\to FC\).
Explicitly, unit naturality is \(Fh\circ\eta_A=\eta_B\circ h\)
for \(h:A\to B\). Extension naturality is

\[
(Fb\circ f\circ a)^F=Fb\circ f^F\circ Fa
\]

for \(a:A'\to A\) and \(b:B\to B'\).

### Question 2: Given and Construction

For a set \(X\) and a function \(h:X\to Y\), the functor is

\[
P^+(X)=\{U\subseteq X\mid U\ne\varnothing\},
\qquad P^+(h)(U)=\{h(x)\mid x\in U\}.
\]

Inhabited means nonempty, with no finiteness restriction.
In particular \(P^+(\varnothing)=\varnothing\).
Define

\[
\eta_X:X\to P^+(X),\qquad \eta_X(x)=\{x\}.
\]

For \(f:X\to P^+(Y)\), define

\[
f^{P^+}:P^+(X)\to P^+(Y),\qquad
\boxed{f^{P^+}(U)=\bigcup_{x\in U}f(x).}
\]

The goal is to prove that these data form an extension system on \(\mathbf{Set}\).

## Notation and Types

| Expression | Meaning |
|---|---|
| \(x\in X\) | An individual input |
| \(U\in P^+(X)\) | A nonempty subset of inputs |
| \(f(x)\in P^+(Y)\) | A nonempty set of outputs, not an individual output |
| \(f^{P^+}(U)\in P^+(Y)\) | The union of the output sets for \(x\in U\) |
| \((- )^{P^+}_{X,Y}\) | A map \(\mathbf{Set}(X,P^+Y)\to\mathbf{Set}(P^+X,P^+Y)\) |

## Proof Sketch

Choose an input from the nonempty set \(U\), then an output from its nonempty
image, to prove well-definedness. Verify the unit and the first two laws
on singletons. The third law follows by flattening nested unions.
For extension naturality, expand direct images and unions on both sides.
Each equality of functions follows from equality at every input.

## Complete Formal Proof

??? proof "Question 2: full solution (supplementary derivation)"

    **Functor action.** A direct image \(P^+(h)(U)\) is a subset of \(Y\)
    and is nonempty because \(U\) contains some \(x\), hence its image contains
    \(h(x)\). Direct images satisfy

    \[
    P^+(\operatorname{id}_X)(U)=U,\qquad
    P^+(k\circ h)(U)=\{k(h(x))\mid x\in U\}
    =P^+(k)(P^+(h)(U)).
    \]

    This verifies the given functor action.

    **Step 1: well-definedness of the structure.** For every \(x\in X\),
    the singleton \(\{x\}\) is a nonempty subset of \(X\), so \(\eta_X\)
    has the required codomain. If \(X=\varnothing\), this is the unique
    function \(\varnothing\to\varnothing\).
    For \(U\in P^+(X)\), every \(f(x)\) with \(x\in U\) is a subset of
    \(Y\), so \(\bigcup_{x\in U}f(x)\subseteq Y\).
    Choose \(x_0\in U\). Since \(f(x_0)\ne\varnothing\), choose
    \(y_0\in f(x_0)\). Then
    \(y_0\in\bigcup_{x\in U}f(x)\), proving nonemptiness.
    Thus \(f^{P^+}\) is well-defined. No family of choices is required.

    **Step 2: unit naturality.** Let \(h:X\to Y\). At every \(x\in X\),

    \[
    (P^+(h)\circ\eta_X)(x)=P^+(h)(\{x\})
    =\{h(x)\}=\eta_Y(h(x))=(\eta_Y\circ h)(x).
    \]

    By pointwise equality, \(P^+(h)\circ\eta_X=\eta_Y\circ h\).

    **Step 3: first extension law.** For every \(x\in X\),

    \[
    \begin{aligned}
    (f^{P^+}\circ\eta_X)(x)
       &=f^{P^+}(\{x\})\\
       &=\bigcup_{a\in\{x\}}f(a)\\
       &=f(x).
    \end{aligned}
    \]

    The union has precisely the single indexed set \(f(x)\).
    Pointwise equality gives \(f^{P^+}\circ\eta_X=f\).

    **Step 4: second extension law.** For every \(U\in P^+(X)\),

    \[
    (\eta_X)^{P^+}(U)=\bigcup_{x\in U}\eta_X(x)
    =\bigcup_{x\in U}\{x\}=U.
    \]

    An element belongs to this union exactly when it equals some
    \(x\in U\). Hence \((\eta_X)^{P^+}=\operatorname{id}_{P^+(X)}\).

    **Step 5: third extension law.** Let \(f:X\to P^+(Y)\) and
    \(g:Y\to P^+(Z)\). Both sides below have type \(P^+(X)\to P^+(Z)\).
    At \(U\in P^+(X)\),

    \[
    \begin{aligned}
    (g^{P^+}\circ f)^{P^+}(U)
      &=\bigcup_{x\in U}g^{P^+}(f(x))
       =\bigcup_{x\in U}\bigcup_{y\in f(x)}g(y),\\
    (g^{P^+}\circ f^{P^+})(U)
      &=g^{P^+}\!\left(\bigcup_{x\in U}f(x)\right)
       =\bigcup_{y\in\bigcup_{x\in U}f(x)}g(y).
    \end{aligned}
    \]

    For every \(z\in Z\),

    \[
    \begin{aligned}
    z\in\bigcup_{x\in U}\bigcup_{y\in f(x)}g(y)
    &\iff \exists x\in U\ \exists y\in f(x):z\in g(y)\\
    &\iff \exists y\in\bigcup_{x\in U}f(x):z\in g(y)\\
    &\iff z\in\bigcup_{y\in\bigcup_{x\in U}f(x)}g(y).
    \end{aligned}
    \]

    The middle equivalence is the definition of membership in an indexed
    union. Set extensionality, followed by pointwise equality, proves
    \((g^{P^+}\circ f)^{P^+}=g^{P^+}\circ f^{P^+}\).

    **Step 6: extension naturality in both arguments.** Let
    \(a:X'\to X\), \(b:Y\to Y'\), and \(U'\in P^+(X')\).
    For a subset \(V\subseteq Y\), write \(b[V]=\{b(y)\mid y\in V\}\).
    The left side evaluates to

    \[
    (P^+(b)\circ f\circ a)^{P^+}(U')
      =\bigcup_{x'\in U'}b[f(a(x'))].
    \]

    The right side evaluates to

    \[
    \begin{aligned}
    (P^+(b)\circ f^{P^+}\circ P^+(a))(U')
      &=b\!\left[\bigcup_{x\in a[U']}f(x)\right]\\
      &=\bigcup_{x'\in U'}b[f(a(x'))].
    \end{aligned}
    \]

    To justify the last equality, an element \(y'\) belongs to its left
    side exactly when there exist \(x'\in U'\) and \(y\in f(a(x'))\)
    with \(b(y)=y'\). This is also the membership condition on its right
    side. It proves direct-image preservation of this union, including
    the case that \(a\) is not injective.
    Therefore

    \[
    (P^+(b)\circ f\circ a)^{P^+}
      =P^+(b)\circ f^{P^+}\circ P^+(a).
    \]

    Well-definedness, both naturality requirements, and all three laws
    have been proved. Consequently

    \[
    \boxed{(P^+,\eta,(-)^{P^+})\text{ is an extension system on }\mathbf{Set}.}
    \]

## Common Mistakes

- \(x\) is an element; \(U\) and \(f(x)\) are sets.
- Inhabited subsets may be infinite.
- Extension uses **union**; intersection could be empty.
- A solution must specify \(\eta\) and \(f^{P^+}\), not merely list the laws.
- Naturality of \(\eta\) and naturality of extension are separate checks.
- Equality at one input does not establish a function equality: the input must be arbitrary.
