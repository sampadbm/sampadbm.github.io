---
date: 2026-11-27
title: "Alternating Projections: Combining Simple Constraints"
tags: [math, optimization, linear-algebra, convex-analysis, inverse-problems]
summary: Sparse PSD matrices, iterative SVD, and structured signal recovery through the geometry of alternating projections.
authors: [sampad]
---

A matrix can be easy to make sparse and easy to make positive semidefinite, while being difficult to make both at once. Zeroing entries can destroy positive semidefiniteness. Clipping negative eigenvalues can fill those entries back in.

Alternating projections turns these two operations into an iteration: enforce one constraint, enforce the other, and repeat. The same idea appears in matrix completion as iterative SVD, and in signal processing as Cadzow denoising.

The appeal is that the constraints can be handled separately. The subtlety is that each projection solves a nearest-point problem for just one set. Combining them does not automatically solve the nearest-point problem for the intersection—and, for nonconvex sets, an iteration can stop without reaching the intersection at all.

### One constraint at a time

For a nonempty closed set $C\subseteq\mathbb R^n$, a Euclidean projection is a nearest point:

$$
P_C(x)\in\underset{z\in C}{\operatorname{argmin}}\;\frac12\|z-x\|_2^2.
$$

If $C$ is convex, this point is unique. For a nonconvex set, there can be several equally good choices; $P_C(x)$ will mean a selected minimizer. A projection onto a set need not be a linear map. For matrices, we use the Frobenius norm throughout, so projection means minimizing the sum of squared entrywise changes.

Given two sets $A$ and $B$, the feasibility problem is to find a point in $A\cap B$. Alternating projections uses

$$
\boxed{y_k=P_A(x_k),\qquad x_{k+1}=P_B(y_k).}
$$

The intermediate point $y_k$ satisfies the first constraint; $x_{k+1}$ satisfies the second. Neither generally satisfies both after a finite number of steps.

#### Two intersecting lines

Let $B$ be the horizontal axis and $A$ a line through the origin at angle $\theta\in(0,\pi/2]$ to it. Starting from $x_k=(t_k,0)$,

$$
P_A(x_k)=t_k\cos\theta\,(\cos\theta,\sin\theta),
\qquad
x_{k+1}=(t_k\cos^2\theta,0).
$$

Thus each complete cycle multiplies the distance to the intersection by $\cos^2\theta$. Nearly parallel lines give slow convergence; perpendicular lines reach the intersection in one cycle.

![Alternating perpendicular projections between two lines approach their intersection. A smaller angle produces slower progress.](posts/math/optimization/images/alternating-projections-lines.svg)

Indeed, $\|x_{k+1}-x_k\|=\sin^2\theta\,\|x_k\|$. For a small angle, an iterate can barely move while still being far from the solution. This distinction will matter when we decide how to stop an algorithm.

### Sparse and positive semidefinite matrices

Work in the space $\mathbb S^n$ of real symmetric matrices. Let $E$ be a symmetric set of allowed entry indices, including the diagonal. The fixed-pattern sparsity constraint is the linear subspace

$$
\mathcal S_E=\{X\in\mathbb S^n:X_{ij}=0\text{ when }(i,j)\notin E\}.
$$

Its projection simply zeros forbidden entries. The other set is the closed convex cone

$$
\mathbb S_+^n=\{X\in\mathbb S^n:X\succeq0\}.
$$

For a symmetric eigendecomposition $X=Q\operatorname{diag}(\lambda_i)Q^\top$,

$$
\boxed{P_{\mathbb S_+^n}(X)
=Q\operatorname{diag}\bigl(\max(\lambda_i,0)\bigr)Q^\top.}
$$

Why does eigenvalue clipping give a projection? Write a candidate PSD matrix in the same coordinates as $Z=Q^\top YQ$. Orthogonal invariance gives

$$
\|Y-X\|_F^2
=\sum_i(Z_{ii}-\lambda_i)^2+\sum_{i\ne j}Z_{ij}^2.
$$

PSD implies $Z_{ii}\geq0$. Setting off-diagonal entries to zero and choosing $Z_{ii}=\max(\lambda_i,0)$ minimizes this expression and produces a feasible $Z$.

