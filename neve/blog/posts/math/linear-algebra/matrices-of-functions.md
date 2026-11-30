---
date: 2026-11-17
title: Matrices of Functions and Their Taylor Expansions
tags: [math, linear-algebra, matrix-valued-functions, tensors, taylor-series, matrix-polynomials]
summary: Entrywise Taylor expansions with matrix or tensor coefficients, and their connections to functions of matrices, perturbation theory, and nonlinear eigenproblems.
authors: [sampad]
---

A matrix whose entries depend on a scalar is a **matrix-valued function of a scalar**:

$$
F(x)=[f_{ij}(x)]_{1\leq i\leq m,\,1\leq j\leq n},
\qquad F:I\subseteq\mathbb R\longrightarrow\mathbb R^{m\times n}.
$$

For each input $x$, evaluating all the entries gives an ordinary numerical matrix. The matrix can be rectangular. This is the setting in which the Taylor coefficients of the individual entries can be collected into coefficient matrices.

The companion post [Functions of Matrices](post.html?file=posts/math/linear-algebra/functions-of-matrices.md) studies $g(B)$, where a scalar function is evaluated at a square matrix using matrix algebra. The two constructions meet in examples such as $F(x)=e^{xB}$, but a general matrix-valued function allows much more freedom.

## Taylor coefficients collected into matrices

Differentiation with respect to the scalar parameter acts entry by entry:

$$
F^{(k)}(a)=[f_{ij}^{(k)}(a)].
$$

Define

$$
\boxed{A_k=\frac{F^{(k)}(a)}{k!}
=\left[\frac{f_{ij}^{(k)}(a)}{k!}\right].}
$$

Then the degree-$p$ Taylor polynomial is

$$
P_p(x)=\sum_{k=0}^{p}A_k(x-a)^k.
$$

Here $(x-a)^k$ is a **scalar** multiplying every entry of $A_k$. We do not take powers of $F$ or of the coefficient matrices. At $a=0$, this is exactly $A_0+A_1x+A_2x^2+\cdots$.

If the entries have $p+1$ continuous derivatives near $a$, Taylor's theorem gives, in any fixed matrix norm,

$$
F(x)=P_p(x)+O(|x-a|^{p+1}).
$$

For example, in the Frobenius norm, if each entry's remainder is at most $C|x-a|^{p+1}$ in magnitude, then

$$
\|F(x)-P_p(x)\|_F\leq\sqrt{mn}\,C|x-a|^{p+1}.
$$

**An infinite series needs analyticity.** If each entry is analytic at $a$, then

$$
F(x)=\sum_{k=0}^{\infty}A_k(x-a)^k
$$

inside the common radius of convergence, the minimum of the finitely many entrywise radii. Entrywise convergence and convergence in a matrix norm are equivalent in finite dimensions. Smoothness alone is insufficient: an entry equal to $e^{-1/x^2}$ for $x\ne0$ and $0$ at $x=0$ has every Taylor coefficient zero there without being identically zero nearby.

## A worked example

Consider

$$
F(x)=\begin{pmatrix}
e^x&\sin x\\
\dfrac{1}{1-x}&\cos x
\end{pmatrix}.
$$

Expanding each entry at zero and grouping equal powers gives

$$
\begin{aligned}
F(x)
&=\underbrace{\begin{pmatrix}1&0\\1&1\end{pmatrix}}_{A_0}
+x\underbrace{\begin{pmatrix}1&1\\1&0\end{pmatrix}}_{A_1}
+x^2\underbrace{\begin{pmatrix}\tfrac12&0\\1&-\tfrac12\end{pmatrix}}_{A_2}\\
&\quad+x^3\underbrace{\begin{pmatrix}\tfrac16&-\tfrac16\\1&0\end{pmatrix}}_{A_3}
+O(x^4).
\end{aligned}
$$

The full series converges for $|x|<1$, because the entry $1/(1-x)$ has radius of convergence $1$. The other three entries are entire and impose no smaller radius. Also, $A_0=F(0)$ need not be the identity, and $A_2$ need not be $A_1^2/2$.

## Three constructions to distinguish

