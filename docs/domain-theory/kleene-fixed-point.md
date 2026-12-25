# Kleene Fixed-Point Theorem

<small>Exercise E6.3, Lemmas 6.3 and 6.11, Theorem 6.12 · Printed pp. 58–64 · PDF viewer pp. 68–74 · Textbook v0.13.16</small>

## Definitions and notation

Let

\[
\omega=(\mathbb N,\leq).
\]

For a poset \((P,\leq_P)\), define

\[
[\omega,P]=\{c:\omega\to P\mid c\text{ is monotone}\}.
\]

Thus \(P\) is the poset whose elements are being approximated, while
\([\omega,P]\) is the set of monotone maps from \(\omega\) to \(P\). We write

\[
c_n=c(n)\in P.
\]

An individual \(c\in[\omega,P]\) is a chain, and \(c_n\) is one element of
that chain. A chain need not start at the least element of \(P\). The pointwise
order on \([\omega,P]\) is

\[
c\leq c'
\quad\Longleftrightarrow\quad
\forall n\in\mathbb N,\ c_n\leq_P c'_n.
\]

If every chain has a least upper bound, then the supremum operation has type

\[
\sup:[\omega,P]\to P.
\]

An element \(u\in P\) is an upper bound of a chain \(c\) when

\[
\forall n\in\mathbb N,quad c_n\leq_Pu.
\]

The supremum \(\sup c\) is the least upper bound: it is an upper bound of
\(c\), and every upper bound \(u\) satisfies

\[
(\forall n\in\mathbb N, c_n\leq_Pu)
\quad\Longrightarrow\quad
\sup c\leq_Pu.
\]

An \(\omega\)CPO is a poset in which every chain has a supremum. A monotone
map \(f:P\to Q\) is continuous when it preserves suprema of chains:

\[
f(\sup c)=\sup_{n\in\mathbb N}f(c_n).
\]

Monotonicity compares individual elements, whereas continuity compares the
image of an entire chain with the supremum of its image chain. For a monotone
map \(f:P\to Q\), the induced map on chains is

\[
f_*:[\omega,P]\to[\omega,Q],
\qquad
(f_*c)_n=f(c_n).
\]

!!! note "数学要点"

    链是按自然数编号的单调逼近过程。上界只需要高于链中的每一项，
    而上确界还必须低于所有上界。连续性正是保持这种上确界的性质。

## Exercise E6.3: Characterisation of chains

### Original Question

!!! note "Exercise E6.3"

    Prove that a map \(c:\mathbb N\to P\) is a chain if and only if
    \(c(n)\leq_Pc(n+1)\) for all \(n\in\mathbb N\).

### Given / Assumptions

Let \((P,\leq_P)\) be a poset and let \(c:\mathbb N\to P\). Write
\(c_n=c(n)\). We must prove the equivalence

\[
c\text{ is monotone}
\quad\Longleftrightarrow\quad
\forall n\in\mathbb N,\ c_n\leq_Pc_{n+1}.
\]

### Proof Sketch

The forward implication uses \(n\leq n+1\). For the converse, write
\(m=n+k\) and use induction on \(k\) to extend adjacent inequalities to
\(c_n\leq_Pc_m\).

### Complete Proof

