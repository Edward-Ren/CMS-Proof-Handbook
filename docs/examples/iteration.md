# Fixed-point calculations

*§6.1, pp. 57–59; Example 8.9, p. 83; official example exam, Fixed Points.*

## Exam functional on partial integer functions

**Setting.** \(P=[\mathbb Z,\mathbb Z_\bot]\) uses discrete \(\mathbb Z\) and flat \(\mathbb Z_\bot\), with pointwise order. The exam functional is

\[
f(h)(a)=
\begin{cases}
h(a-1)+a&a>0,\\
0&a\leq0,
\end{cases}
\]

where addition is strict: \(\bot+a=\bot\). Integers in the codomain abbreviate their injections into \(\mathbb Z_\bot\).

**Construction.** Start at \(h_0(a)=\bot\); put \(h_{k+1}=f(h_k)\). Induction gives, for \(k\geq1\),

\[
h_k(a)=
\begin{cases}
0&a\leq0,\\
a(a+1)/2&0<a<k,\\
\bot&a\geq k.
\end{cases}
\]

**Verification.** \(f\) is monotone pointwise. At each positive input it evaluates one fixed coordinate and applies a strict map between flat domains, which preserves chain suprema; at nonpositive inputs it is constant. Thus \(f\) is continuous.

By Kleene's theorem,

\[
\mu f(a)=\bigvee_kh_k(a)=
\begin{cases}0&a\leq0,\\a(a+1)/2&a>0.\end{cases}
\]

**Exam Answer.** “Each iteration defines one more positive input. Their pointwise supremum is the required least fixed point.”

## While-loop approximants

**Setting.** For the factorial loop in §6.1,

\[
f_c(w)(\sigma)=
\begin{cases}
\eta(\sigma)&\sigma(n)=0,\\
w(\sigma[x\mapsto\sigma(x)\sigma(n)][n\mapsto\sigma(n)-1])&\sigma(n)\neq0.
\end{cases}
\]

**Construction.** \(w_0=\bot,\ w_{k+1}=f_c(w_k)\). The first approximation terminates only when \(n=0\). Successive approximations admit successively more loop iterations.

**Result.** The supremum returns \(\eta(\sigma[x\mapsto\sigma(x)\sigma(n)!][n\mapsto0])\) for \(\sigma(n)\geq0\), and bottom for \(\sigma(n)<0\).

**Exam Answer.** “Finite approximations bound the number of loop iterations; the supremum includes every terminating computation.”

## Kleene star of a language

**Setting.** \(\operatorname{Lang}(A)=\mathcal P(A^*)\), ordered by inclusion.

**Construction.**

\[
f(L,U)=L\cup\{\varepsilon\}\cup\{vw\mid v,w\in U\},
\qquad S(L)=\mu(U\mapsto f(L,U)).
\]

**Verification.** Union gives chain suprema. Any two words used in concatenation occur together at some stage of an ascending chain, which proves continuity. The least fixed point contains \(L\) and the empty word and is closed under concatenation.

**Exam Answer.** “Kleene star is a parameterised least fixed point: the language \(L\) is the parameter, and \(U\) is the approximation.”