| Construction | What varies? | Meaning |
|---|---|---|
| Matrix of functions $F(x)=[f_{ij}(x)]$ | Scalar $x$ | Each entry is its own scalar function |
| Function of a matrix $g(B)$ | Square matrix $B$ | Functional calculus; for a power series, $g(B)=\sum_k c_kB^k$ where it converges |
| Entrywise application $[g(b_{ij})]$ | Entries of an array $B$ | Apply the same scalar function separately to each entry |

For the second row, the coefficients $c_k$ are scalars and the powers $B^k$ use matrix multiplication; the constant term is $c_0I$. For the first row, the coefficients $A_k$ are matrices and the powers of $x$ are scalars. [Higham's introduction](https://nhigham.com/2020/06/09/what-is-a-matrix-function/) explains the functional-calculus construction.

The last two rows also differ. For

$$
B=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad B^2=0,
$$

the matrix exponential is

$$
e^B=I+B=\begin{pmatrix}1&1\\0&1\end{pmatrix},
$$

whereas exponentiating the entries gives $[e^{b_{ij}}]=\begin{pmatrix}1&e\\1&1\end{pmatrix}$.

## Connections to functions of matrices

### A matrix function produces a parameterized family

Fix a square matrix $B$ and let

$$
F(x)=e^{xB}=I+xB+\frac{x^2B^2}{2!}+\cdots.
$$

This is both a matrix-valued function of $x$ and the matrix exponential evaluated at $xB$. Its coefficient matrices are $A_k=B^k/k!$.

More generally, if $g(z)=\sum_k c_kz^k$ has radius $R$, then

$$
F(x)=g(xB)=\sum_{k=0}^{\infty}(c_kB^k)x^k
$$

whenever $|x|\rho(B)<R$, where $\rho(B)$ is the spectral radius. This family has special structure: all its coefficient matrices commute, since they are scalar multiples of powers of one matrix. Arbitrary coefficient matrices need not commute, so this construction does not represent every analytic matrix-valued function.

Another example is the geometric series

$$
(I-xB)^{-1}=I+xB+x^2B^2+\cdots,
\qquad |x|\rho(B)<1.
$$

### Perturbing the matrix argument

There is a broader connection through $F(x)=g(B+xE)$, where $B$ and $E$ are fixed square matrices. This is again a matrix-valued function of a scalar, whose Taylor coefficients describe how $g$ responds to perturbing its matrix input.

Already for $g(z)=z^2$,

$$
F(x)=(B+xE)^2=B^2+x(BE+EB)+x^2E^2.
$$

Thus $A_1=BE+EB$, which simplifies to $2BE$ only when $B$ and $E$ commute. The general first-order term is the **Fréchet derivative**:

$$
g(B+xE)=g(B)+xL_g(B,E)+O(x^2)
$$

for analytic $g$ on a neighborhood of the spectrum of $B$. Here $L_g(B,E)$ is linear in the perturbation $E$. For the exponential,

$$
L_{\exp}(B,E)=\int_0^1e^{(1-s)B}Ee^{sB}\,ds.
$$

This is the connection to matrix perturbation theory: the entrywise Taylor expansion of a parameterized family is governed by derivatives of a function on matrix space. See [Higham's account of the Fréchet derivative](https://nhigham.com/2020/06/23/what-is-a-frechet-derivative/).

## Tensors of functions

The same construction works for an array with any number of indices. In fixed bases, an order-$q$ **tensor-valued function of a scalar** is

$$
\mathcal T:I\subseteq\mathbb R\longrightarrow
\mathbb R^{n_1\times\cdots\times n_q},
\qquad
\mathcal T(x)=[t_{i_1\ldots i_q}(x)].
$$

Each entry is a scalar function, and each input $x$ gives a numerical tensor of the same shape. Vectors and matrices are the cases $q=1$ and $q=2$.

### Taylor coefficients are tensors of the same shape

Differentiate each entry and collect the coefficients:

$$
\mathcal A_k=\frac{\mathcal T^{(k)}(a)}{k!},
\qquad
(\mathcal A_k)_{i_1\ldots i_q}
=\frac{t_{i_1\ldots i_q}^{(k)}(a)}{k!}.
$$

If the entries are analytic near $a$, then within their common radius of convergence,

$$
\boxed{\mathcal T(x)=\mathcal A_0+\mathcal A_1(x-a)
+\mathcal A_2(x-a)^2+\cdots.}
$$

Every $\mathcal A_k$ has order $q$ and shape $n_1\times\cdots\times n_q$. The Taylor degree $k$ does not increase the tensor's order: we differentiate with respect to one scalar, and $(x-a)^k$ is still a scalar multiplier.

For entries with $p+1$ continuous derivatives, truncation after degree $p$ gives an $O(|x-a|^{p+1})$ error in the tensor Frobenius norm. This is the square root of the sum of squared entrywise errors, just as for matrices. An infinite series still requires analyticity, not merely smoothness.

### An order-three example

Let $\mathcal U,\mathcal V\in\mathbb R^{2\times3\times4}$ be fixed tensors and define

$$
\mathcal T(x)=e^x\mathcal U+\sin(x)\mathcal V.
$$

In components, $t_{ijk}(x)=u_{ijk}e^x+v_{ijk}\sin x$. Expanding at zero gives

$$
\mathcal T(x)=\mathcal U
+x(\mathcal U+\mathcal V)
+\frac{x^2}{2}\mathcal U
+\frac{x^3}{6}(\mathcal U-\mathcal V)+O(x^4).
$$

All four displayed coefficient tensors have shape $2\times3\times4$. No tensor multiplication is needed: only addition and scalar multiplication.

### Several input variables

For $\mathcal T:\mathbb R^d\to\mathbb R^{n_1\times\cdots\times n_q}$ analytic near $a$, use a multi-index $\alpha=(\alpha_1,\ldots,\alpha_d)$:

$$
\mathcal T(a+h)=\sum_{\alpha\in\mathbb N_0^d}
\frac{\partial^\alpha\mathcal T(a)}{\alpha!}\,h^\alpha,
\qquad
\alpha!=\prod_{j=1}^d\alpha_j!,\quad
h^\alpha=\prod_{j=1}^dh_j^{\alpha_j}.
$$

Each coefficient for a fixed $\alpha$ still has the original output shape. If we instead collect all order-$k$ partial derivatives into one derivative array, that array has $q+k$ indices: $q$ output indices and $k$ input indices. Contracting the input indices with $h$ recovers an order-$q$ term:

$$
\mathcal T(a+h)=\sum_{k=0}^{\infty}
\frac{1}{k!}D^k\mathcal T(a)[h,\ldots,h].
$$

### What carries over from matrix functions?

The Taylor expansion uses only the vector-space structure of tensors. Any fixed linear operation $L$, such as unfolding, a mode product by a fixed matrix, or contraction against fixed tensors, acts coefficientwise:

$$
L(\mathcal T(x))=\sum_{k=0}^{\infty}L(\mathcal A_k)(x-a)^k.
$$

By contrast, an expression such as $e^{\mathcal B}$ needs a specified tensor product or an interpretation of $\mathcal B$ as a linear operator before its powers have a meaning. Higher-order arrays do not come with a single default multiplication playing the role of square-matrix multiplication. See [Understanding Tensor Multiplications](post.html?file=posts/math/linear-algebra/tensor-multiplications.md) for the distinct products and contractions available.

## Matrix polynomials and nonlinear eigenproblems

A finite expression $P(x)=A_0+A_1x+\cdots+A_dx^d$ is a **matrix polynomial in a scalar variable**. Degree one gives a **matrix pencil**. Such expressions can be exact models or local Taylor approximations to more general matrix-valued functions.

For square $F$, a nonlinear eigenproblem asks for $\lambda$ and $v\ne0$ such that

$$
F(\lambda)v=0.
$$

The ordinary eigenproblem is the case $F(\lambda)=B-\lambda I$. Damped vibration gives the quadratic matrix polynomial $F(\lambda)=K+\lambda C+\lambda^2M$. Taylor truncation provides one way to replace an analytic nonlinear eigenproblem locally by a polynomial one, though a small matrix approximation error alone does not guarantee small eigenvalue errors near ill-conditioned eigenvalues.

These connect to the existing [glossary entries on nonlinear eigenproblems and matrix pencils](post.html?file=posts/reference/glossary.md). For the wider theory and numerical methods, see Güttel and Tisseur, [*The nonlinear eigenvalue problem*](https://research.manchester.ac.uk/en/publications/the-nonlinear-eigenvalue-problem/) (2017).