???+ proof "Adjacent inequalities characterise chains"

    **Forward direction.** Suppose that \(c\) is a chain. By definition,
    \(c:\omega\to P\) is monotone, so

    \[
    n\leq m\quad\Longrightarrow\quad c_n\leq_Pc_m.
    \]

    Taking \(m=n+1\) gives

    \[
    c_n\leq_Pc_{n+1}
    \qquad(n\in\mathbb N).
    \]

    **Backward direction.** Suppose that

    \[
    c_n\leq_Pc_{n+1}
    \qquad(n\in\mathbb N).
    \]

    To prove that \(c\) is monotone, let \(n,m\in\mathbb N\) with
    \(n\leq m\). There is some \(k\in\mathbb N\) such that \(m=n+k\). We
    prove by induction on \(k\) that

    \[
    c_n\leq_Pc_{n+k}.
    \]

    For \(k=0\), reflexivity gives

    \[
    c_n\leq_Pc_n.
    \]

    Now assume the induction hypothesis
    \(c_n\leq_Pc_{n+k}\). By the assumed adjacent inequality at index
    \(n+k\),

    \[
    c_{n+k}\leq_Pc_{n+k+1}.
    \]

    Hence transitivity gives

    \[
    c_n\leq_Pc_{n+k}\leq_Pc_{n+k+1},
    \qquad\text{so}\qquad
    c_n\leq_Pc_{n+k+1}.
    \]

    The induction proves \(c_n\leq_Pc_{n+k}=c_m\). Therefore \(c\) is
    monotone and hence is a chain.

    Thus a map \(c:\mathbb N\to P\) is a chain exactly when every term is
    below the next term.

!!! note "数学要点"

    相邻项之间的不等式通过数学归纳法、反身性和传递性，推出任意两项
    之间的不等式。

## Lemma 6.3: Construction of the iteration chain

### Original Question

!!! note "Lemma 6.3"

    Let \(f:P\to P\) be a monotone map on a based poset \(P\). The map
    \(\hat f\) defined inductively by \(\hat f_0=\bot_P\) and
    \(\hat f_{n+1}=f(\hat f_n)\) for all \(n\in\mathbb N\) is an \(\omega\)-chain.
    Moreover, it fulfils the following equation:

    \[
    d\hat f=f_*\hat f.
    \]

### Given / Assumptions

Let \((P,\leq_P,\bot_P)\) be a based poset and let

\[
f:P\to P
\]

be monotone. Define the iteration map

\[
\hat f:\omega\to P
\]

recursively by

\[
\hat f_0=\bot_P,
\qquad
\hat f_{n+1}=f(\hat f_n).
\]

The notation distinguishes the original function \(f:P\to P\) from the map
\(\hat f:\omega\to P\). In fact,

\[
\hat f_n=f^n(\bot_P),
\]

where \(f^n\) denotes the \(n\)-fold iterate of \(f\).

For a chain \(c\in[\omega,P]\), define the shift operator

\[
d:[\omega,P]\to[\omega,P],
\qquad
(dc)_n=c_{n+1}.
\]

The shift removes the first element and reindexes the remaining chain. It is
well-defined because, if \(n\leq m\), then \(n+1\leq m+1\), so
\(c_{n+1}\leq_Pc_{m+1}\).

If \(f:P\to Q\) is monotone, pointwise application gives

\[
f_*:[\omega,P]\to[\omega,Q],
\qquad
(f_*c)_n=f(c_n).
\]

Here \(f\) acts on one element, \(f_*\) acts on one entire chain, and (d)
shifts one entire chain.

### Proof Sketch

By Exercise E6.3, it is enough to prove
\(\hat f_n\leq_P\hat f_{n+1}\) for every \(n\). The bottom element gives the
base case, and monotonicity of \(f\) gives the induction step. The equation
\(d\hat f=f_*\hat f\) follows by comparing their values at each index.

### Complete Proof

