# Pushforwards and subdistribution chains

*Problems 2.3(b–c), pp. 21–22; 3.4(a), p. 31; 5.2, pp. 54–55; 6.1, p. 65.*

## Distribution functor

**Setting and types.** For \(f:X\to Y\),

\[
Df:DX\to DY,\qquad p\in DX,\qquad
(Df)(p)(y)=\sum_{x\in f^{-1}(\{y\})}p(x).
\]

The fibre \(f^{-1}(\{y\})=\{x\in X\mid f(x)=y\}\) contains all inputs mapped to \(y\). First find those inputs, then add their original probabilities \(p(x)\). Preimage does not require invertibility.

**Well-definedness.** The support is contained in the finite set \(f^\to(\operatorname{supp}(p))\). The fibres partition \(X\), so

\[
\sum_y(Df)(p)(y)=\sum_xp(x)=1.
\]

All summands are nonnegative; each output probability is therefore at most one.

**Functor laws.** Identity fibres are singletons. For \(g:Y\to Z\),

\[
\begin{aligned}
(Dg)(Df(p))(z)
&=\sum_{y:g(y)=z}\ \sum_{x:f(x)=y}p(x)\\
&=\sum_{x:g(f(x))=z}p(x)
=D(g\circ f)(p)(z).
\end{aligned}
\]

**Exam Answer.** “Pushforward combines the mass of all inputs having the same output.”

## Dirac naturality

**Construction.** \(\eta_X(x)=\delta_x\).

**Verification.**

\[
(Df)(\delta_x)(y)=
\begin{cases}1&f(x)=y,\\0&f(x)\neq y,\end{cases}
=\delta_{f(x)}(y).
\]

Hence \(Df\circ\eta_X=\eta_Y\circ f\). The equality is between maps \(X\to DY\), checked at \(x\), then at \(y\).

## Subdistribution pushforward and order

**Construction.** The same fibre formula defines \(Sf:SX\to SY\). The image of a countable support is countable. Regrouping nonnegative summands preserves the convergent total mass, so the result lies in \(SY\).

**Exact order in Problem 5.2(d).**

\[
\rho\leq\gamma
\iff
\operatorname{supp}(\rho)\subseteq\operatorname{supp}(\gamma)
\ \land\
\forall x\in\operatorname{supp}(\rho),\ \rho(x)=\gamma(x).
\]

This permits new support points, but no change to existing positive probabilities. It is not the ordinary real-valued pointwise order.

**Verification.** Reflexivity and transitivity follow from inclusion and equality. For antisymmetry, both inclusions give equal supports; the functions agree there, and both vanish outside. The zero function has empty support and lies below every subdistribution, since its equality condition is vacuous.

**Source caveat.** \(S\) is a functor on sets, but this order does not in general make every pushforward monotone: newly added support can contribute to an output already carrying positive mass. The stronger claim in part (f) is problematic; see [source notes](../quick/source-notes.md).

## Suprema of chains

**Setting.** Let \(\rho_0\leq\rho_1\leq\cdots\) in the preceding order. Once a point has positive mass, that value never changes.

**Construction.** Put \(U=\bigcup_n\operatorname{supp}(\rho_n)\); define \(\rho(x)\) to be its first positive value for \(x\in U\), and zero otherwise.

??? note "Proof sketch: Problem 6.1"

    1. Stability of positive values makes \(\rho\) well defined.
    2. \(U\) is countable under the usual countable-union principle for countable sets; that choice convention is recorded in the source notes.
    3. Every finite subset of \(U\) lies in one stage's support. Its mass is therefore at most one, so the nonnegative sum over \(U\) converges with mass at most one.
    4. Every \(\rho_n\leq\rho\). Any upper bound must contain \(U\) and agree on it, hence lies above \(\rho\).

**Exam Answer.** “The supremum accumulates the supports and keeps each probability at its stable value.”
