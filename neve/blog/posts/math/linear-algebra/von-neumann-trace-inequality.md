---
date: 2026-11-28
title: Von Neumann’s Trace Inequality
tags: [math, linear-algebra, inequalities, singular-values]
summary: A bound on the trace inner product of two matrices in terms of their singular values.
authors: [sampad]
---

Let $A,B\in\mathbb{R}^{m\times n}$, and set $r=\min(m,n)$. List their singular values in decreasing order:

$$
\sigma_1(A)\geq\cdots\geq\sigma_r(A)\geq0,
\qquad
\sigma_1(B)\geq\cdots\geq\sigma_r(B)\geq0.
$$

Then **von Neumann’s trace inequality** states that

$$
\left|\operatorname{tr}(A^T B)\right|
\leq \sum_{i=1}^{r}\sigma_i(A)\sigma_i(B).
$$

### Proof