???+ proof "The iteration sequence is a chain"

    **Chain property.** By Exercise E6.3, it suffices to prove

    \[
    \hat f_n\leq_P\hat f_{n+1}
    \qquad(n\in\mathbb N).
    \]

    We argue by induction on \(n\). In the base case,

    \[
    \hat f_0=\bot_P
    \leq_P f(\bot_P)=\hat f_1,
    \]

    because \(\bot_P\) is the least element of \(P\).

    For the induction step, assume
    \(\hat f_n\leq_P\hat f_{n+1}\). Since \(f\) is monotone,

    \[
    \begin{aligned}
    \hat f_{n+1}
    &=f(\hat f_n)\\
    &\leq_P f(\hat f_{n+1})\\
    &=\hat f_{n+2}.
    \end{aligned}
    \]

    Therefore \(\hat f_n\leq_P\hat f_{n+1}\) for every \(n\), and Exercise
    E6.3 implies that \(\hat f\in[\omega,P]\).

    **Equality of shifted and pointwise-applied chains.** The two sides have
    the same type:

    \[
    d\hat f\in[\omega,P],
    \qquad
    f_*\hat f\in[\omega,P].
    \]

    For every \(n\in\mathbb N\),

    \[
    \begin{aligned}
    (d\hat f)_n
    &=\hat f_{n+1}&&\text{by the definition of }d\\
    &=f(\hat f_n)&&\text{by the recursive definition of }\hat f\\
    &=(f_*\hat f)_n&&\text{by the definition of }f_*.
    \end{aligned}
    \]

    The two maps are equal pointwise. Hence

    \[
    \boxed{d\hat f=f_*\hat f}.
    \]

<div class="object-flow iteration-flow" role="img" aria-label="The iteration chain starts at the bottom element and applies f at each step">
  <div class="flow-box"><strong>\(\hat f_0=\bot_P\)</strong><br><span>bottom element</span></div>
  <div class="flow-arrow">\(\xrightarrow{\ f\ }\)</div>
  <div class="flow-box"><strong>\(\hat f_1=f(\bot_P)\)</strong><br><span>first approximation</span></div>
  <div class="flow-arrow">\(\xrightarrow{\ f\ }\)</div>
  <div class="flow-box"><strong>\(\hat f_2=f(\hat f_1)\)</strong><br><span>second approximation</span></div>
  <div class="flow-arrow">\(\xrightarrow{\ f\ }\)</div>
  <div class="flow-box"><strong>\(\cdots\)</strong><br><span>the chain \(\hat f\)</span></div>
</div>

## Lemma 6.11: Properties of supremum

### Original Question

!!! note "Lemma 6.11"

    If \(P\) is an \(\omega\)CPO, then the supremum induces a monotone map
    \(\sup:[\omega,P]\to P\). For any other \(\omega\)CPO \(Q\) and a
    continuous map \(f:P\to Q\), the following two diagrams commute.

### Given / Assumptions

Let \(P\) and \(Q\) be \(\omega\)CPOs. The supremum maps are

\[
\sup_P:[\omega,P]\to P,
\qquad
\sup_Q:[\omega,Q]\to Q.
\]

Let \(f:P\to Q\) be continuous, and let

\[
f_*:[\omega,P]\to[\omega,Q]
\]

be pointwise application. For readability, write both supremum maps as
\(\sup\) when their codomain is clear.

### Proof Sketch

