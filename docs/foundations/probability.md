# Distributions and support

*Problem 2.3, pp. 21–22; Problems 3.4, p. 31, and 5.2, pp. 54–55.*

## Finite distributions

**Definition.** A finite distribution on \(X\) is a function \(p:X\to[0,1]\) with finite support and total probability one:

\[
\operatorname{supp}(p)=\{x\in X\mid p(x)\neq0\},
\qquad \sum_{x\in\operatorname{supp}(p)}p(x)=1.
\]

**Notation and Types.** \(DX\) is a set of functions. Thus \(x\in X\), \(p\in DX\), and \(p(x)\in[0,1]\) have different types. “Finite” describes the support, not necessarily \(X\).

**Example.** The Dirac distribution at \(x\) is

\[
\delta_x(z)=
\begin{cases}1&z=x,\\0&z\neq x.\end{cases}
\qquad
\eta_X:X\to DX,\quad \eta_X(x)=\delta_x.
\]

Its support is \(\{x\}\).

**Exam Answer.** “A finite distribution is a probability-valued function with finite support whose values sum to one.”

## Subdistributions

**Definition.** \(SX\) consists of functions \(\rho:X\to[0,1]\) with countable support and convergent total mass at most one.

**Conditions.** Only support elements contribute. Finite support makes the sum finite, so every finite distribution is a subdistribution: \(DX\subseteq SX\).

**Example and calculation.** Problem 5.2(a) uses \(\rho(n)=e^{-1-n}\). Every value is positive and at most one, so \(\operatorname{supp}(\rho)=\mathbb N\). Since \(e^{-1}<1\),

\[
\sum_{n=0}^{\infty}e^{-1-n}
=e^{-1}\sum_{n=0}^{\infty}(e^{-1})^n
=\frac{e^{-1}}{1-e^{-1}}
=\frac1{e-1}\leq1.
\]

This proves convergence and the mass bound.

**Exam Answer.** “A subdistribution has countable support and total mass at most one; a finite distribution has mass exactly one.”

## Random variables and flattening

**Types.** A random variable on a finite probability space \((\Omega,\delta)\) is a function \(X:\Omega\to A\); its law is \((DX)(\delta)\in DA\). For real-valued \(X\), \(\mathbb E_\delta[X]=\sum_{\omega}\delta(\omega)X(\omega)\).

A distribution of distributions \(\Xi\in D(DX)\) can be flattened:

\[
\mu_X(\Xi)(x)=\sum_{p\in\operatorname{supp}(\Xi)}\Xi(p)p(x).
\]

For \(p\in DX,q\in DY\), the independent product is \(p\otimes q\in D(X\times Y)\), with \((p\otimes q)(x,y)=p(x)q(y)\) (Problem 3.4).

**Exam Answer.** “Flattening takes a weighted average of distributions. Independence uses the product of the two probabilities.”
