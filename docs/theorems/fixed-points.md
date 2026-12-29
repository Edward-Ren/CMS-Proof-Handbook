# Fixed-point and domain theorems

## Kleene's Fixed-Point Theorem

*Theorem 6.12, printed p. 64.*

**Assumptions.** \(P\) is a based \(\omega\)CPO and \(f:P\to P\) is continuous.

**Conclusion.**

\[
\mu f=\bigvee_{n\geq0}f^n(\bot).
\]

In the textbook, “least fixed point” means the **least pre-fixed point**, where \(f(x)\leq x\). Lemma 6.6, p. 60, proves this least pre-fixed point is fixed.

Explicitly, \(\mu f\) is itself pre-fixed and is below every pre-fixed point. For a monotone \(f\), \(f(\mu f)\leq\mu f\) implies \(f(f(\mu f))\leq f(\mu f)\); hence \(f(\mu f)\) is pre-fixed. Leastness gives the reverse inequality \(\mu f\leq f(\mu f)\).

??? note "Proof sketch: reproduce these four steps"

    1. Put \(x_0=\bot,\ x_{n+1}=f(x_n)\). Bottom and monotonicity imply \(x_n\leq x_{n+1}\) by induction.
    2. Chain completeness gives \(u=\bigvee_nx_n\).
    3. Continuity and invariance under dropping the first chain element give

        \[
        f(u)=\bigvee_nf(x_n)=\bigvee_nx_{n+1}=u.
        \]

    4. If \(f(y)\leq y\), induction gives \(x_n\leq y\): the base case uses bottom and the step uses \(f(x_n)\leq f(y)\leq y\). Thus \(u\leq y\).

**Exam Answer.** “Every continuous endomap on a based \(\omega\)CPO has a least fixed point, obtained as the supremum of its iterates from bottom.”

**Do not omit.** Chain completeness supplies the supremum; continuity makes it fixed; induction makes it least. A strict \(f\) has \(\mu f=\bot\).

## Function spaces and products

*Theorems 7.5, 7.10 and 8.6; pp. 69, 71–72, 79–80.*

**Assumptions and conclusion.** If \(P\) is a poset and \(Q\) an \(\omega\)CPO, monotone maps \([P,Q]\) form an \(\omega\)CPO. If both are \(\omega\)CPOs, continuous maps \([P,Q]_c\) also do. Suprema are pointwise; bottom exists when \(Q\) has bottom. Products take suprema componentwise.

??? note "Proof sketch: continuous function space"

    1. Define \(h(x)=\bigvee_nf_n(x)\); compare at each \(x\) to prove monotonicity, upper-bound and leastness properties.
    2. For a chain \(x_k\), continuity of each \(f_n\) gives \(h(\bigvee_kx_k)=\bigvee_n\bigvee_k f_n(x_k)\).
    3. Exchange the two suprema using Lemma 8.3, then obtain \(\bigvee_kh(x_k)\).
    4. The constant-bottom map is continuous and below every map.

## Joint continuity

*Lemma 8.3 and Theorem 8.4, pp. 76–78.*

**Assumptions.** \(P,Q,R\) are \(\omega\)CPOs and \(f:P\times Q\to R\) is monotone.

**Conclusion.** \(f\) is continuous iff it is continuous in each argument separately, equivalently both transposes are continuous as maps into the appropriate pointwise function spaces.

**Essential identity.** For a monotone \(c:\omega\times\omega\to R\),

\[
\bigvee_n\bigvee_kc(n,k)
=\bigvee_k\bigvee_nc(n,k)
=\bigvee_mc(m,m).
\]

**Proof sketch.** Each \((n,k)\) is bounded by the diagonal index \(m=\max(n,k)\). Thus the three sets of values have the same upper bounds. Uniqueness of suprema gives the identity.

## Parameterised fixed points

*Theorem 8.8, p. 82; Lemma 13.1, p. 136.*

**Assumptions.** \(P\) is an \(\omega\)CPO, \(Q\) a based \(\omega\)CPO, and \(f:P\times Q\to Q\) continuous.

**Conclusion.** The function \(\operatorname{fix}(f):P\to Q\), \(x\mapsto\mu(y\mapsto f(x,y))\), is continuous and satisfies

\[
\operatorname{fix}(f)(x)=f(x,\operatorname{fix}(f)(x)).
\]

For continuous \(g:R\to P\),

\[
\operatorname{fix}(f\circ(g\times\operatorname{id}_Q))
=\operatorname{fix}(f)\circ g.
\]

??? note "Proof sketch"

    1. Kleene's theorem defines each parameter's least fixed point.
    2. If \(x\leq x'\), the fixed point at \(x'\) is pre-fixed for \(f(x,-)\); leastness gives monotonicity.
    3. For a parameter chain \(c_n\), continuity of \(f\) makes \(\bigvee_n\operatorname{fix}(f)(c_n)\) fixed at \(\bigvee_nc_n\). Leastness gives one inequality; monotonicity gives the other.
    4. Naturality follows pointwise because both sides use the same endomap \(y\mapsto f(g(r),y)\).