This is the matrix function $f(X)$ for $f(t)=\max(t,0)$, connecting directly to [Functions of Matrices](post.html?file=posts/math/linear-algebra/functions-of-matrices.md). For the cone's geometry, see [Polar and Dual Cones](post.html?file=posts/math/convex-analysis/minkowski-functionals-polars-and-dual-norms.md).

#### A sparse correlation matrix

Sparse and PSD alone admit the trivial solution $X=0$. In matrix repair, we usually start from an estimate and want a valid matrix that changes it as little as possible. To first see how feasibility works, also prescribe the diagonal. For a correlation matrix, define

$$
\mathcal A=\{X\in\mathbb S^n:X_{ii}=1,\;
X_{ij}=0\text{ when }(i,j)\notin E\}.
$$

Projection onto this affine set resets the diagonal to one and zeros forbidden entries, leaving the remaining entries unchanged. The identity matrix belongs to $\mathcal A\cap\mathbb S_+^n$, so this particular feasibility problem is always consistent. Prescribing additional nonzero entries could make it inconsistent.

Consider

$$
X(a)=\begin{pmatrix}
1&a&0\\
a&1&a\\
0&a&1
\end{pmatrix},\qquad a=0.9.
$$

Its eigenvalues are $1$, $1+\sqrt2a$, and $1-\sqrt2a$. The last is negative. A unit eigenvector for it is

$$
v=\frac12(1,-\sqrt2,1)^\top.
$$

Clipping that eigenvalue gives

$$
P_{\mathbb S_+^3}(X(a))=X(a)+(\sqrt2a-1)vv^\top.
$$

In particular, the previously zero $(1,3)$ entry becomes $(\sqrt2a-1)/4\approx0.0682$. The PSD projection has broken the sparsity constraint and changed the diagonal.

Restoring the zeros and unit diagonal gives another matrix of the same form:

$$
P_{\mathcal A}\bigl(P_{\mathbb S_+^3}(X(a))\bigr)
=X\left(\frac a2+\frac{\sqrt2}{4}\right)
\quad\text{for }a>\frac1{\sqrt2}.
$$

Consequently,

$$
a_k=\frac1{\sqrt2}+2^{-k}\left(0.9-\frac1{\sqrt2}\right).
$$

Every finite iterate still has a negative eigenvalue, but the limit is sparse, has unit diagonal, and is PSD. Each cycle halves the excess above the feasible boundary. In this specially symmetric example the limit also happens to be the nearest feasible matrix: every feasible matrix has the form $\bigl(\begin{smallmatrix}1&b&0\\b&1&c\\0&c&1\end{smallmatrix}\bigr)$ with $b^2+c^2\leq1$, so repair reduces to projecting $(0.9,0.9)$ onto the unit disk. We will see why the nearest-point conclusion does not hold in general.

**Which sparsity constraint?** A prescribed zero pattern is convex. Allowing the support to vary while requiring at most $s$ nonzero entries is nonconvex. For an unconstrained vector or rectangular matrix, projection onto this cardinality constraint keeps the $s$ largest-magnitude entries, with a choice at ties. Symmetric matrices require selecting off-diagonal entries in pairs. An $\ell_1$ penalty instead leads to soft thresholding. These formulations have different geometry and guarantees.

### Iterative SVD is alternating projection

Suppose only entries indexed by $\Omega$ of a matrix $M$ are observed. We want a completion of rank at most $r$. Define

$$
\begin{aligned}
\mathcal D&=\{X:X_{ij}=M_{ij}\text{ for }(i,j)\in\Omega\},\\
\mathcal R_r&=\{X:\operatorname{rank}(X)\leq r\}.
\end{aligned}
$$

The data-consistency set $\mathcal D$ is affine. Its projection restores observed entries and leaves missing entries alone:

$$
[P_{\mathcal D}(X)]_{ij}=
\begin{cases}
M_{ij},&(i,j)\in\Omega,\\
X_{ij},&(i,j)\notin\Omega.
\end{cases}
$$