Monotonicity of \(\sup\) follows by showing that \(\sup c'\) is an upper
bound of \(c\) whenever \(c\leq c'\). The left diagram is exactly the
definition of continuity. For the right diagram, \(\sup(dc)\) is an upper
bound of \(c\), while \(\sup c\) is an upper bound of \(dc\). Leastness and
anti-symmetry then give equality.

### Complete Proof

???+ proof "Supremum monotonicity and the two commuting diagrams"

    **Supremum is monotone.** Suppose \(c,c'\in[\omega,P]\) and
    \(c\leq c'\) in the pointwise order. Then

    \[
    c_n\leq_Pc'_n
    \qquad(n\in\mathbb N).
    \]

    Since \(\sup c'\) is an upper bound of \(c'\),
    \(c'_n\leq_P\sup c'\) for every \(n\). By transitivity,

    \[
    c_n\leq_Pc'_n\leq_P\sup c'.
    \]

    Thus \(\sup c'\) is an upper bound of \(c\). Since \(\sup c\) is the
    least upper bound of \(c\),

    \[
    \boxed{\sup c\leq_P\sup c'}.
    \]

    Hence \(\sup:[\omega,P]\to P\) is monotone.

    **Left diagram: continuity.** The two paths from \([\omega,P]\) to \(Q\)
    are

    \[
    c\xrightarrow{f_*}f_*c\xrightarrow{\sup_Q}\sup_Q(f_*c)
    \]

    and

    \[
    c\xrightarrow{\sup_P}\sup_Pc\xrightarrow{f}f(\sup_Pc).
    \]

    Because \(f\) is continuous, its defining property is

    \[
    f(\sup_Pc)=\sup_Q(f_*c).
    \]

    Therefore

    \[
    \boxed{f\circ\sup_P=\sup_Q\circ f_*},
    \]

    so the left diagram commutes.

    <div class="commutative-svg" role="img" aria-label="Left commutative diagram: supremum followed by f equals pointwise application f star followed by supremum">
      <svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" role="presentation">
        <defs>
          <marker id="left-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor" />
          </marker>
        </defs>
        <rect class="diagram-node" x="48" y="42" width="205" height="56" rx="8" />
        <rect class="diagram-node" x="387" y="42" width="205" height="56" rx="8" />
        <rect class="diagram-node" x="48" y="176" width="205" height="56" rx="8" />
        <rect class="diagram-node" x="387" y="176" width="205" height="56" rx="8" />
        <line class="diagram-line" x1="253" y1="70" x2="387" y2="70" marker-end="url(#left-arrow)" />
        <line class="diagram-line" x1="150" y1="98" x2="150" y2="176" marker-end="url(#left-arrow)" />
        <line class="diagram-line" x1="490" y1="98" x2="490" y2="176" marker-end="url(#left-arrow)" />
        <line class="diagram-line" x1="253" y1="204" x2="387" y2="204" marker-end="url(#left-arrow)" />
        <text class="diagram-label" x="320" y="53" text-anchor="middle">f_*</text>
        <text class="diagram-label" x="119" y="142" text-anchor="middle">sup</text>
        <text class="diagram-label" x="459" y="142" text-anchor="middle">sup</text>
        <text class="diagram-label" x="320" y="188" text-anchor="middle">f</text>
        <text class="diagram-object" x="150" y="77" text-anchor="middle">[ω, P]</text>
        <text class="diagram-object" x="490" y="77" text-anchor="middle">[ω, Q]</text>
        <text class="diagram-object" x="150" y="211" text-anchor="middle">P</text>
        <text class="diagram-object" x="490" y="211" text-anchor="middle">Q</text>
      </svg>
    </div>

    **Right diagram: shift invariance.** Let \(c\in[\omega,P]\). Since
    \(c\) is a chain, for every \(n\in\mathbb N\),

    \[
    c_n\leq_Pc_{n+1}=(dc)_n\leq_P\sup(dc).
    \]

    The first inequality is chain monotonicity, the equality is the definition
    of \(d\), and the last inequality is the upper-bound property of
    \(\sup(dc)\). Thus \(\sup(dc)\) is an upper bound of \(c\), and therefore

    \[
    \sup c\leq_P\sup(dc).
    \]

    Conversely,

    \[
    (dc)_n=c_{n+1}\leq_P\sup c
    \qquad(n\in\mathbb N),
    \]

    so \(\sup c\) is an upper bound of \(dc\). By leastness of \(\sup(dc)\),

    \[
    \sup(dc)\leq_P\sup c.
    \]

    Anti-symmetry gives

    \[
    \boxed{\sup(dc)=\sup c}.
    \]

    Since this holds for every \(c\in[\omega,P]\),

    \[
    \boxed{\sup\circ d=\sup}.
    \]

    Hence the right diagram commutes.

    <div class="commutative-svg" role="img" aria-label="Right commutative diagram: shifting a chain and taking its supremum gives the same result as taking its supremum directly">
      <svg viewBox="0 0 640 285" xmlns="http://www.w3.org/2000/svg" role="presentation">
        <defs>
          <marker id="right-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor" />
          </marker>
        </defs>
        <rect class="diagram-node" x="48" y="42" width="205" height="56" rx="8" />
        <rect class="diagram-node" x="387" y="42" width="205" height="56" rx="8" />
        <rect class="diagram-node" x="217" y="207" width="205" height="56" rx="8" />
        <line class="diagram-line" x1="253" y1="70" x2="387" y2="70" marker-end="url(#right-arrow)" />
        <line class="diagram-line" x1="150" y1="98" x2="281" y2="207" marker-end="url(#right-arrow)" />
        <line class="diagram-line" x1="490" y1="98" x2="359" y2="207" marker-end="url(#right-arrow)" />
        <text class="diagram-label" x="320" y="53" text-anchor="middle">d</text>
        <text class="diagram-label" x="198" y="153" text-anchor="middle">sup</text>
        <text class="diagram-label" x="442" y="153" text-anchor="middle">sup</text>
        <text class="diagram-object" x="150" y="77" text-anchor="middle">[ω, P]</text>
        <text class="diagram-object" x="490" y="77" text-anchor="middle">[ω, P]</text>
        <text class="diagram-object" x="320" y="242" text-anchor="middle">P</text>
      </svg>
    </div>

!!! note "数学要点"

    左图表达连续性，右图表达删除递增链的第一项不会改变上确界。
    右图的证明必须分别使用两次最小上界性质，最后再使用反对称性。

## Theorem 6.12: Kleene's Fixed-Point Theorem

### Original Question

!!! note "Theorem 6.12: Kleene's Fixed Point Theorem"

    Let \(P\) be a based \(\omega\)CPO and \(f:P\to P\) a continuous map.
    Then \(f\) has a least fixed point that is characterised by
    \(\mu f=\sup\hat f\), using the chain constructed in lemma 6.3.

### Given / Assumptions

Let \((P,\leq_P,\bot_P)\) be a based \(\omega\)CPO and let

\[
f:P\to P
\]

be continuous. Let \(\hat f\) be the iteration chain from Lemma 6.3:

\[
\hat f_0=\bot_P,
\qquad
\hat f_{n+1}=f(\hat f_n).
\]

Because \(P\) is an \(\omega\)CPO and \(\hat f\in[\omega,P]\), its supremum
exists. Define

\[
\mu f=\sup\hat f
       =\sup_{n\in\mathbb N}f^n(\bot_P).
\]

A point \(x\in P\) is **pre-fixed** when \(f(x)\leq_Px\). Every fixed point
is pre-fixed, because \(f(x)=x\) implies \(f(x)\leq_Px\).

### Proof Sketch

Lemma 6.3 provides the iteration chain. The left diagram of Lemma 6.11 moves
\(f\) through the supremum, Lemma 6.3 replaces pointwise application by the
shift, and the right diagram removes the shift. This proves that \(\sup\hat f\)
is fixed. To prove leastness, show by induction that the iteration chain is
below every pre-fixed point.

### Complete Proof

???+ proof "Kleene's fixed-point construction"

    **Existence of the supremum.** By Lemma 6.3,
    \(\hat f\in[\omega,P]\). Since \(P\) is an \(\omega\)CPO,
    \(\sup\hat f\) exists. Thus

    \[
    \mu f=\sup\hat f
    \]

    is well-defined.

    **Fixed-point property.** Using the definition of \(\mu f\), continuity of
    \(f\), Lemma 6.3, and the shift invariance from Lemma 6.11, we obtain

    \[
    \begin{aligned}
    f(\mu f)
    &=f(\sup\hat f)
      &&\text{by the definition of }\mu f\\
    &=\sup(f_*\hat f)
      &&\text{by continuity of }f\text{ and the left diagram of Lemma 6.11}\\
    &=\sup(d\hat f)
      &&\text{because }d\hat f=f_*\hat f\text{ by Lemma 6.3}\\
    &=\sup\hat f
      &&\text{by }\sup\circ d=\sup\text{ from Lemma 6.11}\\
    &=\mu f
      &&\text{by the definition of }\mu f.
    \end{aligned}
    \]

    Therefore

    \[
    \boxed{f(\mu f)=\mu f},
    \]

    so \(\mu f\) is a fixed point of \(f\).

    **Leastness.** Let \(x\in P\) be any pre-fixed point of \(f\). Thus

    \[
    f(x)\leq_Px.
    \]

    We prove by induction on \(n\) that

    \[
    \hat f_n\leq_Px
    \qquad(n\in\mathbb N).
    \]

    In the base case, the bottom-element property gives

    \[
    \hat f_0=\bot_P\leq_Px.
    \]

    For the induction step, assume \(\hat f_n\leq_Px\). By monotonicity of
    \(f\), the induction hypothesis, and the fact that \(x\) is pre-fixed,

    \[
    \begin{aligned}
    \hat f_{n+1}
    &=f(\hat f_n)\\
    &\leq_P f(x)\\
    &\leq_P x.
    \end{aligned}
    \]

    Hence \(\hat f_n\leq_Px\) for every \(n\), so \(x\) is an upper bound of
    \(\hat f\). By the least-upper-bound property,

    \[
    \mu f=\sup\hat f\leq_Px.
    \]

    This holds for every pre-fixed point \(x\). In particular, it holds for
    every fixed point. Since \(\mu f\) is itself fixed, it is the least fixed
    point of \(f\), and in fact the least pre-fixed point:

    \[
    \boxed{\mu f=\sup_{n\in\mathbb N}f^n(\bot_P)\text{ is the least fixed point of }f.}
    \]

!!! note "数学要点"

    Kleene 定理先把从底元素开始的迭代链取上确界，再证明这个上确界是
    不动点。对任意前不动点进行归纳，就能证明它是所有不动点中最小的。

## Proof dependencies

<div class="object-flow dependency-flow" role="img" aria-label="Proof dependencies from Exercise E6.3 through Lemma 6.3 and Lemma 6.11 to Kleene's theorem">
  <div class="flow-box"><strong>E6.3</strong><br><span>Adjacent inequalities<br>characterise chains</span></div>
  <div class="flow-arrow">\(\Longrightarrow\)</div>
  <div class="flow-box"><strong>Lemma 6.3</strong><br><span>Construct \(\hat f\)<br>and prove \(d\hat f=f_*\hat f\)</span></div>
  <div class="flow-arrow">\(\Longrightarrow\)</div>
  <div class="flow-box"><strong>Lemma 6.11</strong><br><span>Move \(f\) through \(\sup\)<br>and remove \(d\)</span></div>
  <div class="flow-arrow">\(\Longrightarrow\)</div>
  <div class="flow-box"><strong>Theorem 6.12</strong><br><span>\(\mu f=\sup\hat f\)</span></div>
</div>

The dependencies are used in this order:

1. Exercise E6.3 turns adjacent inequalities into the chain property.
2. Lemma 6.3 constructs the iteration chain and identifies its shift with
   pointwise application of \(f\).
3. Lemma 6.11 moves continuous maps through suprema and proves shift
   invariance.
4. Theorem 6.12 combines these identities to obtain and minimise the fixed
   point.

## Exam revision summary

| Technique | Where It Is Used |
| --- | --- |
| Monotonicity | Construction of the iteration chain and leastness |
| Reflexivity | Base case of Exercise E6.3 |
| Transitivity | Chain characterisation and supremum proofs |
| Pointwise equality | Proving (d\hat f=f_*\hat f) |
| Continuity | Left commutative diagram |
| Least upper bound | Supremum properties and leastness |
| Anti-symmetry | Shift invariance |
| Mathematical induction | Chain construction and leastness |
| Bottom element | Initial element of the iteration chain |

The four identities to remember are

\[
\hat f_{n+1}=f(\hat f_n),
\]

\[
d\hat f=f_*\hat f,
\]

\[
f\circ\sup=\sup\circ f_* ,
\]

\[
\sup\circ d=\sup.
\]

Together they give the final construction

\[
\boxed{\mu f=\sup_{n\in\mathbb N}f^n(\bot_P)}.
\]
