# Denotational models and logical relations

*§13.1–13.3, pp. 133–143.*

## Type and term interpretation

**Definition and Types.**

\[
\begin{aligned}
\llbracket\mathbf N\rrbracket&=\mathbb N_\bot,\\
\llbracket A\times B\rrbracket&=\llbracket A\rrbracket\times\llbracket B\rrbracket,\\
\llbracket A\to B\rrbracket&=[\llbracket A\rrbracket,\llbracket B\rrbracket]_c,\\
D(\Gamma,x:A)&=D\Gamma\times\llbracket A\rrbracket,\qquad D\bullet=1.
\end{aligned}
\]

A judgement \(\Gamma\vdash t:A\) denotes a continuous map \(\llbracket t\rrbracket:D\Gamma\to\llbracket A\rrbracket\).

**Laws.** Variables are projections; pairing uses products; application uses evaluation; abstraction uses currying:

\[
\begin{aligned}
\llbracket ts\rrbracket&=\operatorname{ev}\circ\langle\llbracket t\rrbracket,\llbracket s\rrbracket\rangle,\\
\llbracket\lambda x.t\rrbracket&=\llbracket t\rrbracket^\flat,\\
\llbracket\mathbf{fix}\ x.t\rrbracket(\gamma)&=\mu(u\mapsto\llbracket t\rrbracket(\gamma,u)).
\end{aligned}
\]

Successor and predecessor are strict extensions on \(\mathbb N_\bot\); \(\mathbf{if0}\) returns bottom when its test is bottom.

**Example.** \(\llbracket\Omega_A\rrbracket=\bot_{\llbracket A\rrbracket}\).

**Exam Answer.** “Contexts denote products, functions denote continuous maps, and recursion denotes parameterised least fixed points.”

## Logical approximation relation

**Definition.** The textbook relates semantic elements to closed terms by \(d\triangleleft_A t\). Its clauses (p. 139) are

\[
d\triangleleft_{\mathbf N}t
\iff d=\bot\ \text{or}\ \exists n,\ d=\eta(n)\land t\Downarrow_{\mathbf N}n;
\]

\[
d\triangleleft_{A\times B}t
\iff
\pi_1d\triangleleft_A\mathbf{fst}\ t
\ \land\
\pi_2d\triangleleft_B\mathbf{snd}\ t;
\]

\[
d\triangleleft_{A\to B}t
\iff
\forall u,s,\ u\triangleleft_A s
\Longrightarrow d(u)\triangleleft_B ts.
\]

For environments, \(d\triangleleft_\Gamma\sigma\) means the relation holds at each variable.

**Exam Answer.** “A logical relation is defined by induction on types. At function types it tests related arguments, giving an induction hypothesis strong enough for application.”

## Fundamental property and its limitation

Lemma 13.10 (pp. 141–142) states

\[
d\triangleleft_\Gamma\sigma
\ \Longrightarrow\
\llbracket t\rrbracket(d)\triangleleft_A t[\sigma].
\]

Its proof uses induction on typing, the function clause for application, and closure under bottom and chain suprema for recursion (Lemma 13.8).

**Source warning.** The strict product evaluation in Figure 11.4 is inconsistent with the ordinary product denotation used here. Consequently the claimed fundamental property and resulting adequacy need that issue resolved. These are textbook statements, not unqualified validated results for the printed rules. [See the precise conflict](../quick/source-notes.md).

## Full abstraction and parallel or

**Construction.** Section 13.3 defines a continuous operation with

\[
\operatorname{por}(x)(y)=
\begin{cases}
\eta(0)&x=\eta(0)\text{ or }y=\eta(0),\\
\eta(1)&x=\eta(n),\,y=\eta(m),\ n,m>0,\\
\bot&\text{otherwise}.
\end{cases}
\]

In particular it returns zero when either input is zero, even if the other is bottom. Sequential \(\lambda_Y\) cannot implement this behaviour.

**Conclusion in the source.** The model distinguishes higher-order tests \(t_0,t_1:(\mathbf N\to\mathbf N\to\mathbf N)\to\mathbf N\) using \(\operatorname{por}\), although source contexts cannot distinguish them. Section 13.3 uses this to explain failure of full abstraction; it refers out for the sequentiality argument.

**Exam Answer.** “A semantic function space may contain parallel behaviour unavailable to the language. Contextual equivalence can then identify programs with different denotations.”