The rank constraint is closed but generally nonconvex. By the Eckart–Young theorem, a Frobenius projection is the truncated SVD:

$$
X=\sum_i\sigma_i u_iv_i^\top
\quad\Longrightarrow\quad
P_{\mathcal R_r}(X)=\sum_{i=1}^r\sigma_i u_iv_i^\top,
$$

with singular values ordered from largest to smallest. A positive tie at the truncation boundary can make the projection nonunique. The rank condition is **at most** $r$: the set of matrices of rank exactly $r$ is generally not closed, so a nearest point in it need not exist.

The fixed-rank iterative SVD imputation algorithm is therefore exactly

$$
\boxed{X_{k+1}=P_{\mathcal D}\bigl(P_{\mathcal R_r}(X_k)\bigr).}
$$

Start with any fill for the missing entries. Truncate the SVD, restore the observations, and repeat. The low-rank approximation supplies new estimates for the missing entries; the data projection prevents the observations from drifting.

This statement describes the ideal iteration with exact SVD truncation and fixed rank. Implementations may add rank schedules, approximate SVDs, or bounds. For example, [fancyimpute's IterativeSVD](https://github.com/iskandr/fancyimpute/blob/master/fancyimpute/iterative_svd.py) includes gradual rank increases and optional clipping.

#### Completing a two-by-two matrix

Take the partially observed matrix

$$
M=\begin{pmatrix}1&1\\1&?\end{pmatrix},\qquad r=1.
$$

A rank-one completion must have determinant zero, so the missing entry must be $1$. Initialize it to zero and write

$$
X_k=\begin{pmatrix}1&1\\1&t_k\end{pmatrix},\qquad t_0=0.
$$

The first cycle is, to four decimal places,

$$
\begin{pmatrix}1&1\\1&0\end{pmatrix}
\xrightarrow{\text{rank-one projection}}
\begin{pmatrix}1.1708&0.7236\\0.7236&0.4472\end{pmatrix}
\xrightarrow{\text{restore observations}}
\begin{pmatrix}1&1\\1&0.4472\end{pmatrix}.
$$

The missing entry evolves as follows:

| Completed cycles $k$ | $t_k$ |
|---|---|
| 0 | 0.0000 |
| 1 | 0.4472 |
| 2 | 0.6460 |
| 5 | 0.8784 |
| 10 | 0.9737 |

These iterates converge to the rank-one completion. For this particular example, one can check that each update strictly increases $t_k$ when $0\leq t_k<1$, keeps it at most $1$, and has $1$ as its only fixed point in that interval.

During the iteration, the truncated matrix is rank one but generally changes the observed entries. Restoring them generally makes the matrix rank two again. Both constraints hold simultaneously only at the limit in this example.

The connection to [SVD Filtering](post.html?file=posts/math/linear-algebra/svd-filtering.md) is direct: retaining the largest $r$ singular values is a projection onto a rank constraint. Shrinking singular values, as in nuclear-norm regularization, leads to a different update and optimization problem.

### What does the iteration decrease?

There is a useful optimization interpretation that applies even when the sets are nonconvex. Consider two variables and the problem

$$
\underset{a\in A,\;b\in B}{\operatorname{minimize}}
\;\frac12\|a-b\|^2.
$$

Holding $b$ fixed and minimizing over $a$ is projection onto $A$. Holding $a$ fixed and minimizing over $b$ is projection onto $B$. Alternating projections is therefore exact alternating minimization of the distance between a pair of points, one in each set. In the notation above,

$$
\|y_{k+1}-x_{k+1}\|
\leq\|y_k-x_{k+1}\|
\leq\|y_k-x_k\|.
$$

Each inequality follows because the preceding point is an available candidate for the next projection. Thus the gap cannot increase. This does not imply that it reaches zero, or even the smallest possible gap for nonconvex sets. It also says nothing about being nearest to the original input: $x_0$ does not appear in this objective.

### When does it reach the intersection?

For two nonempty closed convex sets in a finite-dimensional Euclidean space, if $A\cap B\ne\varnothing$, alternating projections converges to a point in the intersection. This is the setting of the sparse PSD example. See [Boyd and Dattorro's notes](https://web.stanford.edu/class/ee392o/alt_proj.pdf) for a concise introduction.

The key inequality is

$$
\|P_C(x)-z\|^2
\leq\|x-z\|^2-\|x-P_C(x)\|^2,
\qquad z\in C,
$$

for closed convex $C$. It follows from the projection optimality condition $\langle x-P_C(x),z-P_C(x)\rangle\leq0$ by expanding the squared norm. Applied at each half-step, it shows that distance to any common feasible point cannot increase and that the squared step lengths are summable. Boundedness gives a convergent subsequence; vanishing steps and closedness place its limit in both sets. The same distance inequality then gives convergence of the entire sequence.

The rank constraint in iterSVD is nonconvex, so this argument no longer applies. The failure can be more severe than slow convergence.

#### IterSVD can stop at the wrong matrix

Observe only the diagonal entries of

$$
M=\begin{pmatrix}2&?\\?&1\end{pmatrix},\qquad r=1.
$$

Zero initialization gives the following exact cycle:

$$
\underbrace{\begin{pmatrix}2&0\\0&1\end{pmatrix}}_{X_0\in\mathcal D}
\xrightarrow{P_{\mathcal R_1}}
\underbrace{\begin{pmatrix}2&0\\0&0\end{pmatrix}}_{L_0\in\mathcal R_1}
\xrightarrow{P_{\mathcal D}}
\begin{pmatrix}2&0\\0&1\end{pmatrix}=X_0.
$$

The algorithm is stuck immediately. There is no tie in the truncated SVD: the singular values are $2$ and $1$. Yet a valid rank-one completion exists, for example

$$
\begin{pmatrix}2&\sqrt2\\\sqrt2&1\end{pmatrix}
=\begin{pmatrix}\sqrt2\\1\end{pmatrix}
\begin{pmatrix}\sqrt2&1\end{pmatrix}.
$$

Thus a fixed point of $P_{\mathcal D}P_{\mathcal R_1}$ need not belong to $\mathcal D\cap\mathcal R_1$. Here the two half-iterates remain one unit apart. Nonconvexity allows each to be the nearest point to the other in its own set even though the sets intersect elsewhere.

This sampling pattern also leaves the completion underdetermined. Existence of a feasible matrix, convergence of an algorithm, and identification of the underlying matrix are three separate questions. Noisy observations add another possibility: exact data consistency may be incompatible with the chosen rank.

#### Check the constraints, not just the step

For iterSVD, define the two half-iterates explicitly:

$$
L_k=P_{\mathcal R_r}(X_k),\qquad
X_{k+1}=P_{\mathcal D}(L_k).
$$

$L_k$ is low rank; $X_{k+1}$ matches the observations. Their gap is exactly the observed-entry error of $L_k$:

$$
\|L_k-X_{k+1}\|_F^2
=\sum_{(i,j)\in\Omega}|(L_k)_{ij}-M_{ij}|^2.
$$

Alternatively, since $X_k\in\mathcal D$, its remaining rank violation is

$$
\operatorname{dist}(X_k,\mathcal R_r)
=\left(\sum_{i>r}\sigma_i(X_k)^2\right)^{1/2}.
$$

For a symmetric matrix, the analogous PSD distance is the square root of the sum of squared negative eigenvalues. Use a residual tolerance scaled to the data, and check the relevant constraints on the matrix actually returned. A small iterate change can diagnose stagnation without establishing feasibility. With noisy data, a nonzero fit residual may be appropriate; the goal then needs to be approximate fitting rather than exact intersection.

### Finding the nearest feasible point

Even in the convex case, reaching a feasible point does not generally solve

$$
\underset{x\in A\cap B}{\operatorname{minimize}}\;\frac12\|x-x_0\|^2.
$$

#### A feasible point that is not the nearest point

Let $A$ be the closed unit disk, $B$ the horizontal axis, and $x_0=(2,2)$. Projecting onto the disk and then the axis gives

$$
(2,2)\ \longmapsto\
\left(\frac1{\sqrt2},\frac1{\sqrt2}\right)
\ \longmapsto\
\left(\frac1{\sqrt2},0\right).
$$

The last point lies in both sets, so the iteration stops. But the nearest point to $(2,2)$ in their intersection, the segment $[-1,1]\times\{0\}$, is $(1,0)$.

For two linear subspaces, alternating orthogonal projections do converge to the orthogonal projection onto their intersection. Extending this nearest-point conclusion to arbitrary convex sets is the mistake the disk example exposes.

#### Dykstra's correction

For the nearest-point problem over closed convex sets, Dykstra's algorithm adds correction vectors. Starting from the point $x_0$ to be projected and $p_0=q_0=0$, iterate

$$
\begin{aligned}
y_k&=P_A(x_k+p_k),\\
p_{k+1}&=x_k+p_k-y_k,\\
x_{k+1}&=P_B(y_k+q_k),\\
q_{k+1}&=y_k+q_k-x_{k+1}.
\end{aligned}
$$

If the intersection is nonempty, the iterates converge to $P_{A\cap B}(x_0)$. Adding the updates gives the invariant

$$
\boxed{x_k+p_k+q_k=x_0.}
$$

The corrections retain the displacement from the original input. In the disk example, the first disk projection's displacement is added back before that constraint is enforced again; the first feasible point is therefore not automatically the final answer. Dykstra's algorithm is a projection method for a convex intersection, not a general fix for nonconvex rank constraints. See [Bauschke, Burachik, Herman, and Kaya](https://arxiv.org/abs/2001.06747) for a comparison with plain alternating projections.

The nearest correlation matrix problem is a practical instance: minimize distance to an input matrix subject to PSD and unit-diagonal constraints. [Higham's algorithm](https://nhigham.com/2013/02/13/the-nearest-correlation-matrix/) incorporates Dykstra's correction. The same framework applies to the fixed-pattern sparse correlation set above. Plain alternating projections establishes feasibility; the corrected method solves the nearest-matrix problem.

### Cadzow denoising: low rank meets Hankel structure

There is another way to combine SVD truncation with a simple matrix constraint. Embed a signal $s_0,\ldots,s_{m+n-2}$ in the Hankel matrix

$$
H(s)_{ij}=s_{i+j},\qquad
0\leq i<m,\quad 0\leq j<n.
$$

Hankel matrices are constant along anti-diagonals. Their Frobenius projection replaces each anti-diagonal by its average. If the signal is a sum of $r$ exponentials,

$$
s_t=\sum_{\ell=1}^r c_\ell z_\ell^t,
$$

then $H(s)$ is a sum of $r$ outer products and has rank at most $r$.

For example, $s=(1,2,4,8,16)$ gives

$$
H(s)=\begin{pmatrix}1&2&4\\2&4&8\\4&8&16\end{pmatrix}
=\begin{pmatrix}1\\2\\4\end{pmatrix}
\begin{pmatrix}1&2&4\end{pmatrix}.
$$

Noise preserves the Hankel structure of the embedding but generally destroys its low rank. Writing $\mathcal H$ for the Hankel subspace, Cadzow's iteration is

$$
Z_{k+1}=P_{\mathcal H}\bigl(P_{\mathcal R_r}(Z_k)\bigr),\qquad Z_0=H(s_{\mathrm{noisy}}).
$$

It reuses iterSVD's rank projection and replaces data consistency with Hankel structure. See [Wang, Cai, Wang, and Wei](https://arxiv.org/abs/1906.03572) for analysis and variants.

There is a metric subtlety. For the $3\times3$ embedding above,

$$
\|H(s)-H(\widehat s)\|_F^2
=\sum_{t=0}^4 w_t|s_t-\widehat s_t|^2,
\qquad (w_0,\ldots,w_4)=(1,2,3,2,1).
$$

Central samples occur more often than endpoint samples. Even a globally nearest Hankel matrix in Frobenius norm would solve a weighted signal-fitting problem. Plain Cadzow iteration is not guaranteed to find that global nearest matrix either. Both the metric and the algorithm matter when interpreting its output as a denoised signal.

### The projected-gradient interpretation

Alternating projections also connects directly to gradient methods. For a nonempty closed convex set $A$, the function

$$
f(x)=\frac12\operatorname{dist}(x,A)^2
$$

is differentiable, with $\nabla f(x)=x-P_A(x)$. Consequently,

$$
P_B(P_A(x))=P_B\bigl(x-\nabla f(x)\bigr).
$$

This is projected gradient with step size one for minimizing squared distance to $A$ over $B$. The identity still holds if $B$ is nonconvex and we choose an exact projection, although the convex optimization guarantees no longer follow.

#### IterSVD as constrained least squares

To apply this to iterSVD, track $L_k$ rather than $X_k$. Let $\Pi_\Omega$ keep observed entries and zero all other entries. Unlike $P_{\mathcal D}$, it does not insert the observations. Define

$$
f(L)=\frac12\|\Pi_\Omega(L-M)\|_F^2
=\frac12\operatorname{dist}(L,\mathcal D)^2.
$$

Then $\nabla f(L)=\Pi_\Omega(L-M)$, so

$$
\begin{aligned}
L_k-\nabla f(L_k)&=P_{\mathcal D}(L_k)=X_{k+1},\\
L_{k+1}&=P_{\mathcal R_r}\bigl(L_k-\nabla f(L_k)\bigr).
\end{aligned}
$$

Thus fixed-rank iterSVD is also projected gradient for least-squares fitting on the observed entries, subject to a rank bound. This is a step-one instance of the [singular value projection framework](https://proceedings.neurips.cc/paper/2010/hash/08d98638c6fcd194a4b1e6992063e944-Abstract.html). The pair-gap inequality above shows that $f(L_k)$ cannot increase under the exact iteration. Our diagonal counterexample shows why this descent property is insufficient for global optimality.

If the observations are noisy, $L_k$ is a fitted low-rank matrix whose observed entries may differ from the data. The restored matrix $X_{k+1}$ instead preserves the noisy observations exactly. This distinction determines which half-iterate is appropriate to return.

#### Why this does not contradict the fixed-point viewpoint

For linear subspaces, the full ambient map $T=P_BP_A$ satisfies

$$
T^\top=P_AP_B,
$$

which generally differs from $T$. Hence $T$ generally cannot be written as $I-\eta\nabla g$ on the whole ambient space for a scalar potential $g$ and fixed scalar $\eta$. That is the criterion in [Gradient Descent](post.html?file=posts/math/optimization/gradient-descent.md).

Projected gradient has an additional projection, so it need not have this symmetry. There is an even closer connection when we restrict attention to the subspace $B$: for $x\in B$, the intrinsic gradient of $f|_B$ is $P_B\nabla f(x)$, and

$$
x-P_B\nabla f(x)=P_BP_Ax.
$$

On that subspace, the iteration really is ordinary gradient descent. Specifying the domain and the metric is essential when comparing algorithms.

### Further connections

**Phase retrieval.** Gerchberg–Saxton alternates magnitude constraints in the signal and Fourier domains. For a prescribed magnitude $a_j$, projection replaces a complex coordinate $z_j$ by $a_jz_j/|z_j|$; at zero, a phase must be chosen. With a unitary Fourier transform, the Fourier-domain operation also gives a Euclidean projection after transforming back. These magnitude sets are generally nonconvex. [Noll's analysis](https://arxiv.org/abs/2104.02161) treats this setting alongside Cadzow's algorithm.

**Proximal methods.** For a closed convex set $C$, define its indicator by $\iota_C(x)=0$ on $C$ and $+\infty$ otherwise. Then

$$
\operatorname{prox}_{\iota_C}(x)
=\underset{z}{\operatorname{argmin}}\left\{
\iota_C(z)+\frac12\|z-x\|^2\right\}=P_C(x).
$$

This connects the constraint indicators in [Lagrangian Duality](post.html?file=posts/math/optimization/lagrangian-duality.md) to projection algorithms. Replacing a hard constraint with a penalty replaces its indicator by a more general function and motivates proximal methods. Simply alternating two proximal maps does not, in general, minimize the sum of their penalties; the choice of splitting algorithm remains part of the mathematics.
