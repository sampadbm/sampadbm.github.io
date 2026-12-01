---
title: Technical Terms & Phenomena
date: 2026-03-29
tags: [reference, glossary, definitions]
summary: A living collection of technical terms, concepts, and phenomena with short readable descriptions.
---

## Scenius

Coined by Brian Eno, popularized by Kevin Kelly ([kk.org](https://kk.org/thetechnium/scenius-or-comm/)): the communal equivalent of genius — "the intelligence and intuition of a whole cultural scene" rather than any individual. Exceptional creative output that looks like individual genius is often better explained by the scene: mutual appreciation, rapid exchange of ideas through shared language, collective ownership of success, and enough insulation from outside pressure to let unconventional work survive. Historical examples: the Bloomsbury Group, 1920s Paris, Bell Labs, Xerox PARC, early Silicon Valley. Cannot be manufactured — can only be protected when it emerges.

## Type Theory

The study of **formal systems that classify terms by types**, specifying which expressions are meaningful and how they may be combined. A typing judgment $x:A$ says that $x$ has type $A$. For example, if $f:A\to B$ and $x:A$, then $f(x):B$. Type theory supports programming-language design, formal proofs, and foundations of mathematics. See [Type theory](https://en.wikipedia.org/wiki/Type_theory).

**Types can express structure.** A product type $A\times B$ describes pairs; a function type $A\to B$ describes functions. In **dependent type theory**, types may depend on values: a vector's type can include its length, so an operation's type can enforce compatible dimensions.

**Propositions as types, proofs as terms.** Under the Curry–Howard correspondence, a proposition is represented by a type and a proof by a term inhabiting that type. Implication corresponds to a function: a proof of $P\to Q$ transforms a proof of $P$ into a proof of $Q$. This connection lets proof assistants check proofs through type checking.

There are many type theories, with different rules and expressive power. Some serve as alternatives to set theory as mathematical foundations; a typing judgment is not simply another notation for set membership.

## Evolvability

The **capacity for adaptive evolution**: the ability to generate heritable variation on which natural selection can act to produce adaptation. Fitness describes reproductive success in a particular environment; evolvability concerns the scope for evolutionary change. Genetic diversity alone does not guarantee it. See [Evolvability](https://en.wikipedia.org/wiki/Evolvability).

Two common senses are worth separating: **improving an existing trait** and **acquiring a new function**. An enzyme might readily evolve greater activity on its current substrate yet have little capacity to evolve activity on a different one.

Evolvability depends on the **genotype–phenotype map**: how genetic changes affect traits. Modularity can let one component change without disrupting others. Robustness has a subtler role: buffering mutations can suppress immediate phenotypic variation, but can also allow genetic variation to accumulate and open paths to later innovation. Simply increasing the mutation rate may instead produce more harmful variants.

The concept is relative to the trait, environment, and timescale being considered. It does not imply that evolution anticipates future needs; whether evolvability itself is favored by selection is a separate question. In evolutionary computation, the analogous issue is whether a representation and its variation operators make useful new solutions accessible.

**Computational learning theory.** [Valiant's *Evolvability* (2008)](https://people.seas.harvard.edu/~valiant/evolvability-2008.pdf) formalizes a more specific question: which function classes can mutation and selection learn using polynomially bounded resources and aggregate fitness feedback? This is a constrained form of PAC learning, distinct from the broader biological usage above.

**Further reading.** [*Evolvability: A Unifying Concept in Evolutionary Biology?*](https://direct.mit.edu/books/oa-edited-volume/5602/EvolvabilityA-Unifying-Concept-in-Evolutionary), edited by Hansen, Houle, Pavličev, and Pélabon (2023), brings together biological and philosophical perspectives on the concept.

## Faà di Bruno's Formula

The **higher-order chain rule**: an explicit formula for the $n$th derivative of a composition $f(g(x))$. For scalar $C^n$ functions whose composition is defined, and $n\geq1$,

$$
\frac{d^n}{dx^n}f(g(x))
=\sum_{\substack{m_1,\ldots,m_n\geq0\\m_1+2m_2+\cdots+nm_n=n}}
\frac{n!}{m_1!\cdots m_n!}
f^{(m_1+\cdots+m_n)}(g(x))
\prod_{j=1}^n\left(\frac{g^{(j)}(x)}{j!}\right)^{m_j},
$$

where the $m_j$ are integers. See [Faà di Bruno's formula](https://en.wikipedia.org/wiki/Fa%C3%A0_di_Bruno%27s_formula).

**What the coefficients count.** Partition the $n$ differentiation steps into blocks. A block of size $j$ contributes $g^{(j)}(x)$; the number of blocks determines the derivative order of $f$. If there are $m_j$ blocks of size $j$, their multiplicity is $n!/\prod_j\bigl(m_j!(j!)^{m_j}\bigr)$. Grouping terms by the total number of blocks gives the **partial exponential Bell polynomials**.

**Third derivative.** The block-size patterns $1+1+1$, $2+1$, and $3$ give

$$
\begin{aligned}
(f\circ g)'''(x)
&=f'''(g(x))(g'(x))^3\\
&\quad+3f''(g(x))g'(x)g''(x)
+f'(g(x))g'''(x).
\end{aligned}
$$

The coefficient $3$ counts the three ways to pair two of three differentiation steps. For example,

$$
\frac{d^3}{dx^3}e^{x^2}=(8x^3+12x)e^{x^2}.
$$

The same partition bookkeeping underlies composition of exponential generating functions and relations between moments and cumulants.

## Schröder–Bernstein Property

The principle that **mutual embeddability implies equivalence**:

$$
X\hookrightarrow Y\quad\text{and}\quad Y\hookrightarrow X
\quad\Longrightarrow\quad X\cong Y.
$$

It is a property of a class of objects together with specified meanings of “embedding” and “equivalence,” rather than a theorem valid for every mathematical structure. See [Schröder–Bernstein property](https://en.wikipedia.org/wiki/Schr%C3%B6der%E2%80%93Bernstein_property).

**Sets.** The classical **Cantor–Schröder–Bernstein theorem** says that injections in both directions imply the existence of a bijection. The sets therefore have the same cardinality. The given injections need not be inverses; the theorem asserts that some bijection exists.

**Why the structure matters.** For topological spaces, embeddings in both directions need not imply a homeomorphism. For example, $(0,1)$ embeds into $[0,1]$ by inclusion, while $[0,1]$ embeds into $(0,1)$ by $x\mapsto(x+1)/3$. Yet the spaces are not homeomorphic: $[0,1]$ is compact and $(0,1)$ is not. A bijection of the underlying sets does not resolve this topological difference.

**Order-theoretic viewpoint.** Embeddability usually defines a preorder. The Schröder–Bernstein property says that, after identifying equivalent objects, this becomes a partial order: embeddings in both directions force the two equivalence classes to coincide.

## Birkhoff–von Neumann Theorem

A square matrix is **doubly stochastic** if and only if it is a convex combination of permutation matrices:

$$
B=\sum_{k=1}^m\alpha_kP_k,
\qquad \alpha_k\geq0,\qquad \sum_{k=1}^m\alpha_k=1.
$$

Each $P_k$ has exactly one $1$ in every row and column and zeros elsewhere. Equivalently, the **Birkhoff polytope** of doubly stochastic matrices has precisely the permutation matrices as its vertices. The decomposition need not be unique. See [Vondrák's lecture notes](https://theory.stanford.edu/~jvondrak/MATH233A-2018/Math233-lec15.pdf).

**Example.** The uniform $3\times3$ matrix is an average of three cyclic permutations:

$$
\frac13\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}
=\frac13(I+P+P^2),
\qquad P=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}.
$$

**Constructive idea.** Connect row $i$ to column $j$ when $B_{ij}>0$. Any set of $s$ rows sends total mass $s$ into columns of capacity one, so it has at least $s$ neighboring columns. Hall's marriage theorem therefore supplies a perfect matching, hence a permutation $P$ supported on positive entries. Subtract the smallest matched entry times $P$. Unless the residual is zero, normalize it to row and column sums one and repeat. Each subtraction removes a positive entry, so this process terminates.

**Interpretation.** Every fractional assignment can be realized as a randomized exact assignment, with $B_{ij}$ as its assignment probabilities. A linear cost over doubly stochastic matrices consequently has an optimum at a permutation matrix, explaining the exact linear-programming relaxation of the assignment problem.

**Connection to orthostochastic matrices.** Permutation matrices are orthostochastic, yet their average above is not, as the next entry shows. Thus orthostochastic matrices are not a convex set in dimension three, although their convex hull is the entire Birkhoff polytope.

## Orthostochastic Matrices

A real $n\times n$ matrix $B$ is **orthostochastic** if its entries are the squares of the entries of an orthogonal matrix:

$$
B_{ij}=Q_{ij}^2,\qquad Q^\top Q=I.
$$

Equivalently, $B=Q\odot Q$, where $\odot$ is the entrywise (Hadamard) product, not the matrix product $Q^2$. Every such $B$ is **doubly stochastic**: its entries are nonnegative, and each row and column sums to one because the rows and columns of $Q$ have unit Euclidean norm.

**Example.** For $0\leq p\leq1$,

$$
Q=\begin{pmatrix}\sqrt p&-\sqrt{1-p}\\\sqrt{1-p}&\sqrt p\end{pmatrix}
\quad\Longrightarrow\quad
B=\begin{pmatrix}p&1-p\\1-p&p\end{pmatrix}.
$$

This accounts for every $2\times2$ doubly stochastic matrix.

**Related classes.** Replacing the real orthogonal $Q$ by a complex unitary $U$ and using $B_{ij}=|U_{ij}|^2$ defines a **unistochastic** matrix. Thus orthostochastic $\subseteq$ unistochastic $\subseteq$ doubly stochastic; both inclusions are strict for $n\geq3$. See [Chterental and Đoković](https://arxiv.org/abs/0708.4051).

**Why the converse fails.** The $3\times3$ matrix with every entry equal to $1/3$ is doubly stochastic but not orthostochastic: every putative $Q_{ij}$ would be $\pm1/\sqrt3$, so the inner product of two rows would be a sum of three terms $\pm1/3$, which cannot vanish. It is unistochastic, obtained from the normalized discrete Fourier matrix.

**Spectral connection.** If a real symmetric matrix has eigendecomposition $A=Q\operatorname{diag}(\lambda)Q^\top$, then

$$
\operatorname{diag}(A)=(Q\odot Q)\lambda=B\lambda,
$$

where $\operatorname{diag}(A)$ denotes the vector of diagonal entries. Each diagonal entry is therefore a weighted average of the eigenvalues, with weights supplied by an orthostochastic matrix. This is the link between orthogonal changes of basis, doubly stochastic mixing, and majorization.

## Loewner Order

A partial ordering on symmetric (or Hermitian) matrices where $A \succeq B$ if and only if $A - B$ is positive semi-definite — essentially a way to say one matrix is "greater than or equal to" another by generalizing the notion of $\geq$ from scalars to matrices.

## Principal Submatrices of a PSD Matrix

A quick necessary check for positive semi-definiteness. Let $A$ be symmetric (or Hermitian), so $A \succeq 0$ means $x^\top A x \geq 0$ for every $x$. Testing only vectors $x$ supported on an index set $S \subseteq \{1, \dots, n\}$ gives $x^\top A x = x_S^\top A_{SS}\, x_S$, where $A_{SS}$ keeps the rows and columns in $S$. So **every principal submatrix of a PSD matrix is PSD**. **Building up the intuition.** (i) $x = e_i$ gives $a_{ii} \geq 0$, so every diagonal entry is non-negative. (ii) $x = e_i + e_j$ gives the single scalar condition $a_{ii} + 2a_{ij} + a_{jj} \geq 0$, and $x = e_i - e_j$ gives $a_{ii} - 2a_{ij} + a_{jj} \geq 0$. These are only two directions in the $(i, j)$ plane. To force the whole $2 \times 2$ block $\begin{pmatrix} a_{ii} & a_{ij} \\ a_{ij} & a_{jj} \end{pmatrix}$ to be PSD, let $x = s\, e_i + t\, e_j$ range over *all* $(s, t)$. That gives $a_{ij}^2 \leq a_{ii} a_{jj}$: off-diagonal entries are bounded by the geometric mean of their diagonals. In particular $a_{ii} = 0$ forces the whole $i$-th row and column to vanish. (iii) In general, letting $x$ range over all vectors supported on $S$ tests exactly $A_{SS}$, and $S = \{1, \dots, n\}$ is $A$ itself. **What this does and does not prove.** The argument runs in one direction only: $A \succeq 0 \Rightarrow A_{SS} \succeq 0$ for all $S$. The converse "all principal submatrices PSD $\Rightarrow$ $A$ PSD" is true but empty, since $A$ is one of its own principal submatrices. Checking only the proper submatrices is not enough: $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ has PSD $1 \times 1$ submatrices but eigenvalue $-1$. Submatrix PSDness is a *filter* for rejecting non-PSD matrices cheaply, not a test that certifies PSDness. **The real converse: Sylvester's criterion.** The useful sufficient conditions use determinants. (i) *Positive definite:* $A \succ 0$ iff all $n$ **leading** principal minors $\det A_{[k],[k]}$, $k = 1, \dots, n$, are $> 0$. (ii) *Positive semi-definite:* $A \succeq 0$ iff **all** $2^n - 1$ principal minors (not just leading ones) are $\geq 0$. Leading minors are not enough here: $\begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$ has leading minors $0, 0$ but is not PSD. *Proof of (ii), sufficiency:* $\det(A + tI) = \sum_{k=0}^n E_k(A)\, t^{n-k}$, where $E_k$ is the sum of all $k \times k$ principal minors and $E_0 = 1$. If every $E_k \geq 0$, then $\det(A + tI) \geq t^n > 0$ for all $t > 0$. So $-t$ is never an eigenvalue, and the symmetric $A$ has no negative eigenvalues. *Proof of (i), sufficiency:* induct on $n$. By the induction hypothesis the leading $(n-1) \times (n-1)$ block is PD, so by Cauchy interlacing (see **Min-Max Theorem**) the top $n-1$ eigenvalues of $A$ are positive, so only the smallest one can be $\leq 0$. Then $\det A > 0$ (the product of the eigenvalues) forces it to be positive too. **In practice** one tests PSDness numerically with a Cholesky or $LDL^\top$ factorization (succeeds iff PD, resp. PSD up to pivoting and tolerance) or with the smallest eigenvalue. Minors are mainly a proof tool.

## Partial Trace

A linear map $\mathrm{Tr}_W : \mathcal{L}(V \otimes W) \to \mathcal{L}(V)$ that "traces out" one factor of a tensor product space, generalizing the scalar-valued trace $\mathrm{Tr} : \mathcal{L}(V) \to \mathbb{C}$ to an operator-valued quantity. On product operators it acts by $\mathrm{Tr}_W(R \otimes S) = \mathrm{Tr}(S)\, R$, and this together with linearity determines it uniquely and independently of basis. Concretely, expanding $T \in \mathcal{L}(V \otimes W)$ in a basis $\{|k\rangle\}$ of $W$ as $T = \sum_{k,\ell} T^{(k\ell)} \otimes |k\rangle\langle\ell|$ gives $\mathrm{Tr}_W(T) = \sum_j T^{(jj)}$ — one sums the diagonal $W$-blocks while keeping the $V$-structure intact. **Quantum role:** if a composite system has density matrix $\rho_{AB}$ on $\mathcal{H}_A \otimes \mathcal{H}_B$, the reduced density matrix $\rho_A = \mathrm{Tr}_B(\rho_{AB})$ describes the state of subsystem $A$ alone — it is the unique operator on $\mathcal{H}_A$ that reproduces the correct expectation values $\mathrm{Tr}(\rho_A \, M_A) = \mathrm{Tr}(\rho_{AB}\, (M_A \otimes I_B))$ for every local observable $M_A$. This is the quantum analogue of marginalizing a joint probability distribution. When $\rho_{AB}$ is a pure entangled state, $\rho_A$ is generally *mixed*, and the **Schmidt Decomposition** makes this explicit: the eigenvalues of $\rho_A$ and $\rho_B$ coincide (up to zeros). **Properties:** the partial trace is completely positive and trace-preserving (a CPTP map / quantum channel), and it commutes with the full trace in the sense $\mathrm{Tr}(\mathrm{Tr}_W(T)) = \mathrm{Tr}(T)$. Central to entanglement measures (von Neumann entropy $S(\rho_A)$), open quantum systems (system–environment partitioning), and quantum error correction.

## Tensor Product of Hilbert Spaces

A construction that combines two Hilbert spaces $\mathcal{H}_1$ and $\mathcal{H}_2$ into a new Hilbert space $\mathcal{H}_1 \otimes \mathcal{H}_2$ by taking the algebraic tensor product, equipping it with the inner product $\langle u_1 \otimes u_2, v_1 \otimes v_2 \rangle = \langle u_1, v_1 \rangle \langle u_2, v_2 \rangle$, and completing the space — used extensively in quantum mechanics to describe composite systems.

## Direct Sum of Inner Product Spaces

The "additive" way to combine inner product spaces, as opposed to the multiplicative **Tensor Product of Hilbert Spaces**. On the Cartesian product $V \times W$ with componentwise operations, define
$$\langle (v_1, w_1), (v_2, w_2) \rangle = \langle v_1, v_2 \rangle_V + \langle w_1, w_2 \rangle_W.$$
**Why it is an inner product.** Linearity and (conjugate) symmetry hold in each term, so they hold for the sum. Positive definiteness: $\|(v, w)\|^2 = \|v\|^2 + \|w\|^2$ is a sum of two non-negative numbers, so it vanishes only when $v = 0$ and $w = 0$. The result is written $V \oplus W$. **Properties.** The copies $V \oplus 0$ and $0 \oplus W$ are orthogonal complements of each other, and the norm is Pythagorean: $\|(v, w)\|^2 = \|v\|^2 + \|w\|^2$. Dimensions add, $\dim(V \oplus W) = \dim V + \dim W$, while for the tensor product they multiply. If $V$ and $W$ are complete, so is $V \oplus W$, because a sequence is Cauchy iff both components are. Concretely, $\mathbb{R}^m \oplus \mathbb{R}^n = \mathbb{R}^{m+n}$ with the standard dot product. **External vs. internal.** Conversely, if a Hilbert space has a closed subspace $M$, then $H \cong M \oplus M^\perp$ via $x \mapsto (Px, x - Px)$, with $P$ the orthogonal projection onto $M$. So the external construction and the internal orthogonal decomposition are the same thing. **Variants.** (i) *Weighted sums*, $\alpha\langle v_1, v_2\rangle + \beta\langle w_1, w_2\rangle$ with $\alpha, \beta > 0$. Any positive weights work, and zero or negative weights break definiteness. (ii) *Infinitely many factors*, the **Hilbert direct sum** $\bigoplus_i H_i$. One must restrict to square-summable families, $\sum_i \|x_i\|^2 < \infty$, so that $\sum_i \langle x_i, y_i \rangle$ converges. The full Cartesian product of infinitely many spaces has no such inner product. $\ell^2 = \bigoplus_{n} \mathbb{C}$ is the basic example. (iii) *Direct integrals* $\int^\oplus H_x \, d\mu(x)$, the continuous version, where the sum becomes $\int \langle f(x), g(x) \rangle\, d\mu(x)$. Examples include $L^2(X; H)$ and the spectral theorem for self-adjoint operators with continuous spectrum. (iv) *Graph inner products*, such as the Sobolev inner product $\langle f, g \rangle_{H^1} = \langle f, g \rangle_{L^2} + \langle f', g' \rangle_{L^2}$. This is the direct-sum inner product pulled back along $f \mapsto (f, f')$. In general, for an operator $T$ it is $\langle x, y\rangle + \langle Tx, Ty\rangle$, and $T$ is closed iff its domain is complete in this norm. **Other norms on $V \times W$.** Choices like $\|v\| + \|w\|$ or $\max(\|v\|, \|w\|)$ give equivalent norms with the same topology. They do not satisfy the parallelogram law, so no inner product produces them. Of the $\ell^p$-combinations $(\|v\|^p + \|w\|^p)^{1/p}$, only $p = 2$ comes from an inner product. **Category theory.** With bounded linear maps, $V \oplus W$ is both the product and the coproduct (a *biproduct*), the same as for plain vector spaces. See [Wikipedia: Direct sum of Hilbert spaces](https://en.wikipedia.org/wiki/Hilbert_space#Direct_sums).

## Orthogonal Decomposition into Symmetric and Skew-Symmetric Matrices

The space of **real square matrices** is the orthogonal direct sum of its symmetric and skew-symmetric subspaces. With the Frobenius inner product $\langle A,B\rangle_F=\operatorname{tr}(A^\top B)$, define

$$
\operatorname{Sym}_n=\{S:S^\top=S\},\qquad
\operatorname{Skew}_n=\{K:K^\top=-K\}.
$$

Then

$$
\boxed{\mathbb R^{n\times n}=\operatorname{Sym}_n\oplus\operatorname{Skew}_n,
\qquad \operatorname{Sym}_n^\perp=\operatorname{Skew}_n.}
$$

Every matrix has the unique decomposition

$$
\boxed{A=\underbrace{\frac{A+A^\top}{2}}_{S\text{ symmetric}}
+\underbrace{\frac{A-A^\top}{2}}_{K\text{ skew-symmetric}}.}
$$

**Why orthogonal?** For symmetric $S$ and skew-symmetric $K$,

$$
\operatorname{tr}(SK)=\operatorname{tr}((SK)^\top)
=-\operatorname{tr}(KS)=-\operatorname{tr}(SK)=0.
$$

Here the last equality follows because a real number equal to its negative must vanish. The displayed decomposition spans the whole space, and the intersection is $\{0\}$: a matrix equal to both its transpose and its negative transpose must be zero. The dimensions are $n(n+1)/2$ and $n(n-1)/2$, summing to $n^2$.

**Complex analogue: Hermitian and skew-Hermitian.** Write $A^*=\overline A^\top$. The corresponding parts are

$$
\boxed{A=\underbrace{\frac{A+A^*}{2}}_{H^*=H}
+\underbrace{\frac{A-A^*}{2}}_{K^*=-K}.}
$$

These are the standard [Hermitian and skew-Hermitian parts](https://epubs.siam.org/doi/10.1137/0613038). The scalar field matters: the spaces $\mathcal H_n=\{H:H^*=H\}$ and $\mathcal K_n=\{K:K^*=-K\}$ are **real vector subspaces**, not complex vector subspaces. Multiplication by $i$ takes a Hermitian matrix into a skew-Hermitian one, so $\mathcal K_n=i\mathcal H_n$.

Regard $\mathbb C^{n\times n}$ as a real inner product space with

$$
\langle A,B\rangle_{F,\mathbb R}=\operatorname{Re}\operatorname{tr}(A^*B).
$$

Then

$$
\boxed{\mathbb C^{n\times n}=\mathcal H_n\oplus_{\mathbb R}\mathcal K_n,
\qquad \mathcal H_n^\perp=\mathcal K_n.}
$$

Indeed, $\overline{\operatorname{tr}(HK)}=\operatorname{tr}((HK)^*)=-\operatorname{tr}(KH)=-\operatorname{tr}(HK)$, so the trace is purely imaginary and its real part vanishes. Both summands have real dimension $n^2$, totaling $2n^2$.

They are **not** orthogonal under the complex-valued Frobenius inner product $\operatorname{tr}(A^*B)$: even the $1\times1$ matrices $H=[1]$ and $K=[i]$ have inner product $i\ne0$. Thus the correct Hermitian statement is an orthogonal direct sum **over $\mathbb R$**.

**Projection interpretation.** The half-sum and half-difference formulas are orthogonal projections onto the respective subspaces. They give the nearest symmetric or skew-symmetric matrix (and, in the complex case, the nearest Hermitian or skew-Hermitian matrix) in Frobenius norm. In particular, $\|A\|_F^2=\|S\|_F^2+\|K\|_F^2$ in the real case and $\|A\|_F^2=\|H\|_F^2+\|K\|_F^2$ in the complex case. This is a concrete instance of **Direct Sum of Inner Product Spaces** above.

## Higher-Order Hilbert Spaces

The phrase has two unrelated meanings. One raises the *arity* of the inner product: $2^d$ inputs instead of 2. The other raises the *categorical level*: an inner product whose values are Hilbert spaces instead of numbers.

**Gowers inner products (analytic).** On a finite abelian group $G$ such as $\mathbb{Z}_N$, the order-$d$ Gowers inner product takes $2^d$ functions $f_\omega : G \to \mathbb{C}$, one for each corner $\omega \in \{0,1\}^d$ of a cube:

$$
	\langle (f_\omega)_{\omega} \rangle_{U^d} = \mathbb{E}_{x, h_1, \ldots, h_d \in G} \prod_{\omega \in \{0,1\}^d} \mathcal{C}^{|\omega|} f_\omega\big(x + \omega_1 h_1 + \cdots + \omega_d h_d\big)
$$

Here $\mathcal{C}$ is complex conjugation and $|\omega| = \sum_i \omega_i$, so the slots with odd $|\omega|$ are conjugated. For $d = 1$ this is $\mathbb{E}_x f_0(x)\, \mathbb{E}_y \overline{f_1(y)}$. Putting the same $f$ in every slot gives a nonnegative number, and $\|f\|_{U^d} = \langle (f)_\omega \rangle_{U^d}^{1/2^d}$ is the **Gowers uniformity norm**.

- *Norm or seminorm:* $U^d$ is a norm for $d \ge 2$. $\|f\|_{U^1} = |\mathbb{E} f|$ is only a seminorm.
- *$d = 2$:* $\|f\|_{U^2}^4 = \sum_\xi |\hat f(\xi)|^4$, so $U^2$ measures correlation with linear phases.
- *Cauchy–Schwarz analogue:* the **Gowers–Cauchy–Schwarz inequality** $|\langle (f_\omega) \rangle_{U^d}| \le \prod_\omega \|f_\omega\|_{U^d}$ plays the role of $|\langle f, g \rangle| \le \|f\| \|g\|$. It is proved by applying ordinary Cauchy–Schwarz once per cube direction.
- *Inverse theorem:* large $\|f\|_{U^d}$ forces correlation with a polynomial phase of degree $d-1$, or more generally a $(d-1)$-step nilsequence (Green, Tao, and Ziegler, 2012).

Gowers introduced these norms for a quantitative proof of Szemerédi's theorem (2001). The ergodic analogue is the **Host–Kra seminorms** on $L^\infty(\mu)$ of a measure-preserving system. They come with a tower of factors $Z_0 \subseteq Z_1 \subseteq \cdots$, each a compact abelian group extension of the previous one. $Z_1$ is the Kronecker factor, and each $Z_k$ is an inverse limit of $k$-step nilsystems. These factors are *characteristic* for the multiple ergodic averages $\frac{1}{N} \sum_{n=1}^N T^n f_1 \cdots T^{kn} f_k$: the averages are unchanged in $L^2$ if each $f_i$ is replaced by its conditional expectation on the right factor (Host and Kra, 2005).

**2-Hilbert spaces (categorified).** Baez (1997) defines an **H\*-category** as a $\mathbb{C}$-linear category in which each $\mathrm{Hom}(X, Y)$ is a Hilbert space and there is an antilinear map $* : \mathrm{Hom}(X, Y) \to \mathrm{Hom}(Y, X)$ with $f^{**} = f$, $(fg)^* = g^* f^*$, and

$$
	\langle fg, h \rangle = \langle g, f^* h \rangle = \langle f, h g^* \rangle
$$

A **2-Hilbert space** is an abelian H\*-category. The dictionary with ordinary Hilbert spaces:

| Hilbert space | 2-Hilbert space |
| :--- | :--- |
| vectors $x$ | objects $X$ |
| $\langle x, y \rangle \in \mathbb{C}$ | $\mathrm{Hom}(X, Y) \in \mathbf{Hilb}$ |
| $x + y$ | $X \oplus Y$ |
| orthonormal basis $e_i$ | simple objects $E_i$, with $\mathrm{Hom}(E_i, E_j) \cong \delta_{ij}\, \mathbb{C}$ |
| $x = \sum_i c_i e_i$ | $X \cong \bigoplus_i V_i \otimes E_i$ with multiplicity spaces $V_i \in \mathbf{Hilb}$ |
| $\mathbb{C}^n$ | $\mathbf{Hilb}^n$ |

The basic example is $\mathbf{Hilb}$ itself (finite-dimensional Hilbert spaces), which plays the role of $\mathbb{C}$. Another is the category of finite-dimensional unitary representations of a compact group $G$. Its morphisms are the intertwiners, with the trace inner product $\langle \phi, \psi \rangle = \mathrm{Tr}(\phi^* \psi)$ up to normalization. Its simple objects are the irreducible representations, and Schur's lemma gives $\mathrm{Hom}(E_i, E_j) \cong \delta_{ij}\, \mathbb{C}$. A 2-Hilbert space has no tensor product of objects. Adding one gives a *2-H\*-algebra* or a *symmetric 2-Hilbert space*, which Baez uses to recover the representation category of a compact group, a categorified Doplicher–Roberts theorem. These structures appear in topological quantum field theory and higher gauge theory.

**Sources.** W. T. Gowers (2001), [A new proof of Szemerédi's theorem](https://doi.org/10.1007/s00039-001-0332-9), *GAFA* **11**, 465–588. Bernard Host and Bryna Kra (2005), [Nonconventional ergodic averages and nilmanifolds](https://doi.org/10.4007/annals.2005.161.397), *Annals of Mathematics* **161**, 397–488. Ben Green, Terence Tao, and Tamar Ziegler (2012), [An inverse theorem for the Gowers $U^{s+1}[N]$-norm](https://doi.org/10.4007/annals.2012.176.2.11), *Annals of Mathematics* **176**, 1231–1372. John C. Baez (1997), [Higher-Dimensional Algebra II: 2-Hilbert Spaces](https://arxiv.org/abs/q-alg/9609018), *Advances in Mathematics* **127**, 125–189.

## Universal Property

A way of defining a mathematical object by specifying how it relates to all other objects of a given kind — if an object $X$ satisfies a universal property, then any other object doing the same thing must factor through $X$ uniquely, characterizing $X$ up to unique isomorphism. This is the core idea behind constructions like products, coproducts, tensor products, and free objects in category theory.

## Darboux Sum

For a bounded function $f : [a, b] \to \mathbb{R}$ and a partition $P = \{a = x_0 < x_1 < \dots < x_n = b\}$, the **lower** and **upper** Darboux sums are
$$L(f, P) = \sum_{i=1}^n m_i (x_i - x_{i-1}), \qquad U(f, P) = \sum_{i=1}^n M_i (x_i - x_{i-1}),$$
where $m_i = \inf_{[x_{i-1}, x_i]} f$ and $M_i = \sup_{[x_{i-1}, x_i]} f$. Geometrically, $L(f,P)$ is the total area of the tallest rectangles fitting *under* the graph on each subinterval, and $U(f,P)$ is the area of the shortest rectangles covering it *from above*. Refining $P$ makes $L$ non-decreasing and $U$ non-increasing. The **lower** and **upper Darboux integrals** are $\underline{\int_a^b} f = \sup_P L(f,P)$ and $\overline{\int_a^b} f = \inf_P U(f,P)$; $f$ is **Darboux-integrable** when they agree, and the common value is $\int_a^b f$. **Relation to Riemann sums.** A Riemann sum picks an arbitrary sample point in each subinterval, while Darboux picks the supremum / infimum — so every Riemann sum is sandwiched $L \leq \sum f(\xi_i)\Delta x_i \leq U$. Darboux and Riemann integrability are *equivalent* (same class of functions, same value), but Darboux's formulation is usually easier to reason with: it replaces the quantifier "for every choice of sample points" with a cleaner sup/inf, making proofs of properties like linearity, monotonicity, and the Cauchy criterion (integrability iff $U(f,P) - L(f,P)$ can be made arbitrarily small) nearly mechanical.

## Distribution (Generalized Function)

A continuous linear functional on smooth, compactly supported "test functions". It is the framework in which the Dirac delta, derivatives of non-differentiable functions, and many PDE solutions become honest mathematical objects ([Wikipedia](https://en.wikipedia.org/wiki/Distribution_(mathematical_analysis))). **Definition.** For open $\Omega \subseteq \mathbb{R}^n$, let $\mathcal{D}(\Omega) = C_c^\infty(\Omega)$ be the test functions. Here $\varphi_k \to \varphi$ means all supports lie in one fixed compact set and every derivative $\partial^\alpha \varphi_k \to \partial^\alpha \varphi$ uniformly. A **distribution** is a linear map $T : \mathcal{D}(\Omega) \to \mathbb{C}$, written $\varphi \mapsto \langle T, \varphi \rangle$, that is continuous in this sense. Equivalently, for each compact $K$ there are $C, N$ with $|\langle T, \varphi\rangle| \leq C \sum_{|\alpha| \leq N} \sup |\partial^\alpha \varphi|$ for all $\varphi$ supported in $K$. The space of distributions is the dual space $\mathcal{D}'(\Omega)$. **Examples.** (i) *Functions:* any locally integrable $f$ defines $\langle T_f, \varphi\rangle = \int f \varphi$, and $f \mapsto T_f$ is injective up to a.e. equality. So functions embed into distributions, which is why they are called *generalized* functions. (ii) *Dirac delta:* $\langle \delta_a, \varphi \rangle = \varphi(a)$. No locally integrable $f$ satisfies $\int f\varphi = \varphi(0)$ for all $\varphi$, so $\delta$ is a functional with no function behind it. (iii) *Measures:* every Radon measure $\mu$ gives $\varphi \mapsto \int \varphi\, d\mu$. These are exactly the distributions of order $0$ ($N = 0$ above). (iv) *Principal value:* $\langle \mathrm{p.v.}\tfrac{1}{x}, \varphi\rangle = \lim_{\varepsilon \to 0} \int_{|x| > \varepsilon} \tfrac{\varphi(x)}{x}\, dx$ makes sense even though $1/x$ is not locally integrable. **Derivatives by duality.** Integration by parts against a compactly supported $\varphi$ has no boundary terms, which motivates the definition
$$\langle \partial^\alpha T, \varphi \rangle \;=\; (-1)^{|\alpha|} \langle T, \partial^\alpha \varphi \rangle.$$
Every distribution is therefore infinitely differentiable, and differentiation is continuous on $\mathcal{D}'$. For example, the Heaviside step $H$ has $H' = \delta$, since $-\int_0^\infty \varphi' = \varphi(0)$. Likewise $|x|'' = 2\delta$, and $\langle \delta', \varphi\rangle = -\varphi'(0)$. When $\partial^\alpha T_f$ is itself a function, it is the *weak derivative* of $f$, and Sobolev spaces $W^{k,p}$ are the $L^p$ functions whose weak derivatives up to order $k$ are in $L^p$. **Limitations.** Distributions can be multiplied by smooth functions, $\langle gT, \varphi\rangle = \langle T, g\varphi\rangle$, but there is no product of two distributions that is associative and agrees with ordinary multiplication on continuous functions (Schwartz's impossibility theorem, 1954). Expressions like $\delta^2$ are meaningless, which is a recurring headache in quantum field theory. **Fourier transform.** Using the larger test space of rapidly decreasing Schwartz functions $\mathcal{S}$ gives the **tempered distributions** $\mathcal{S}' \subset \mathcal{D}'$. On these the Fourier transform extends by duality, $\langle \hat T, \varphi \rangle = \langle T, \hat\varphi \rangle$. Then $\hat\delta = 1$ and the transform of a constant is a multiple of $\delta$, so polynomials, $\sin$, and periodic functions all have Fourier transforms. **Fundamental solutions.** For a linear differential operator $L$, a distribution $E$ with $LE = \delta$ is a *fundamental solution* (Green's function), and $u = E * f$ solves $Lu = f$. For example, $\Delta\bigl(-\tfrac{1}{4\pi |x|}\bigr) = \delta$ in $\mathbb{R}^3$, which is Coulomb's law. The Malgrange–Ehrenpreis theorem says every nonzero constant-coefficient linear PDE has one. **Duality view.** In finite dimensions an inner product identifies every linear functional with a vector (see the post *Convex Geometry and Duality, Part 2*). Distributions show what happens in the infinite-dimensional setting: the pairing $\int f\varphi$ embeds functions into $\mathcal{D}'$, but the embedding is far from onto. Functionals like $\delta$ have no representer, and distribution theory works directly with the functionals instead. **History.** Physicists (Heaviside, Dirac) used $\delta$ formally, and Sobolev (1936) anticipated the idea for PDE. Laurent Schwartz built the general theory in 1945–1950 (*Théorie des distributions*) and received the Fields Medal for it in 1950.

## Integral of Inverse Functions

If $f : [a, b] \to [c, d]$ is continuous and strictly monotonic (so $f^{-1}$ exists), with $f(a) = c$ and $f(b) = d$, then
$$\int_a^b f(x)\, dx \;+\; \int_c^d f^{-1}(y)\, dy \;=\; bd - ac.$$
Equivalently, with $F$ any antiderivative of $f$, an antiderivative of $f^{-1}$ is $\int f^{-1}(y)\,dy = y f^{-1}(y) - F(f^{-1}(y)) + C$ — a useful identity when $f^{-1}$ has no elementary antiderivative but $f$ does (e.g., $\int \log y\, dy$ from $\int e^x\, dx$, or $\int \arcsin y\, dy$ from $\int \sin x\, dx$). **Proof without words.** The identity is the quintessential proof-without-words: in the $xy$-plane, the region under the graph of $f$ from $a$ to $b$ and the region under the graph of $f^{-1}$ from $c$ to $d$ fit together — *along the curve itself* — to tile the rectangle $[0,b] \times [0,d]$ minus $[0,a]\times[0,c]$, whose area is exactly $bd - ac$. Seen as areas, the two integrals are complementary slices of the same rectangle across the diagonal $y = f(x)$. **History.** Published by Charles-Ange Laisant (1905), independently rediscovered several times (Caprilli 1912, Parker 1955, Key 1994 for a Darboux-integral version without differentiability). **Connection to Young's inequality / Legendre transform.** Generalizing: for monotonically increasing $f$ with $f(0) = 0$, Young's inequality $ab \leq \int_0^a f(x)\, dx + \int_0^b f^{-1}(y)\, dy$ (equality iff $b = f(a)$) is the convex-analysis shadow of this identity, and the Legendre transform $f^*(p) = \sup_x(px - f(x))$ formalizes the same "swap of axes" systematically.

## Legendre Transformation

An involutive transform that converts a convex function $f : \mathbb{R}^n \to \mathbb{R}$ into its **convex conjugate** (a.k.a. Fenchel conjugate)
$$f^*(p) \;=\; \sup_{x \in \mathrm{dom}(f)} \bigl( p^\top x - f(x) \bigr).$$
For differentiable strictly convex $f$ the supremum is attained at the unique $x$ solving $\nabla f(x) = p$, and $f^*(p) = p^\top x(p) - f(x(p))$. **Geometric picture.** Parameterizing $f$ by *slope* instead of *position*: $-f^*(p)$ is the $y$-intercept of the tangent line to $y = f(x)$ whose slope is $p$, so $f^*$ encodes the same function as an envelope of tangent lines. **Involution.** For convex lower-semicontinuous $f$, $f^{**} = f$ — the transform is self-inverse. (For non-convex $f$, $f^{**}$ is the convex envelope, the largest convex minorant.) **Derivative relation.** $\nabla f^*$ and $\nabla f$ are mutual inverses as maps between "primal" and "dual" coordinates: $p = \nabla f(x) \iff x = \nabla f^*(p)$. This is the multivariate generalization of the one-dimensional integral-of-inverse-functions identity — the conjugate's derivative is the inverse of the original's derivative. **Young–Fenchel inequality.** $f(x) + f^*(p) \geq x^\top p$ for all $x, p$, with equality iff $p = \nabla f(x)$ (equivalently $x \in \partial f^*(p)$). Setting $f(x) = |x|^p/p$ for $p > 1$ recovers the classical Young inequality with $f^*(q) = |q|^{p'}/p'$ and $1/p + 1/p' = 1$. **Applications.** (i) *Analytical mechanics:* Hamiltonian $H(q, p)$ is the Legendre transform of the Lagrangian $L(q, \dot q)$ in the velocity variable, swapping $\dot q \leftrightarrow p$. (ii) *Thermodynamics:* internal energy $U(S, V)$ transforms to Helmholtz $F(T, V) = U - TS$, Gibbs $G(T, p)$, enthalpy $H(S, p)$ — each Legendre transform swapping an extensive variable for its conjugate intensive one. (iii) *Convex optimization:* Lagrangian duality, Fenchel–Rockafellar duality ($\inf f(Ax) + g(x) = \sup -f^*(-y) - g^*(A^\top y)$), proximal operators, entropy regularization (log-partition function and its dual in max-ent / exponential-family modeling). (iv) *Information theory:* the KL divergence and cumulant-generating function / rate function pairs in large deviations are Legendre-dual.

## Young's Inequality for Products

For non-negative reals $a, b \geq 0$ and *conjugate exponents* $p, q > 1$ satisfying $\tfrac{1}{p} + \tfrac{1}{q} = 1$,
$$ab \;\leq\; \frac{a^p}{p} + \frac{b^q}{q},$$
with equality iff $a^p = b^q$. **Proofs.** (i) *Concavity of log:* write $ab = \exp(\tfrac{1}{p}\log a^p + \tfrac{1}{q}\log b^q)$ and apply Jensen's inequality to the concave $\log$. (ii) *Geometric / integral form:* the rectangle $[0,a] \times [0,b]$ is covered by the union of the region under $y = x^{p-1}$ from $0$ to $a$ (area $a^p/p$) and the region under its inverse $x = y^{q-1}$ from $0$ to $b$ (area $b^q/q$) — this is literally the integral-of-inverse-functions picture specialized to a power function. (iii) *Legendre transform:* for $f(x) = x^p/p$ the convex conjugate is $f^*(y) = y^q/q$ (precisely when $1/p + 1/q = 1$), and Young's inequality is the Fenchel inequality $ab \leq f(a) + f^*(b)$. **Role in analysis.** It is the workhorse lemma used to prove **Hölder's inequality** $\int |fg| \leq \|f\|_p \|g\|_q$ (apply pointwise after normalization), which in turn gives the duality of $L^p$ and $L^q$, the triangle inequality for $L^p$ norms (Minkowski), and interpolation results like Riesz–Thorin. **Peter–Paul variant** ("Young's inequality with $\varepsilon$"): for any $\varepsilon > 0$,
$$ab \;\leq\; \frac{a^2}{2\varepsilon} + \frac{\varepsilon b^2}{2},$$
a parameterized bound used ubiquitously in PDE a priori estimates to absorb a "bad" cross-term into a coercive quadratic on one side — the name captures the tradeoff of robbing one term's control to pay off another.

## K-SVD

A dictionary learning algorithm that iteratively learns an overcomplete dictionary $D$ and sparse codes $X$ to represent data as $Y \approx DX$, by alternating between sparse coding (e.g. via OMP) and updating each dictionary atom using a rank-1 SVD approximation — a generalization of K-means where each signal can use multiple atoms instead of just one.

## Sparse Approximation

The problem of representing a signal $y$ as a linear combination of as few columns as possible from a (typically overcomplete) dictionary $D$, i.e. finding the sparsest $x$ such that $y \approx Dx$ — solved approximately via methods like matching pursuit, OMP, or basis pursuit ($\ell_1$ relaxation).

## Sparse Dictionary Learning

The problem of jointly learning a dictionary $D$ *and* sparse codes $X$ from data $Y$, unlike sparse approximation which assumes a fixed dictionary — the learned dictionary adapts to the data and typically yields much sparser representations than predefined bases like Fourier or wavelets. Algorithms include K-SVD, MOD, and online dictionary learning.

## Sparse Autoencoder (SAE)

An autoencoder with a sparsity constraint on the hidden layer activations — by penalizing the network so that only a few neurons activate for any given input, it learns a compressed, interpretable overcomplete representation. Recently used in mechanistic interpretability to decompose neural network activations into human-readable features.

## Sparse PCA

A variant of PCA that adds a sparsity constraint (e.g. $\ell_1$ penalty) on the loadings so that each principal component depends on only a few original variables — trading off some explained variance for much more interpretable components.

## Nonlinear Eigenproblem

A generalization of the standard eigenvalue problem $Ax = \lambda x$ to $M(\lambda)x = 0$, where the matrix $M$ depends nonlinearly on the eigenvalue $\lambda$ — arises naturally in vibration analysis, stability problems, and delay differential equations.

## Generalized Eigenvalue Problem

The problem of finding scalar $\lambda$ and vector $x$ satisfying $Ax = \lambda Bx$ for two matrices $A$ and $B$ — reduces to the standard eigenvalue problem when $B = I$. Common in mechanics (mass and stiffness matrices), Fisher's discriminant analysis, and canonical correlation analysis.

## Matrix Pencil

A one-parameter family of matrices that depends on a scalar $\lambda$. The most common case is the **linear pencil** $A - \lambda B$ (also written $(A, B)$) for $A, B \in \mathbb{C}^{n \times n}$. More generally, a matrix polynomial $L(\lambda) = \sum_{i=0}^{\ell} \lambda^i A_i$ is a pencil of degree $\ell$. The **eigenvalues** of the pencil are the $\lambda$ for which $A - \lambda B$ is singular, i.e. the roots of $\det(A - \lambda B) = 0$. A nonzero $x$ with $(A - \lambda B)x = 0$ is an eigenvector, so studying the pencil is the same as solving the generalized eigenvalue problem $Ax = \lambda Bx$ ([Wikipedia](https://en.wikipedia.org/wiki/Matrix_pencil)).

- **Regular vs. singular.** The pencil is **regular** if $\det(A - \lambda B)$ is not identically zero as a polynomial in $\lambda$. It is **singular** if $\det(A - \lambda B) \equiv 0$, which makes every $\lambda$ a solution and leaves the eigenvalues undefined. A regular pencil has at most $n$ finite eigenvalues: exactly $n$ when $B$ is invertible, where they are the eigenvalues of $B^{-1}A$. When $B$ is singular, $\deg \det(A - \lambda B) < n$, and the missing eigenvalues are counted as **infinite eigenvalues**, which are the zero eigenvalues of the reversed pencil $B - \mu A$ with $\mu = 1/\lambda$.
- **Equivalence and canonical forms.** Two pencils are **strictly equivalent** if $(A', B') = (PAQ, PBQ)$ for invertible $P, Q$. This preserves the eigenvalues and their multiplicities. Regular pencils have the **Weierstrass canonical form** (Jordan blocks for the finite eigenvalues, nilpotent blocks for the infinite ones). Singular pencils have the more general **Kronecker canonical form**, which adds blocks for the left and right minimal indices.
- **Hermitian definite pencils.** If $A$ is Hermitian and $B$ is Hermitian positive definite, all eigenvalues are real and the eigenvectors can be chosen $B$-orthonormal ($X^* B X = I$, $X^* A X = \Lambda$). With the Cholesky factorization $B = LL^*$, the problem reduces to the standard Hermitian eigenproblem $L^{-1} A L^{-*}$. This is the mass–stiffness setting in mechanics.
- **Computation.** Explicitly forming $B^{-1}A$ is unstable when $B$ is ill-conditioned. The standard method is the **QZ algorithm**, which computes the **generalized Schur form** $Q^* A Z = S$, $Q^* B Z = T$ ($S$ and $T$ upper triangular, $Q$ and $Z$ unitary). The eigenvalues are $\lambda_i = s_{ii}/t_{ii}$, with $t_{ii} = 0$ signalling an infinite eigenvalue.
- **Related.** Higher-degree pencils, such as the quadratic eigenvalue problem $\lambda^2 M + \lambda C + K$, are solved by **linearization** to a $2n \times 2n$ linear pencil. In signal processing, the *matrix pencil method* estimates the frequencies and damping of a sum of complex exponentials from the generalized eigenvalues of a pencil built from shifted Hankel matrices.

## Quadratic Eigenvalue Problem

Finding $\lambda$ and $x$ satisfying $(\lambda^2 M + \lambda C + K)x = 0$ — a special case of the nonlinear eigenproblem where the matrix depends quadratically on $\lambda$. Arises in damped vibration systems where $M$, $C$, and $K$ are the mass, damping, and stiffness matrices respectively.

## Bonnet's and Price's Theorems (Gaussian-Expectation Gradients)

Two identities for differentiating a Gaussian expectation with respect to its parameters — the workhorse tools for **Gaussian variational inference** and related parameter-space gradient methods in probabilistic ML. Let $q(x) = \mathcal{N}(x;\mu,\Sigma)$ and $f : \mathbb{R}^n \to \mathbb{R}$ be sufficiently smooth with enough tail decay.

**Bonnet's theorem (gradient w.r.t. the mean).**
$$\nabla_\mu\,\mathbb{E}_{q}[f(x)] \;=\; \mathbb{E}_{q}\!\left[\nabla_x f(x)\right].$$
Pulls the mean-gradient through the expectation as the expectation of the gradient — a one-line consequence of $\partial_{\mu_i} q(x) = -\partial_{x_i} q(x)$ (visible from the Gaussian density's dependence on $x - \mu$), followed by integration by parts.

**Price's theorem (gradient w.r.t. the covariance).**
$$\nabla_\Sigma\,\mathbb{E}_{q}[f(x)] \;=\; \tfrac{1}{2}\,\mathbb{E}_{q}\!\left[\nabla^2_x f(x)\right].$$
Covariance-gradient equals half the expected Hessian — follows from $\partial_{\Sigma_{ij}} q(x) = \tfrac{1}{2}\,\partial^2_{x_i x_j} q(x)$ (a direct calculation from the Gaussian density) plus integration by parts twice. Component-wise, $\partial\,\mathbb{E}_q[f]/\partial \Sigma_{ij} = \tfrac{1}{2}\,\mathbb{E}_q[\partial^2 f/\partial x_i\,\partial x_j]$.

**Why they matter.**
- **Gaussian VI / ELBO gradients.** When the variational family is $q_\phi = \mathcal{N}(\mu,\Sigma)$ and the target $f(x) = \log p(x,\mathcal{D}) - \log q_\phi(x)$ is differentiable, Bonnet and Price together give $\nabla_\phi\,\mathrm{ELBO}$ in closed form — no sampling, no score-function estimator variance. They are the analytic counterpart to the reparameterization trick and produce the same gradients.
- **Natural-evolution strategies.** Parameter-space gradient estimators in black-box optimization use exactly these identities to update a Gaussian search distribution from function evaluations.
- **Stein-type identities.** Bonnet is the multivariate analogue of **Stein's lemma** $\mathbb{E}[(X-\mu)f(X)] = \sigma^2\,\mathbb{E}[f'(X)]$ (scalar case); Price is its second-order analogue. Both are instances of integration by parts against the Gaussian density.
- **History.** Price (1958) introduced the covariance-derivative identity in a signal-processing context (correlations at the output of a nonlinear device driven by Gaussian input); Bonnet's mean-derivative companion is named for Georges Bonnet in the same tradition. Murphy's *Probabilistic Machine Learning* book uses them together to derive Gaussian-VI gradients.

**Tail conditions.** Both identities require $f$ and its derivatives to grow subexponentially at infinity so that the boundary terms in integration by parts vanish — for bounded or polynomial-growth $f$ this is automatic.

## Preconditioning

$$Ax = b \implies MAx = Mb, \quad M \approx A^{-1}$$

$MA$ has a lower condition number than $A$, so iterative methods converge faster. But a better $M$ means more expensive to compute — at the limit $M = A^{-1}$ you've already solved the problem, so you're always paying part of the cost you were trying to avoid. A common example is ILU (Incomplete LU factorization), which computes an approximate $LU$ decomposition of $A$ by dropping small fill-in entries to keep it sparse, then uses $M = (LU)^{-1}$ as the preconditioner.

## Krylov Subspace

Given $A \in \mathbb{R}^{n \times n}$ and $b \in \mathbb{R}^n$, the order-$k$ **Krylov subspace** is

$$\mathcal{K}_k(A, b) = \operatorname{span}\{b, Ab, A^2 b, \ldots, A^{k-1} b\}.$$

It is the natural search space for iterative methods that only access $A$ through matrix-vector products — you never form $A^{-1}$, you just keep multiplying by $A$ and take the best approximation inside $\mathcal{K}_k$. The canonical algorithms are all projections onto $\mathcal{K}_k$ under different optimality criteria: **Conjugate Gradient** (SPD $A$, minimize the $A$-norm of the error), **MINRES** (symmetric $A$, minimize $\|b - Ax\|_2$), **GMRES** (general $A$, same residual minimization via Arnoldi), **Lanczos** (symmetric eigenvalue approximation), and **Arnoldi** (nonsymmetric eigenvalue approximation). The SVD / eigendecomposition approximations these produce are exactly how **randomized SVD** and block-Krylov sketches get their accuracy guarantees — $\mathcal{K}_k(A, \Omega)$ for a random start $\Omega$ captures the dominant singular subspace of $A$ in $k$ matvecs.

Three facts worth keeping in hand. **(1) Nested and $A$-invariant in the limit:** $\mathcal{K}_1 \subseteq \mathcal{K}_2 \subseteq \cdots$ stabilizes once $\mathcal{K}_k = \mathcal{K}_{k+1}$, at which point it is an $A$-invariant subspace containing $b$ — this is the grade of $b$ with respect to $A$, and equals the degree of the minimal polynomial of $A$ restricted to $b$. **(2) Polynomial characterization:** $x \in \mathcal{K}_k(A, b)$ iff $x = p(A) b$ for some polynomial $p$ of degree $< k$, so Krylov methods are equivalently a search over degree-$(k-1)$ polynomials in $A$, and convergence rates follow from polynomial approximation bounds on the spectrum of $A$ (Chebyshev for CG, the key reason clustering eigenvalues via preconditioning accelerates convergence). **(3) Ill-conditioning of the raw basis:** $\{b, Ab, A^2 b, \ldots\}$ numerically collapses to the dominant eigenvector — the power iteration effect — so implementations orthogonalize on the fly (Arnoldi / Lanczos recurrences) rather than working in the monomial basis.

Closely related to **Preconditioning** above: a good preconditioner $M \approx A^{-1}$ works by replacing the spectrum of $A$ with the much more clustered spectrum of $MA$, shrinking the polynomial-approximation problem that governs Krylov convergence.

## Successive Over-Relaxation (SOR)

Classical stationary iterative solver for $Ax = b$. Split $A = D + L + U$ into diagonal, strict-lower, and strict-upper parts. **Jacobi** uses $x^{(k+1)} = D^{-1}(b - (L+U)x^{(k)})$; **Gauss–Seidel** uses the most recent iterates in place, $(D+L)x^{(k+1)} = b - U x^{(k)}$. **SOR** extrapolates each Gauss–Seidel update by a relaxation parameter $\omega \in (0, 2)$:

$$x_i^{(k+1)} = (1 - \omega)\, x_i^{(k)} + \frac{\omega}{a_{ii}}\left(b_i - \sum_{j < i} a_{ij} x_j^{(k+1)} - \sum_{j > i} a_{ij} x_j^{(k)}\right).$$

In matrix form, $(D + \omega L)\, x^{(k+1)} = \omega b + [(1-\omega) D - \omega U]\, x^{(k)}$. $\omega = 1$ recovers Gauss–Seidel; $\omega > 1$ is **over-relaxation** (accelerates convergence on well-conditioned SPD systems), $\omega < 1$ is **under-relaxation** (stabilizes otherwise-divergent iterations). Convergence requires the spectral radius of the iteration matrix $M_\omega = (D + \omega L)^{-1}[(1-\omega) D - \omega U]$ to be $< 1$; **Kahan's theorem** gives the necessary condition $\omega \in (0, 2)$, and for SPD $A$ this is also sufficient (**Ostrowski–Reich**).

For consistently-ordered matrices (the model case being 5-point finite-difference Laplacians), **Young's theorem** gives the optimal $\omega^\star = 2/(1 + \sqrt{1 - \rho_J^2})$ where $\rho_J$ is the Jacobi spectral radius, and the resulting asymptotic convergence factor is $\omega^\star - 1$ — an order-of-magnitude speedup over Gauss–Seidel when $\rho_J \to 1$. Largely displaced as a standalone solver by Krylov methods and multigrid, but still alive as a **smoother** inside multigrid (relax high-frequency error modes cheaply) and as a **preconditioner** ($M = (D + \omega L) D^{-1} (D + \omega U)/\omega(2-\omega)$ is the symmetric SOR / SSOR preconditioner used with CG).

## Symmetric → Normal → Commuting Family

A chain of increasingly general diagonalizability results. **Symmetric:** $[A, A^T] = 0$ implies there exists an orthonormal basis of eigenvectors. **Normal:** $[A, A^*] = 0$ implies there exists a unitary matrix that diagonalizes $A$. **Commuting family:** $[A_i, A_j] = 0$ for all normal $A_i, A_j$ implies there exists a single unitary matrix that simultaneously diagonalizes all of them.

## Total Sum of Squares (TSS / SST)

The total variability of a response variable around its mean, $\mathrm{TSS} = \sum_{i=1}^n (y_i - \bar y)^2$, where $\bar y = \frac{1}{n}\sum_i y_i$. It is $(n-1)$ times the sample variance of $y$, and serves as the baseline "how much is there to explain" against which model fit is measured. **Fundamental decomposition** (for any linear model fit with an intercept so that residuals have zero mean and are uncorrelated with fitted values):
$$\underbrace{\sum_i (y_i - \bar y)^2}_{\mathrm{TSS}} \;=\; \underbrace{\sum_i (\hat y_i - \bar y)^2}_{\mathrm{ESS \; (explained)}} \;+\; \underbrace{\sum_i (y_i - \hat y_i)^2}_{\mathrm{RSS \; (residual)}}.$$
This is the Pythagorean decomposition in $\mathbb{R}^n$ of the centered response into its projection onto the column space of the design (minus the constant) and the orthogonal residual. It underlies the **coefficient of determination** $R^2 = \mathrm{ESS}/\mathrm{TSS} = 1 - \mathrm{RSS}/\mathrm{TSS}$ — the fraction of variability accounted for by the model. **In ANOVA:** TSS splits into between-group and within-group sums of squares, and the $F$-statistic is a ratio of mean squares formed from these pieces. **In MANOVA** the scalar decomposition generalizes to a matrix identity $T = B + W$ on sum-of-squares-and-products (SSP) matrices. **Caveat:** the decomposition $\mathrm{TSS} = \mathrm{ESS} + \mathrm{RSS}$ requires an intercept (or that $\hat y$ and residuals are mean-consistent); for regression through the origin it fails, and $R^2$ defined this way can be negative or exceed $1$.

**Video:** [Sum of squares, variance, and standard deviation — visual explainer](https://youtu.be/R-8B2S4KxjI).

## Sum of Squares and Products (SSP) Matrix

The multivariate generalization of the sum of squares: where a scalar response gives $\sum_i (y_i - \bar y)^2 \in \mathbb{R}$, a vector response $y_i \in \mathbb{R}^q$ gives the **total SSP matrix** $T = \sum_i (y_i - \bar y)(y_i - \bar y)^\top \in \mathbb{R}^{q \times q}$ — the (unnormalized) sample covariance, with diagonal entries the per-dimension sums of squares and off-diagonals the sums of cross-products. In **MANOVA** the scalar ANOVA identity $\mathrm{TSS} = \mathrm{SS}_{\mathrm{between}} + \mathrm{SS}_{\mathrm{within}}$ lifts verbatim to matrices:
$$T \;=\; B \;+\; W,$$
where $W = \sum_g \sum_{i \in g}(y_{gi} - \bar y_g)(y_{gi} - \bar y_g)^\top$ is the **within-groups** SSP matrix (pooled group-centered scatter) and $B = \sum_g n_g (\bar y_g - \bar y)(\bar y_g - \bar y)^\top$ is the **between-groups** SSP matrix (cf. [Total sum of squares — MANOVA partition](https://en.wikipedia.org/wiki/Total_sum_of_squares)). The partition is a two-line bookkeeping identity: write $y_{gi} - \bar y = (y_{gi} - \bar y_g) + (\bar y_g - \bar y)$, square out the outer product, and note that the cross-term $\sum_{i \in g}(y_{gi} - \bar y_g)(\bar y_g - \bar y)^\top$ vanishes for each group because $\sum_{i \in g}(y_{gi} - \bar y_g) = 0$. With $N$ total observations and $K$ groups, the associated **degrees of freedom** mirror scalar ANOVA exactly: $\mathrm{df}(T) = N - 1$, $\mathrm{df}(B) = K - 1$, $\mathrm{df}(W) = N - K$.

**MANOVA test statistics.** Wilks' $\Lambda = |W|/|T|$, Pillai's trace $\mathrm{tr}(B(B+W)^{-1})$, Lawley–Hotelling $\mathrm{tr}(W^{-1}B)$, and Roy's largest root are all invariants of the generalized eigenvalue problem $B v = \lambda W v$ — they are different symmetric functions of the $\lambda_i$'s, so they differ in power against different alternatives but agree under the null. Up to scaling, $T/(N-1) = \hat\Sigma$ is the pooled **sample covariance** and $W/(N-K) = \hat\Sigma_W$ is the **pooled within-class covariance** — the workhorse estimators for multivariate normal-theory inference, LDA (which uses $\hat\Sigma_W$), and QDA (which uses per-class $W_g/(n_g-1)$ instead of pooling). The **two-group special case** ($K=2$) collapses Roy's root to **Hotelling's $T^2$ statistic**,
$$T^2 \;=\; \tfrac{n_1 n_2}{n_1 + n_2}\,(\bar y_1 - \bar y_2)^\top \hat\Sigma_W^{-1} (\bar y_1 - \bar y_2),$$
i.e., a squared **Mahalanobis distance** between group means, tying MANOVA, LDA, Hotelling's test, and Mahalanobis geometry into one family.

**Connection to LDA.** Fisher's linear discriminant analysis uses *the same* $B$ and $W$ matrices (terminology: within- and between-groups SSP / scatter matrices) and seeks a projection direction $w \in \mathbb{R}^q$ that maximizes the **Fisher criterion** — the ratio of between-class to within-class variance after projection:
$$w^* \;=\; \arg\max_{w} \frac{w^\top B w}{w^\top W w}.$$
The first-order conditions give the generalized eigenvalue problem $B w = \lambda W w$, equivalently $W^{-1}B\, w = \lambda w$ when $W$ is invertible. The top $\min(q, K-1)$ eigenvectors span the **discriminant subspace** onto which LDA projects for classification or visualization. So MANOVA and LDA are two uses of the same decomposition $T = B + W$: MANOVA *tests* whether $B$ is large relative to $W$ (group means differ), while LDA *extracts* the directions in which it is largest (most discriminative features).

**Multivariate regression SSP.** For a matrix-valued linear model $Y = XB + E$ with $Y \in \mathbb{R}^{N \times q}$, $X \in \mathbb{R}^{N \times p}$, the OLS fit $\hat B = (X^\top X)^{-1} X^\top Y$ yields the **residual SSP** $E^\top E = (Y - X\hat B)^\top(Y - X\hat B)$ and the **regression SSP** $\hat Y^\top M_0 \hat Y$ (with $M_0$ the centering projector), so the scalar Pythagorean identity $\mathrm{TSS} = \mathrm{ESS} + \mathrm{RSS}$ lifts directly to matrices $T = \mathrm{ESS}_{\mathrm{mat}} + E^\top E$. This closes the loop with the scalar sum-of-squares cluster above (TSS / ESS / RSS): the MANOVA partition is just the group-means special case where $X$ encodes class indicators.

**Rank and singularity.** $B$ has rank at most $K - 1$ (built from $K$ group-mean deviations that sum to zero), and $W$ has rank at most $\min(q, N - K)$. The latter is the constraint that bites in the **high-dimensional regime** $q > N - K$: $W$ is singular, $W^{-1}$ does not exist, Wilks' $\Lambda$ and Hotelling's trace are undefined, and vanilla LDA collapses. Standard fixes — **regularized LDA (RDA)** using $W + \lambda I$, **shrinkage covariance estimators** (Ledoit–Wolf) interpolating between $W$ and a diagonal target, and **subspace / nullspace LDA** that projects into $\mathrm{range}(W)$ first — restore invertibility and recover the same generalized eigenstructure in the reduced space. The Loewner-order interlacing of $W$ and $W + \lambda I$ (Cauchy interlacing applied to $B v = \lambda W v$) tells you exactly how $\lambda$ biases the discriminant directions.

**Video:** [Sum of squares, variance, and standard deviation — visual explainer](https://youtu.be/R-8B2S4KxjI) (scalar precursor; SSP is the matrix lift).

## Moment Matrix vs. Covariance Rank

The (uncentered) second-moment matrix of a random vector has rank at most one more than its covariance matrix. With $\mu = \mathbb{E}[x]$, $M = \mathbb{E}[xx^\top]$, and $\Sigma = \mathbb{E}[(x-\mu)(x-\mu)^\top]$,
$$M = \Sigma + \mu\mu^\top \qquad\Longrightarrow\qquad \operatorname{rank}\Sigma \;\le\; \operatorname{rank}M \;\le\; \operatorname{rank}\Sigma + 1.$$

**Proof.** For any $v$, $v^\top M v = v^\top \Sigma v + (\mu^\top v)^2$, a sum of two non-negative terms. For a PSD matrix, $v^\top A v = 0 \iff Av = 0$, so $\ker M = \ker\Sigma \cap \mu^\perp$. Intersecting with the hyperplane $\mu^\perp$ removes at most one dimension, so $\dim\ker\Sigma - 1 \le \dim\ker M \le \dim\ker\Sigma$. $\blacksquare$

The rank goes up by one exactly when $\mu \notin \operatorname{range}\Sigma$. Example: an intercept column $x = (1, z)$ gives a singular $\Sigma$ but a full-rank $M$. The sample version is $\tfrac1n X^\top X = S + \bar x\bar x^\top$, with $S$ the biased sample covariance.

**Inverse via Sherman–Morrison.** When $\Sigma$ is invertible, $M$ is a rank-one update of it, so the **Sherman–Morrison Formula** gives its inverse directly:
$$M^{-1} = \Sigma^{-1} - \frac{\Sigma^{-1}\mu\mu^\top\Sigma^{-1}}{1 + \mu^\top\Sigma^{-1}\mu}.$$
The denominator is $1 + \delta^2 \ge 1$, where $\delta^2 = \mu^\top\Sigma^{-1}\mu$ is the squared Mahalanobis norm of the mean. So the formula never breaks down, which matches the rank bound: an invertible $\Sigma$ always gives an invertible $M$. The companion matrix determinant lemma gives $\det M = (1 + \delta^2)\det\Sigma$, and multiplying out gives $\mu^\top M^{-1}\mu = \delta^2/(1+\delta^2) < 1$.

## Explained Sum of Squares (ESS)

The portion of total response variability accounted for by a fitted model, $\mathrm{ESS} = \sum_{i=1}^n (\hat y_i - \bar y)^2$ — the spread of the *fitted* values around the mean of the *observed* values. In OLS with intercept and design $X = [\mathbf{1} \; \tilde X]$, let $H = X(X^\top X)^{-1}X^\top$ be the hat matrix and $M_0 = I - \tfrac{1}{n}\mathbf{1}\mathbf{1}^\top$ the centering projector. Then $\hat y = Hy$, $\bar y \mathbf{1} = \tfrac{1}{n}\mathbf{1}\mathbf{1}^\top y$, and the identity
$$y^\top M_0 y \;=\; y^\top (H - \tfrac{1}{n}\mathbf{1}\mathbf{1}^\top) y \;+\; y^\top (I - H) y$$
(i.e. $\mathrm{TSS} = \mathrm{ESS} + \mathrm{RSS}$) follows because $H$ and $I - H$ are orthogonal projectors *and* $H\mathbf{1} = \mathbf{1}$ when an intercept is present, so $\tfrac{1}{n}\mathbf{1}\mathbf{1}^\top$ lies entirely inside $H$. The **intercept requirement is essential**: without it, $H\mathbf{1} \neq \mathbf{1}$ in general, residuals need not average to zero, $X^\top e = 0$ does not force $\mathbf{1}^\top e = 0$, and the neat orthogonal split breaks — one can even have $\mathrm{ESS} > \mathrm{TSS}$, making $R^2 = \mathrm{ESS}/\mathrm{TSS}$ exceed $1$ or turn negative when defined as $1 - \mathrm{RSS}/\mathrm{TSS}$. In matrix form $\mathrm{ESS} = \hat\beta^\top X^\top M_0 X \hat\beta$, and in the simple bivariate case it reduces to $\hat\beta_1^2 \sum_i (x_i - \bar x)^2$.

**Video:** [Sum of squares, variance, and standard deviation — visual explainer](https://youtu.be/R-8B2S4KxjI).

## Residual Sum of Squares (RSS / SSR / SSE)

The sum of squared errors of a fit, $\mathrm{RSS} = \sum_{i=1}^n (y_i - \hat y_i)^2$ — the quantity OLS minimizes by definition: $\hat\beta = \arg\min_\beta \|y - X\beta\|_2^2$. In matrix form $\mathrm{RSS} = y^\top (I - H) y$ where $H = X(X^\top X)^{-1} X^\top$ is the orthogonal projection onto $\mathrm{col}(X)$, so $I - H$ is the residual projector and $\mathrm{RSS} = \|M_X y\|^2$ is the squared norm of the residual vector $e = (I - H)y$. **Geometry:** $e$ is the part of $y$ orthogonal to the column space of $X$, and $(X^\top e = 0)$ are the **normal equations** that characterize the OLS solution. **Degrees of freedom and $\sigma^2$ estimation:** $(I - H)$ has rank $n - p$ (with $p$ the number of fitted parameters, including the intercept), so under the Gauss–Markov assumptions $\mathbb{E}[\mathrm{RSS}] = \sigma^2 (n - p)$, giving the unbiased noise-variance estimator $\hat\sigma^2 = \mathrm{RSS}/(n-p)$. Under Gaussian errors, $\mathrm{RSS}/\sigma^2 \sim \chi^2_{n-p}$ and is independent of $\hat\beta$. **Role across statistics:** it is the objective in $F$-tests for nested models (ratio of $\Delta \mathrm{RSS}$ to unrestricted MSE), the numerator of $R^2 = 1 - \mathrm{RSS}/\mathrm{TSS}$, the basis of AIC / BIC / $C_p$ (which penalize $\log \mathrm{RSS}$ by a complexity term), and equal (up to a constant) to the negative log-likelihood in the Gaussian case — so maximum likelihood and least squares coincide. In the bivariate case $\mathrm{RSS} = \mathrm{TSS}\,(1 - r^2)$, linking residual variance directly to the Pearson correlation.

**Video:** [Sum of squares, variance, and standard deviation — visual explainer](https://youtu.be/R-8B2S4KxjI).

## Pure-Error Sum of Squares

The within-group scatter in a regression design that contains *replicates* (multiple observations at the same predictor configuration). If the $N$ observations fall into $n$ distinct $x$-groups with within-group means $\bar y_g$, then
$$\mathrm{SS}_{\mathrm{PE}} \;=\; \sum_{g=1}^{n}\sum_{i \in g} (y_{gi} - \bar y_g)^2, \qquad \mathrm{df} = N - n.$$
It is *model-free*: the fitted values $\hat y_g$ do not appear, and $\mathrm{SS}_{\mathrm{PE}}$ depends only on how dispersed the responses are *within* each replicated predictor configuration. Under i.i.d. errors with variance $\sigma^2$, $\mathbb{E}[\mathrm{SS}_{\mathrm{PE}}] = (N - n)\sigma^2$, giving a **model-free unbiased estimator of the irreducible noise variance** $\hat\sigma^2_{\mathrm{PE}} = \mathrm{SS}_{\mathrm{PE}}/(N - n)$. Contrast with the usual OLS estimator $\hat\sigma^2 = \mathrm{RSS}/(N - p)$, which is only unbiased when the model is correctly specified — if the model is misspecified, $\hat\sigma^2$ absorbs approximation error, whereas $\hat\sigma^2_{\mathrm{PE}}$ does not. The decomposition $\mathrm{RSS} = \mathrm{SS}_{\mathrm{LOF}} + \mathrm{SS}_{\mathrm{PE}}$ isolates this: the pure-error piece is what would remain even if the true conditional mean $\mathbb{E}[y \mid x]$ were used in place of the fit. **In learning-theory terms,** $\mathrm{SS}_{\mathrm{PE}}/N$ is a plug-in estimate of the **Bayes risk** at the sampled $x$-values — a lower bound on any hypothesis class's achievable mean-squared error. Without replicates $\mathrm{SS}_{\mathrm{PE}} = 0$ by construction ($n = N$, $\bar y_g = y_{gi}$), and noise cannot be separated from misspecification using the data alone.

**Video:** [Sum of squares, variance, and standard deviation — visual explainer](https://youtu.be/R-8B2S4KxjI).

## Lack-of-Fit Sum of Squares

A further decomposition of the residual sum of squares that separates two qualitatively different sources of error whenever the design contains *replicates* — multiple observations at the same predictor configuration. Let the $N$ observations fall into $n$ distinct $x$-groups, with $\bar y_{g}$ the within-group mean and $\hat y_g$ the fitted value at the group's predictor. Then
$$\underbrace{\sum_{g}\sum_{i \in g}(y_{gi} - \hat y_g)^2}_{\mathrm{RSS}} \;=\; \underbrace{\sum_{g} n_g (\bar y_g - \hat y_g)^2}_{\mathrm{SS}_{\mathrm{LOF}}} \;+\; \underbrace{\sum_{g}\sum_{i \in g}(y_{gi} - \bar y_g)^2}_{\mathrm{SS}_{\mathrm{PE}}}.$$
The **pure-error** term $\mathrm{SS}_{\mathrm{PE}}$ captures only the irreducible within-group scatter — it depends on the noise, not on the model. The **lack-of-fit** term $\mathrm{SS}_{\mathrm{LOF}}$ captures how far the model's fitted values miss the group means. The **F-test for lack of fit** compares their mean squares:
$$F = \frac{\mathrm{SS}_{\mathrm{LOF}}/(n-p)}{\mathrm{SS}_{\mathrm{PE}}/(N-n)} \;\sim\; F_{n-p,\; N-n} \quad \text{under the null that the model form is correct},$$
with large $F$ indicating systematic misspecification beyond noise.

**Connection to realizability in statistical learning.** For a fixed hypothesis class $\mathcal{H}$ (e.g., linear functions $h_\beta(x) = x^\top \beta$) and a data distribution, the target is *realizable* iff there exists $h^* \in \mathcal{H}$ with zero population risk — i.e., $\mathbb{E}[y \mid x] \in \mathcal{H}$ with all residual variance coming from label noise. The lack-of-fit test is precisely the empirical diagnostic of this condition at observed $x$-values: $\mathrm{SS}_{\mathrm{PE}}$ estimates irreducible Bayes noise, and $\mathrm{SS}_{\mathrm{LOF}}$ estimates the *approximation error* — the gap between the conditional mean $\mathbb{E}[y \mid x]$ and the best element of $\mathcal{H}$. Rejecting $H_0$ (significant $\mathrm{LOF}$) is statistical evidence that the learning problem is *non-realizable* under $\mathcal{H}$: no linear hypothesis can attain the Bayes risk, and the approximation error (bias of the class) is nonzero. Failing to reject is consistent with (but does not prove) realizability. This is why replicates are so valuable: without them, irreducible noise and model misspecification cannot be disentangled from $\mathrm{RSS}$ alone.

**Video:** [Sum of squares, variance, and standard deviation — visual explainer](https://youtu.be/R-8B2S4KxjI).

## Path Analysis

An early and comparatively simple causal-inference method for *observed* variables, introduced by Sewall Wright (c. 1918, in genetics) as a way to trace how correlations arise from an assumed directed causal structure. A path model is a directed graph — usually a DAG — whose nodes are standardized observed variables and whose edges carry *path coefficients* (partial regression coefficients in standardized units). Each endogenous variable is written as a linear combination of its parents plus a disturbance, $y_i = \sum_{j \in \mathrm{pa}(i)} p_{ij} y_j + \varepsilon_i$, with the $\varepsilon_i$ uncorrelated across nodes. **Wright's tracing rules** decompose the correlation between any two variables into a sum of products of path coefficients along all admissible paths (forward-forward, backward-forward through a common cause, etc., subject to rules that rule out colliders and double-traversal). This cleanly separates a correlation into **direct effect** (the single arrow), **indirect effects** (chains through mediators), and **spurious components** (shared causes). Estimation: with all variables observed and the graph acyclic, each structural equation reduces to a multiple regression of a node on its parents, so path coefficients are just standardized OLS coefficients. **Relation to SEM:** path analysis is exactly the special case of SEM in which every construct is measured by a single observed indicator with no measurement error — SEM extends it by adding a confirmatory-factor measurement model for latent constructs. It also generalizes multiple regression (single outcome, one equation) to a *system* of regressions tied together by shared variables. **Assumptions and caveats:** linearity, additivity, no omitted common causes (no unmeasured confounders), correct arrow directions, and typically acyclicity. None of these are testable from data alone without auxiliary assumptions — path analysis gives the *consequences* of a causal hypothesis for the covariance structure, not a proof of causality. Modern graphical causal inference (Pearl's do-calculus, structural causal models) subsumes and formalizes path analysis, making the identifiability conditions explicit.

## Structural Equation Modeling (SEM)

A family of multivariate statistical techniques for testing hypothesized causal structures among *latent* (unobserved) variables, each of which is measured through multiple *observed* indicators. An SEM specifies two linked sub-models. The **measurement model** is a confirmatory factor analysis: observed indicators $x$ load on latent factors $\xi$ via $x = \Lambda \xi + \delta$, where $\Lambda$ holds the factor loadings and $\delta$ captures measurement error (with specified covariance structure $\Theta_\delta$). The **structural model** specifies directed relationships among the latents: $\eta = B\eta + \Gamma \xi + \zeta$, where $\eta$ are endogenous latents, $\xi$ exogenous, and $\zeta$ structural disturbances. Together these imply a model-implied covariance matrix $\Sigma(\theta)$ as a function of the parameters $\theta = (\Lambda, B, \Gamma, \Theta_\delta, \Phi, \Psi)$, and estimation fits $\Sigma(\theta)$ to the sample covariance $S$. **Relation to older methods:** SEM subsumes *path analysis* (which has structural equations but no latent variables / measurement error) and *confirmatory factor analysis* (which has the measurement model but no structural regression among factors) — SEM = CFA + path analysis with measurement-error correction. **Estimation:** *covariance-based* (CB-SEM) uses maximum likelihood by minimizing $\log|\Sigma(\theta)| + \mathrm{tr}(S \Sigma(\theta)^{-1}) - \log|S| - p$, or GLS / WLS variants for non-normal data; *variance-based* PLS-SEM iteratively estimates latent scores via weighted composites and is preferred for predictive modeling, small samples, and non-normal / formative indicators, at the cost of inconsistency under the strict common-factor model. **Identification:** parameters must be identifiable from the covariance structure — typically requiring $\geq 3$ indicators per factor, fixed scale for each latent (e.g., one loading set to 1), and acyclic or otherwise non-degenerate structural paths. **Fit assessment:** the $\chi^2$ test (exact fit), plus approximate-fit indices: RMSEA (root mean square error of approximation), CFI (comparative fit index), TLI, SRMR (standardized root mean square residual) — each with conventional cutoffs (e.g., RMSEA $< 0.06$, CFI $> 0.95$) that are heuristics rather than proofs of validity. **Uses:** psychology (measuring constructs like anxiety or cognitive ability), sociology (testing theories of social mobility), marketing (customer satisfaction / brand equity models), epidemiology, and econometrics — anywhere the substantive theory posits latent constructs related causally through an observable indicator system.

## Matrix / Tensor Deflation

An iterative technique for extracting structure (eigenpairs, singular triplets, low-rank components) one factor at a time by subtracting off the contribution just found and recursing on the residual. **Matrix case:** after computing a dominant eigenpair $(\lambda_1, v_1)$ of a symmetric matrix $A$, form the deflated matrix $A^{(1)} = A - \lambda_1 v_1 v_1^\top$, which has the same remaining spectrum as $A$ but with $\lambda_1$ replaced by $0$ — so running power iteration on $A^{(1)}$ recovers $\lambda_2$. The SVD analogue deflates by $A^{(1)} = A - \sigma_1 u_1 v_1^\top$. More generally, *Hotelling deflation* uses $A - \lambda_1 v_1 v_1^\top$, *Wielandt deflation* uses $A - v_1 w_1^\top$ for some $w_1$ chosen so the new matrix has the desired eigenvalue at zero, and *orthogonal (projection) deflation* uses $(I - v_1 v_1^\top) A (I - v_1 v_1^\top)$. In **NIPALS / PLS**, each iteration deflates both $X$ and $y$ by the rank-1 contribution of the extracted score/loading pair — this is what makes successive components orthogonal. In sparse dictionary learning and matching pursuit, deflation of the residual signal after selecting each atom plays the same role. **Tensor case:** for a higher-order tensor $\mathcal{T} \in \mathbb{R}^{n_1 \times \dots \times n_d}$, deflation subtracts a rank-1 term $\sigma\, u^{(1)} \circ u^{(2)} \circ \dots \circ u^{(d)}$ (outer product of vectors, one per mode) to approximate the CP / canonical polyadic decomposition greedily. Unlike the matrix case, **tensor deflation is not in general optimal**: the best rank-$r$ CP approximation is *not* obtained by successively peeling off best rank-1 approximations (this is Kolda's observation; the set of low-rank tensors is not closed, and greedy rank-1 extraction can even diverge in cost). Remedies include simultaneous block updates (ALS on all components jointly), orthogonal constraints (higher-order SVD / Tucker deflation), and deflation-with-correction schemes. **Numerical caveats:** deflation accumulates roundoff — after several steps the residual may be polluted by lost orthogonality, so practical eigensolvers (Lanczos, ARPACK) prefer explicit re-orthogonalization or restart strategies over naive Hotelling deflation.

## Cauchy Interlacing Theorem (Poincaré Separation Theorem)

An eigenvalue interlacing result for compressions of a Hermitian matrix. Let $A \in \mathbb{R}^{n \times n}$ (or $\mathbb{C}^{n \times n}$) be Hermitian with eigenvalues $\lambda_1 \geq \lambda_2 \geq \dots \geq \lambda_n$, and let $B \in \mathbb{R}^{n \times r}$ be semi-orthogonal ($B^\top B = I_r$, so $r \leq n$). Then the $r$ eigenvalues $\mu_1 \geq \dots \geq \mu_r$ of the compressed matrix $B^\top A B$ satisfy
$$\lambda_i \;\geq\; \mu_i \;\geq\; \lambda_{n-r+i}, \qquad i = 1, \dots, r.$$
Each $\mu_i$ is squeezed between the $i$-th eigenvalue of $A$ from above and the $(n-r+i)$-th from below — the compressed spectrum sits inside the original one, "interlaced" at both ends. **Geometric picture:** $B^\top A B$ is the matrix of the quadratic form $x \mapsto x^\top A x$ restricted to the $r$-dimensional subspace $\mathrm{range}(B)$, so the theorem bounds the extremal values of the Rayleigh quotient of $A$ on that subspace. **Principal-submatrix case ($r = n-1$):** when $B$ selects a coordinate subspace (drops one row and the matching column of $A$), one gets the classical Cauchy interlacing $\lambda_i \geq \mu_i \geq \lambda_{i+1}$ — the spectra of $A$ and any principal $(n-1)\times(n-1)$ submatrix strictly alternate. Iterating gives interlacing for any principal submatrix. **Proof sketch:** a direct consequence of the min–max theorem: $\mu_i = \max_{\dim M = i, M \subseteq \mathrm{range}(B)} \min_{x \in M, \|x\|=1} x^\top A x$, and restricting the subspace $M$ to lie in $\mathrm{range}(B)$ can only lower the max-min (giving $\mu_i \leq \lambda_i$); the other bound comes from the dual max-min characterization. **Applications:** predicting how mechanical mode frequencies shift when a constraint is added (the constrained system's frequencies interlace the unconstrained ones), bounding singular values of submatrices, and spectral perturbation analysis in numerical linear algebra (e.g., convergence of Lanczos and Ritz values, which are exactly the eigenvalues of $B^\top A B$ for an orthonormal Krylov basis $B$).

## Semi-orthogonal Matrix

A real rectangular matrix $Q \in \mathbb{R}^{m \times n}$ (with $m \neq n$) whose columns *or* rows are orthonormal — equivalently, $Q^\top Q = I_n$ when $m \geq n$ (orthonormal columns, the "tall" case) or $Q Q^\top = I_m$ when $m \leq n$ (orthonormal rows, the "wide" case). Only one of $Q^\top Q$ and $Q Q^\top$ can equal the identity in the non-square case; the other is a projection onto the column or row space. Equivalently, $Q$ is semi-orthogonal iff it has full rank and all its non-zero singular values equal $1$. **As an isometry:** a tall $Q$ with $Q^\top Q = I_n$ gives $\|Qx\|_2 = \|x\|_2$ for all $x \in \mathbb{R}^n$, so it embeds $\mathbb{R}^n$ isometrically into $\mathbb{R}^m$ — this is the property used in the orthonormal-transform step of the MNLS proof via SVD. **Relation to orthogonal / unitary:** a square semi-orthogonal matrix is exactly an orthogonal matrix ($Q^\top Q = QQ^\top = I$); the complex analogue (with $Q^* Q = I$ or $QQ^* = I$) is a *semi-unitary* matrix, sometimes called an isometry or co-isometry. **Appearance in SVD:** in the thin SVD $A = U\Sigma V^\top$ with $A \in \mathbb{R}^{m \times n}$ of rank $k$, $U \in \mathbb{R}^{m \times k}$ and $V \in \mathbb{R}^{n \times k}$ are both semi-orthogonal (tall, with orthonormal columns). The full SVD instead uses square orthogonal $U$ and $V$ padded with a null-space basis.

## Min-Max Theorem (Courant–Fischer–Weyl)

A variational characterization of the eigenvalues of a Hermitian (or self-adjoint) operator as extrema of the Rayleigh quotient $R_A(x) = \langle x, Ax \rangle / \langle x, x \rangle$. For a Hermitian matrix $A$ with eigenvalues ordered $\lambda_1 \geq \lambda_2 \geq \dots \geq \lambda_n$,
$$\lambda_k = \max_{\dim M = k} \; \min_{\substack{x \in M \\ \|x\|=1}} \langle x, Ax\rangle = \min_{\dim M = n-k+1} \; \max_{\substack{x \in M \\ \|x\|=1}} \langle x, Ax\rangle,$$
with the maxima (resp. minima) taken over subspaces $M \subseteq \mathbb{C}^n$ of the stated dimension. The extremizers are spanned by the top-$k$ (resp. bottom-$(n-k+1)$) eigenvectors. Setting $k=1$ recovers the familiar $\lambda_1 = \max_{\|x\|=1}\langle x, Ax\rangle$; $k=n$ gives $\lambda_n = \min_{\|x\|=1} \langle x, Ax\rangle$. **Extensions:** the statement extends verbatim to compact self-adjoint operators on a Hilbert space (applied to the discrete spectrum above the essential spectrum), and to singular values via $\sigma_k(A) = \lambda_k(\sqrt{A^*A})$ — giving $\sigma_k = \max_{\dim M = k} \min_{x \in M, \|x\|=1} \|Ax\|$. **Consequences:** (i) **Cauchy interlacing** — eigenvalues of a principal submatrix interlace those of the full matrix; (ii) **Weyl's inequalities** — for Hermitian $A, B$, $\lambda_{i+j-1}(A+B) \leq \lambda_i(A) + \lambda_j(B)$, in particular $|\lambda_k(A+E) - \lambda_k(A)| \leq \|E\|_{\mathrm{op}}$, so Hermitian spectra are stable under perturbation; (iii) **monotonicity in the Loewner order** — $A \succeq B \implies \lambda_k(A) \geq \lambda_k(B)$ for all $k$. The theorem fails without self-adjointness: for a non-normal $A$ the Rayleigh quotient's range (the numerical range) generally strictly contains the spectrum — a nilpotent $\begin{pmatrix}0 & 1 \\ 0 & 0\end{pmatrix}$ has only $0$ as an eigenvalue but numerical range a disk of radius $1/2$.

## Ky Fan Dominance Theorem

A one-line test for comparing two matrices under *every* unitarily invariant norm at once. Write $\sigma_1(A) \geq \sigma_2(A) \geq \dots$ for the singular values and define the **Ky Fan $k$-norm** $\|A\|_{(k)} = \sum_{i=1}^{k} \sigma_i(A)$, which interpolates between the operator norm ($k=1$) and the nuclear norm ($k = n$). **Theorem (Fan, 1951):** for $A, B \in \mathbb{C}^{m \times n}$,
$$\|A\|_{(k)} \leq \|B\|_{(k)} \;\; \text{for } k = 1, \dots, n \quad\Longleftrightarrow\quad |||A||| \leq |||B||| \;\; \text{for every unitarily invariant norm } |||\cdot|||.$$
So the Ky Fan norms are a finite family of "test norms": winning against $B$ in all $n$ of them means winning in Schatten-$p$, Frobenius, operator, nuclear, and every other unitarily invariant norm. **Why it holds — matrix majorization.** By von Neumann's theorem, every unitarily invariant norm is $|||A||| = \Phi(\sigma(A))$ for some symmetric gauge function $\Phi$ on the singular-value vector. The left-hand side says $\sigma(A)$ is *weakly submajorized* by $\sigma(B)$ ($\sigma(A) \prec_w \sigma(B)$: every top-$k$ partial sum is smaller), and symmetric gauge functions are monotone under $\prec_w$ — the matrix theorem is the vector majorization inequality (Hardy–Littlewood–Pólya / Tomić–Weyl: $x \prec_w y \Rightarrow \sum f(x_i) \leq \sum f(y_i)$ for increasing convex $f$) read through the singular values. **Eckart–Young–Mirsky as a corollary.** Let $A_r$ be the truncated SVD of $A$ and let $X$ have rank at most $r$. The singular-value form of the **Min-Max Theorem** gives the Weyl-type bound $\sigma_i(A - X) \geq \sigma_{i+r}(A)$, so for every $k$
$$\|A - X\|_{(k)} \;\geq\; \sum_{i=1}^{k} \sigma_{i+r}(A) \;=\; \|A - A_r\|_{(k)}.$$
Truncated SVD therefore beats every rank-$r$ competitor in all Ky Fan norms simultaneously, and dominance upgrades this to optimality in *every* unitarily invariant norm (Mirsky, 1960) — Eckart–Young's Frobenius statement and the spectral-norm statement become two instances of one fact. **Subspace perturbation.** The same lifting is why Davis–Kahan-type $\sin\Theta$ bounds can be stated in any unitarily invariant norm: it suffices to control the partial sums of the sines of the principal angles between the perturbed and unperturbed invariant subspaces, i.e. the Ky Fan norms of $\sin\Theta$, and dominance carries the bound to every other norm. **Further reading:** C.-K. Li and R. Mathias, "[Generalizations of Ky Fan's Dominance Theorem](https://epubs.siam.org/doi/10.1137/S0895479896311232)," *SIAM J. Matrix Anal. Appl.* 19(1):99–106, 1998.

## Schur-Convex Function

A function $f : \mathbb{R}^n \to \mathbb{R}$ that respects the **majorization** order ([Wikipedia](https://en.wikipedia.org/wiki/Schur-convex_function)). Writing $x^\downarrow$ for $x$ sorted in decreasing order, $x$ is *majorized* by $y$, $x \prec y$, when $\sum_{i=1}^k x_i^\downarrow \leq \sum_{i=1}^k y_i^\downarrow$ for $k = 1, \dots, n-1$ with equality at $k = n$. Informally, $x$ is "more spread out evenly" than $y$. For example, on the probability simplex $(\tfrac1n, \dots, \tfrac1n) \prec p \prec (1, 0, \dots, 0)$ for every $p$. $f$ is **Schur-convex** if $x \prec y \Rightarrow f(x) \leq f(y)$, and **Schur-concave** if $x \prec y \Rightarrow f(x) \geq f(y)$. Schur-concave functions reward evenness, so every Schur-concave $f$ on the simplex is maximized at the uniform distribution and minimized at a point mass. **Schur–Ostrowski criterion.** A differentiable $f$ is Schur-convex iff it is symmetric (invariant under permuting coordinates) and $(x_i - x_j)\bigl(\partial_i f - \partial_j f\bigr) \geq 0$ for all $i, j$: moving mass from a larger coordinate to a smaller one never increases $f$. **Convex ⇒ Schur-convex (if symmetric).** By Hardy–Littlewood–Pólya, $x \prec y$ iff $x = Dy$ for a doubly stochastic $D$, and by Birkhoff $D$ is a convex combination of permutation matrices. So $f(x) \leq \sum_\pi \theta_\pi f(P_\pi y) = f(y)$ for any symmetric convex $f$. The converse fails: Schur-convexity is much weaker than convexity. **Examples.** (i) $\sum_i \varphi(x_i)$ for convex $\varphi$ (Karamata's inequality), e.g. $\sum x_i^2$ and $\sum x_i \log x_i$. (ii) $\max_i x_i$, and more generally each top-$k$ sum $\sum_{i \leq k} x_i^\downarrow$. (iii) Shannon entropy $-\sum p_i \log p_i$ and every **Rényi Entropy** are Schur-concave, which is the precise sense in which "more mixed means more uncertain". (iv) The elementary symmetric polynomials $e_k(x)$ are Schur-concave on $\mathbb{R}_{\geq 0}^n$, which gives AM-GM since $e_n = \prod x_i$ is maximized at constant $x$ for fixed sum. **Weak majorization.** If $f$ is Schur-convex *and* coordinatewise increasing, it is monotone under the weaker order $\prec_w$ (top-$k$ partial sums dominated, no equality constraint at $k = n$). Symmetric gauge functions are of this kind, which is exactly the step used in the **Ky Fan Dominance Theorem**. The matrix version is the same story through eigenvalues or singular values. Schur's original theorem is that the diagonal of a Hermitian matrix is majorized by its eigenvalues, $\operatorname{diag}(A) \prec \lambda(A)$, so $\sum_i \varphi(a_{ii}) \leq \operatorname{tr}\varphi(A)$ for convex $\varphi$. **Reference:** Marshall, Olkin & Arnold, *Inequalities: Theory of Majorization and Its Applications* (2nd ed., Springer, 2011).

## Rényi Entropy

A one-parameter family of entropies of a distribution $p = (p_1, \dots, p_n)$ that interpolates between counting the support and measuring the largest probability ([Wikipedia](https://en.wikipedia.org/wiki/R%C3%A9nyi_entropy)). For order $\alpha \geq 0$, $\alpha \neq 1$,
$$H_\alpha(p) \;=\; \frac{1}{1-\alpha}\,\log \sum_{i=1}^n p_i^\alpha,$$
introduced by Alfréd Rényi (1961) as the most general entropy satisfying additivity for independent variables, $H_\alpha(X, Y) = H_\alpha(X) + H_\alpha(Y)$. **Special cases.** $\alpha = 0$: **Hartley entropy** $\log |\operatorname{supp} p|$. $\alpha \to 1$: **Shannon entropy** $-\sum p_i \log p_i$ (by L'Hôpital). $\alpha = 2$: **collision entropy** $-\log \sum p_i^2 = -\log \Pr[X = X']$ for i.i.d. $X, X'$. $\alpha \to \infty$: **min-entropy** $-\log \max_i p_i$. **Properties.** (i) $H_\alpha$ is non-increasing in $\alpha$, so $\log n \geq H_0 \geq H_1 \geq H_2 \geq H_\infty$. There is also a reverse bound $H_2 \leq 2H_\infty$, so collision entropy and min-entropy agree up to a factor of $2$. (ii) Every $H_\alpha$ is **Schur-concave** (see **Schur-Convex Function**). For $\alpha > 1$, $\sum p_i^\alpha$ is Schur-convex and $\tfrac{1}{1-\alpha}\log(\cdot)$ is decreasing. For $\alpha < 1$, $\sum p_i^\alpha$ is Schur-concave and the prefactor is positive. Hence $0 \leq H_\alpha(p) \leq \log n$, with the maximum exactly at the uniform distribution and zero exactly at point masses. (iii) $H_\alpha$ is concave in $p$ for $\alpha \in [0, 1]$ but not in general for $\alpha > 1$. Schur-concavity survives where concavity is lost. (iv) $H_\alpha$ lacks a well-behaved chain rule or conditional form for $\alpha \neq 1$. This is why Shannon entropy remains the default in coding theorems. **Rényi divergence.** The relative version is $D_\alpha(P \,\|\, Q) = \tfrac{1}{\alpha - 1} \log \sum_i p_i^\alpha q_i^{1-\alpha}$. It recovers KL divergence as $\alpha \to 1$ and $-\log$ of the squared Bhattacharyya coefficient at $\alpha = \tfrac12$ (up to a factor of $2$), and $H_\alpha(p) = \log n - D_\alpha(p \,\|\, \mathrm{uniform})$. **Uses.** (i) *Cryptography and randomness extraction:* min-entropy is the right measure of how much uniform randomness can be extracted (Leftover Hash Lemma), since an adversary's best single guess succeeds with probability $2^{-H_\infty}$. (ii) *Differential privacy:* Rényi DP (Mironov, 2017) bounds $D_\alpha$ between neighbouring output distributions and composes additively. (iii) *Quantum information:* Rényi entanglement entropies $\tfrac{1}{1-\alpha}\log \operatorname{tr}\rho_A^\alpha$ of the reduced density matrix (see **Partial Trace**), with $\alpha = 2$ measurable experimentally. (iv) *Ecology:* $\exp H_\alpha$ are the Hill numbers, the "effective number of species" at different sensitivities to rare species.

## Von Neumann Entropy

The quantum generalization of Shannon entropy, defined for a density matrix $\rho$ (positive semi-definite, $\operatorname{tr}\rho = 1$) on a $d$-dimensional Hilbert space ([Wikipedia](https://en.wikipedia.org/wiki/Von_Neumann_entropy)):
$$S(\rho) \;=\; -\operatorname{tr}(\rho \log \rho) \;=\; -\sum_{i=1}^d \lambda_i \log \lambda_i,$$
where $\lambda_i$ are the eigenvalues of $\rho$ and $\rho \log \rho$ is defined through the spectral calculus (see **Spectral Mapping Theorem**). So $S(\rho)$ is the Shannon entropy of the spectrum, and it reduces to Shannon entropy when $\rho$ is diagonal (a classical mixture). Von Neumann (1927, 1932) introduced it in quantum statistical mechanics, two decades before Shannon. **Basic properties.** (i) *Unitary invariance:* $S(U\rho U^*) = S(\rho)$. (ii) *Range:* $0 \leq S(\rho) \leq \log d$. It is zero exactly for pure states $\rho = |\psi\rangle\langle\psi|$ and equals $\log d$ exactly for the maximally mixed state $I/d$. (iii) *Concavity:* $S(\sum_j q_j \rho_j) \geq \sum_j q_j S(\rho_j)$, so mixing never decreases entropy. **Majorization view.** Since $S(\rho) = H(\lambda(\rho))$ and Shannon entropy is Schur-concave (see **Schur-Convex Function**), $S$ is monotone under spectral majorization: $\lambda(\rho) \prec \lambda(\sigma) \Rightarrow S(\rho) \geq S(\sigma)$. Schur's theorem $\operatorname{diag}(\rho) \prec \lambda(\rho)$ then gives $S(\rho) \leq H(\operatorname{diag}\rho)$ in every basis. Measuring in a basis and forgetting the outcome (dephasing) can only increase entropy, and the eigenbasis is the unique basis in which the measured distribution has minimal entropy. **Composite systems.** For $\rho_{AB}$ with marginals $\rho_A = \operatorname{tr}_B \rho_{AB}$ and $\rho_B$ (see **Partial Trace**): (i) *Subadditivity:* $S(AB) \leq S(A) + S(B)$. (ii) *Araki–Lieb triangle inequality:* $|S(A) - S(B)| \leq S(AB)$. (iii) *Strong subadditivity* (Lieb–Ruskai, 1973): $S(ABC) + S(B) \leq S(AB) + S(BC)$, the deep result underlying most quantum entropy inequalities. **Where it departs from classical.** The conditional entropy $S(A|B) = S(AB) - S(B)$ can be negative, which is impossible classically and a signature of entanglement. For a pure bipartite state $|\psi\rangle_{AB}$, $S(AB) = 0$ but the **Schmidt Decomposition** gives $\rho_A$ and $\rho_B$ the same nonzero spectrum. So $S(\rho_A) = S(\rho_B)$, the **entanglement entropy**, which is the canonical measure of pure-state entanglement. **Nielsen's theorem** (1999) makes the majorization link operational: $|\psi\rangle$ can be converted to $|\phi\rangle$ by local operations and classical communication iff $\lambda(\rho_A^\psi) \prec \lambda(\rho_A^\phi)$. **Related quantities.** Quantum relative entropy $S(\rho \,\|\, \sigma) = \operatorname{tr}\rho(\log\rho - \log\sigma) \geq 0$ (Klein's inequality) is the quantum KL divergence (see **Quantum Relative Entropy**), and $S(\rho) = \log d - S(\rho \,\|\, I/d)$. The quantum Rényi entropies $\tfrac{1}{1-\alpha}\log\operatorname{tr}\rho^\alpha$ (see **Rényi Entropy**) recover $S$ as $\alpha \to 1$. Schumacher compression (1995) gives $S(\rho)$ its operational meaning as the optimal qubit rate for compressing an i.i.d. quantum source.

## Quantum Relative Entropy

The quantum analogue of the KL divergence: it compares two quantum states (density matrices) instead of two probability distributions ([Wikipedia](https://en.wikipedia.org/wiki/Quantum_relative_entropy)). For density matrices $\rho, \sigma$,
$$S(\rho \,\|\, \sigma) \;=\; \operatorname{tr}\bigl[\rho\,(\log \rho - \log \sigma)\bigr],$$
taken to be $+\infty$ when the support of $\rho$ is not contained in the support of $\sigma$, just as $D_{\mathrm{KL}}(p \,\|\, q) = \infty$ when $p$ puts mass where $q$ has none. **Classical case.** If $\rho$ and $\sigma$ commute, they are diagonal in a common basis with eigenvalues $p_i$ and $q_i$. The formula then collapses to $\sum_i p_i \log(p_i / q_i) = D_{\mathrm{KL}}(p \,\|\, q)$. When they do not commute, $S(\rho\,\|\,\sigma)$ is *not* the KL divergence between the two spectra, because $\log\rho$ and $\log\sigma$ live in different eigenbases. The genuinely quantum part of the divergence comes from that basis mismatch. **Shared properties with KL.** (i) *Non-negativity* (Klein's inequality): $S(\rho\,\|\,\sigma) \geq 0$, with equality iff $\rho = \sigma$. (ii) *Not symmetric*, and it does not satisfy the triangle inequality, so it is not a metric. (iii) *Data processing* (Lindblad 1975, Uhlmann 1977): $S(\mathcal{E}(\rho)\,\|\,\mathcal{E}(\sigma)) \leq S(\rho\,\|\,\sigma)$ for every quantum channel (CPTP map) $\mathcal{E}$, so no physical processing makes two states easier to tell apart. This monotonicity is equivalent to strong subadditivity of **Von Neumann Entropy**. (iv) *Joint convexity* in $(\rho, \sigma)$ (Lieb's concavity theorem). **Operational meaning: distinguishability.** Quantum Stein's lemma (Hiai–Petz 1991, Ogawa–Nagaoka 2000) says that when testing $\rho^{\otimes n}$ against $\sigma^{\otimes n}$ with the type-I error kept bounded, the best type-II error decays like $e^{-n S(\rho\|\sigma)}$. This mirrors the classical Stein's lemma for KL. Applying a measurement is a channel, so data processing gives that the KL divergence between the measured outcome distributions is $\leq S(\rho\,\|\,\sigma)$ for any measurement. For a single copy the gap can be strict. **Entropies as special cases.** $S(\rho) = \log d - S(\rho \,\|\, I/d)$, and the quantum mutual information is $I(A{:}B) = S(\rho_{AB} \,\|\, \rho_A \otimes \rho_B)$, exactly as classical mutual information is the KL divergence from the product of marginals.

## SVD Entropy

A scalar measure of how evenly a matrix's "energy" is spread across its principal directions: the Shannon entropy of its normalized singular values. Take the SVD $A = U \Sigma V^\top$ of $A \in \mathbb{R}^{m \times n}$ with singular values $\sigma_1 \geq \dots \geq \sigma_k \geq 0$, $k = \min(m, n)$. Turn the singular values into a probability vector $p$ and compute
$$H_{\mathrm{SVD}}(A) \;=\; -\sum_{j=1}^k p_j \log p_j, \qquad J_{\mathrm{SVD}}(A) \;=\; \frac{H_{\mathrm{SVD}}(A)}{\log k} \in [0, 1].$$
The normalized version $J$ (Pielou's evenness) makes matrices of different sizes comparable. Any log base works, since $J$ does not depend on it. **Two normalization conventions.** (A) *Squared, or energy, form* (Alter, Brown & Botstein, *PNAS* 2000): $p_j = \sigma_j^2 / \sum_i \sigma_i^2 = \sigma_j^2 / \|A\|_F^2$. The $\sigma_j^2$ are the eigenvalues of the Gram matrix $A^\top A$, which is the sample covariance up to a factor $1/(m-1)$ when the columns of $A$ are centered. So $p_j$ is the fraction of total variance captured by the $j$-th principal component, the same quantity as a PCA scree plot. (B) *Linear, or magnitude, form*: $p_j = \sigma_j / \sum_i \sigma_i = \sigma_j / \|A\|_*$. This is used in the effective-rank literature (Roy & Vetterli, 2007, define $\operatorname{erank}(A) = \exp H_{\mathrm{SVD}}$ this way) and in several software packages. The two conventions give different numbers for the same matrix. Squaring sharpens the distribution: since $p^{(A)}_j / p^{(B)}_j \propto \sigma_j$ is decreasing in $j$, $p^{(B)} \prec p^{(A)}$. Schur-concavity then gives $H^{(A)} \leq H^{(B)}$, so form (A) is never larger than form (B), and a reported value is meaningless without saying which was used. **Extremes.** $H = 0$ iff $A$ has rank $1$. $J = 1$ iff all $k$ singular values are equal, i.e. $A$ is a multiple of a matrix with orthonormal rows or columns. A random Gaussian matrix has $J$ close to but below $1$, since its singular values spread out according to the Marchenko–Pastur law. **Connections.** (i) In form (A), $\rho = AA^\top / \|A\|_F^2$ is a density matrix, and $H_{\mathrm{SVD}}(A)$ is exactly its **Von Neumann Entropy**. When $A$ is the coefficient matrix of a pure bipartite state $|\psi\rangle = \sum_{ij} A_{ij} |i\rangle|j\rangle$ with $\|A\|_F = 1$, the SVD is the **Schmidt Decomposition** and $H_{\mathrm{SVD}}$ is the entanglement entropy. (ii) $H_{\mathrm{SVD}}$ is a Schur-concave function of $p$ (see **Schur-Convex Function**). If one matrix's normalized singular values are majorized by another's (every top-$r$ fraction $\sum_{j \leq r} p_j$ is smaller; in form (B) these are normalized Ky Fan norms, see **Ky Fan Dominance Theorem**), it has higher SVD entropy. Low entropy means a good low-rank approximation exists. In form (A), $1 - \sum_{j \leq r} p_j = \|A - A_r\|_F^2 / \|A\|_F^2$ is exactly the relative Eckart–Young error. (iii) Replacing Shannon by **Rényi Entropy** in form (A) gives familiar "soft ranks": $\exp H_2 = \|A\|_F^4 / \sum_j \sigma_j^4$ is the participation ratio, and $\exp H_\infty = \|A\|_F^2 / \|A\|_{\mathrm{op}}^2$ is the stable rank. **Uses.** Complexity of time series (embed the signal into a trajectory/Hankel matrix and take its SVD entropy; common in EEG and fault diagnosis), the number of meaningful modes in gene-expression data (Alter et al.), and detecting dimensional collapse of learned representations in self-supervised learning (e.g. RankMe, Garrido et al., 2023, which uses $\exp H_{\mathrm{SVD}}$ in form (B)). **Not to be confused with SVD entanglement entropy.** In quantum physics the name refers to a two-state quantity. Given a pre-selected state $|\psi\rangle$ and a post-selected state $|\varphi\rangle$ on $\mathcal{H}_A \otimes \mathcal{H}_B$, form the transition matrix $\tau_A = \operatorname{tr}_B |\psi\rangle\langle\varphi| / \langle\varphi|\psi\rangle$. It is generally non-Hermitian, so its eigenvalues can be complex; their "entropy" is the complex-valued *pseudo-entropy*. Instead, apply form (B) to its singular values: $\rho_A = \sqrt{\tau_A^\dagger \tau_A} / \operatorname{tr}\sqrt{\tau_A^\dagger \tau_A}$, and take $S(\rho_A)$. The result lies in $[0, \log \dim \mathcal{H}_A]$, reduces to ordinary entanglement entropy when $|\varphi\rangle = |\psi\rangle$, and is interpreted as the average number of Bell pairs distillable from intermediate states. See Parzygnat, Takayanagi, Taki & Wei, "[SVD Entanglement Entropy](https://arxiv.org/abs/2307.06531)," *JHEP* 2023, and Caputa, Purkayastha, Saha & Sułkowski, "[Musings on SVD and Pseudo Entanglement Entropies](https://arxiv.org/abs/2408.06791)" (2024). The second paper compares the two quantities as measures of how far apart the pre- and post-selected states are, and finds that the imaginary part of pseudo-entropy detects the chirality of knots in Chern–Simons theory.

## Schmidt Decomposition

Also called the singular value expansion, or continuous SVD. A **separated representation** writes a bivariate function as a sum of products of univariate functions,
$$f(x,y) = \sum_k a_k(x)\, b_k(y).$$
For $f \in L^2(X \times Y)$, with measure spaces $(X, \mu)$ and $(Y, \nu)$, there is a canonical *orthogonal* such representation,
$$\boxed{f(x,y) = \sum_k \sigma_k\, u_k(x)\, v_k(y),}$$
where $\{u_k\} \subset L^2(X)$ and $\{v_k\} \subset L^2(Y)$ are orthonormal families and $\sigma_1 \geq \sigma_2 \geq \dots > 0$ are the singular values. The sum is finite or countable and converges in $L^2$.

**Terminology.**

- **Schmidt decomposition:** the tensor-product Hilbert space formulation, via $L^2(X \times Y) \cong L^2(X) \otimes L^2(Y)$. A unit vector $|\psi\rangle \in \mathcal{H}_A \otimes \mathcal{H}_B$ becomes $\sum_k \sigma_k |u_k\rangle|v_k\rangle$.
- **Singular value expansion (SVE):** the same expansion for an integral kernel, obtained from the SVD of its associated Hilbert–Schmidt operator.
- **Continuous SVD / functional SVD:** alternative names used in approximation theory and numerical analysis.
- **Separated representation / separable expansion:** the general sum-of-products form, without requiring orthogonality or optimality.
- **Singular system of an integral operator:** the singular values together with the left and right singular functions behind the expansion.

**The associated operator.** The kernel $f$ defines
$$T_f : L^2(Y) \to L^2(X), \qquad (T_f g)(x) = \int_Y f(x,y)\, g(y)\, d\nu(y).$$
$T_f$ is Hilbert–Schmidt with $\|T_f\|_{HS} = \|f\|_{L^2}$, hence compact. So it has a singular system: $T_f v_k = \sigma_k u_k$, where the $\sigma_k^2$ are the nonzero eigenvalues of $T_f^* T_f$. In particular $\sum_k \sigma_k^2 = \|f\|_{L^2}^2$, and this "energy" bookkeeping is what lets **SVD Entropy** carry over to functions. The rank of $T_f$ equals the **separation rank** of $f$, the minimum number of separable terms needed for an exact representation (infinite unless $f$ is a finite sum of products).

**Optimal truncation.** Keeping the first $r$ terms, $f_r = \sum_{k \leq r} \sigma_k u_k \otimes v_k$, gives the best approximation of separation rank at most $r$, with
$$\boxed{\|f - f_r\|_{L^2}^2 = \sum_{k > r} \sigma_k^2.}$$
This is the continuous Eckart–Young theorem. Erhard Schmidt proved it in 1907 for integral kernels, three decades before Eckart and Young's matrix version (1936). That is why the matrix result is sometimes credited to Eckart–Young–Schmidt–Mirsky (see **Ky Fan Dominance Theorem**). A general separated representation with $r$ terms need not achieve this error, because orthogonality is what makes the truncation optimal.

**Special cases.**

- *Matrices:* $X = \{1, \dots, m\}$ and $Y = \{1, \dots, n\}$ with counting measure turn $f$ into a matrix $A$, and the expansion is exactly its SVD $A = \sum_k \sigma_k u_k v_k^\top$.
- *Quantum states:* the $\sigma_k$ are the Schmidt coefficients, and the reduced states $\rho_A = \sum_k \sigma_k^2 |u_k\rangle\langle u_k|$ and $\rho_B$ share the spectrum $\{\sigma_k^2\}$ (see **Partial Trace**). The state is entangled iff it has more than one term, and its entanglement entropy is the Shannon entropy of $\{\sigma_k^2\}$ (see **Von Neumann Entropy**).
- *Symmetric positive kernels:* if $X = Y$ and $f(x,y) = f(y,x)$ is positive semi-definite, then $u_k = v_k$ and the expansion is an eigen-expansion. Mercer's theorem adds absolute and uniform convergence when $f$ is continuous on a compact space. This underlies kernel methods.
- *Stochastic processes:* the Karhunen–Loève expansion of a process $X(t, \omega)$ is its Schmidt decomposition in $L^2(T \times \Omega)$, splitting it into deterministic modes $u_k(t)$ and uncorrelated random coefficients. Its discrete version is PCA, also called proper orthogonal decomposition.

**Uses.** Low-rank approximation of kernels and Green's functions (hierarchical matrices, fast multipole-type compression), separation of variables in high-dimensional PDE solvers, and tensor networks. Repeated Schmidt decompositions along a chain build a matrix product state (see **Matrix Product State (MPS)**).

## Matrix Product State (MPS)

A way to write a state of $N$ sites, each with $d$ levels, as a product of matrices. Instead of storing all $d^N$ amplitudes, you store one matrix for each site and each local value:

$$|\psi\rangle = \sum_{s_1,\dots,s_N} A^{[1]}_{s_1} A^{[2]}_{s_2} \cdots A^{[N]}_{s_N}\, |s_1 s_2 \cdots s_N\rangle,$$

where $A^{[i]}_{s_i}$ is a $D_{i-1} \times D_i$ matrix with $D_0 = D_N = 1$, so the product is a scalar. For periodic boundary conditions, use $\mathrm{Tr}\big(A^{[1]}_{s_1} \cdots A^{[N]}_{s_N}\big)$ instead. The inner dimensions $D_i$ are the **bond dimensions**. With $D = \max_i D_i$, the cost is $O(N d D^2)$ parameters instead of $d^N$.

**Every state has one.** Apply SVDs one site at a time, each a **Schmidt decomposition** across the cut between sites $i$ and $i+1$. This gives an exact MPS with $D_i$ equal to the Schmidt rank of that cut, which is at most $d^{\min(i,\,N-i)}$. Truncating each cut to its largest singular values gives the best approximation at a given bond dimension, cut by cut.

**Entanglement bounds.** The entanglement entropy across any cut is at most $\log D$. So an MPS with small $D$ can only describe weakly entangled states. Ground states of gapped one-dimensional Hamiltonians obey an *area law* (Hastings, 2007): their entanglement across a cut stays bounded as $N$ grows. That is why such states have accurate MPS approximations, and why the **density matrix renormalization group** (DMRG, White 1992), which optimizes over MPS, works so well in 1D.

**Examples.** GHZ, W, and the AKLT ground state all have $D = 2$.

**Same object, other names.** In numerical linear algebra, the same format applied to a general $d_1 \times \cdots \times d_N$ tensor is the **tensor train** decomposition (Oseledets, 2011), with "TT-ranks" in place of bond dimensions. MPS is the simplest *tensor network* (see **Tensor Networks**). Its 2D generalization is PEPS (projected entangled pair states).

*Source: [Wikipedia: Matrix product state](https://en.wikipedia.org/wiki/Matrix_product_state)*

## Tensor Networks

A way to write a large tensor, such as the $d^N$ amplitudes of an $N$-site quantum state, as many small tensors joined by summed-over (contracted) indices. In the diagram notation, each tensor is a node and each index is a leg. A leg shared by two nodes is contracted, and the open legs are the indices of the full tensor. The dimension of an internal leg is its **bond dimension**. It limits how much correlation or entanglement can pass through that link: across any cut, the entanglement is at most the sum of $\log D$ over the bonds the cut severs.

**Main families.**

- *MPS / tensor train:* a 1D chain, the simplest case (see **Matrix Product State (MPS)**). Its operator version is the **matrix product operator** (MPO), used for Hamiltonians, density matrices, and quantum channels.
- *PEPS (projected entangled pair states):* a 2D lattice of tensors, one per site, suited to area-law states in two dimensions. Contracting a PEPS exactly is #P-hard in general, so in practice it is done approximately, for example by boundary-MPS methods.
- *Tree tensor networks and MERA:* a hierarchical or multiscale layout. MERA (the multiscale entanglement renormalization ansatz) can represent the logarithmic entanglement of critical 1D systems.

**Key ideas.** *Gauge freedom:* inserting $XX^{-1}$ on any bond leaves the network unchanged. Fixing that freedom gives *canonical forms*, which make local optimization and truncation numerically stable. The cost of a contraction depends heavily on the order in which the legs are contracted, and finding the best order is NP-hard in general.

**Uses.** Ground states (DMRG), time evolution (TEBD, TDVP), thermal and open-system states (MPOs for mixed states and Lindblad dynamics), and classical simulation of quantum circuits. Outside physics, the same formats (tensor train, Tucker, hierarchical Tucker) are used to compress high-dimensional functions and neural-network weights.

**Reading.** Grégoire Misguich (2026), [Introduction to matrix-product states and tensor networks](https://arxiv.org/abs/2606.24803), lecture notes from the 9th Les Houches Summer School on Computational Physics (64 pp.). Covers MPS notation, bond dimension, gauge and canonical forms, entanglement limits, MPOs, DMRG, time evolution, a short introduction to PEPS, and mixed states, quantum channels, and Lindblad dynamics, with Julia examples in ITensor.

For a broader reference, see [tensornetwork.org](https://tensornetwork.org/), a community-edited site covering notation, network types, algorithms, software, and applications.

## Kronecker Vector

A vector that is a Kronecker product of factors, $x = x^{[1]} \otimes \cdots \otimes x^{[d]}$ with $x^{[k]} \in \mathbb{R}^{n_k}$. Each entry is a product of one entry from each factor, $x_{i_1 \cdots i_d} = x^{[1]}_{i_1} \cdots x^{[d]}_{i_d}$. So the vector has $n_1 \cdots n_d$ entries but is fixed by only $n_1 + \cdots + n_d$ numbers. Reshaped, it is a rank-one matrix ($x \otimes y = \mathrm{vec}(yx^T)$) or a rank-one tensor.

Algebra splits into one operation per factor:

- $\langle x \otimes y, u \otimes v \rangle = \langle x, u \rangle \langle y, v \rangle$
- $(P \otimes Q)(x \otimes y) = Px \otimes Qy$
- $(x \otimes y) \odot (u \otimes v) = (x \odot u) \otimes (y \odot v)$

Kronecker vectors do not form a subspace. Every vector is a sum of them, and the SVD of the reshaped matrix gives the fewest terms. See [Understanding Matrix Multiplications](post.html?file=posts/math/linear-algebra/matrix-multiplications.md), section "Kronecker vectors".

**Independence is Kronecker structure.** Let $X$ and $Y$ be discrete with $m$ and $n$ values, and let $p_{XY}$ be their joint pmf stacked as a vector (with $Y$'s index running fastest). Then $X$ and $Y$ are independent if and only if

$$
	p_{XY} = p_X \otimes p_Y
$$

that is, the joint probability table $p_X p_Y^T$ has rank one. For $d$ independent variables, the joint pmf is the Kronecker vector of the $d$ marginals. The continuous version is $f_{X,Y}(x, y) = f_X(x) f_Y(y)$. A mixture of $R$ independent models (latent class models, naive Bayes) is a sum of $R$ Kronecker vectors with nonnegative weights, which is a nonnegative CP decomposition of the joint table.

The inner product rule is then the statement that expectations factorize. For functions $g$ and $h$, write $g(x) \otimes h(y)$ for the vector with entries $g(x_i) h(y_j)$. Then

$$
	\mathbb{E}[g(X)\, h(Y)] = \langle p_X \otimes p_Y,\; g(x) \otimes h(y) \rangle = \langle p_X, g(x) \rangle\, \langle p_Y, h(y) \rangle = \mathbb{E}[g(X)]\, \mathbb{E}[h(Y)]
$$

**Distribution of a product.** For independent $X, Y$ and $Z = XY$, collect the joint probability over the level sets $xy = z$. In the discrete case, $\mathbb{P}(Z = z) = \sum_{(i, j) \,:\, x_i y_j = z} [p_X]_i\, [p_Y]_j$, a sum of entries of the Kronecker vector along a "hyperbola". In the continuous case,

$$
	f_Z(z) = \int_{-\infty}^{\infty} f_X(x)\, f_Y\!\left(\frac{z}{x}\right) \frac{dx}{|x|}
$$

This is a **multiplicative (Mellin) convolution**, $f_Z = f_X \star f_Y$. Compare a sum $X + Y$: there the joint mass is summed along the lines $x + y = s$, giving the ordinary convolution $f_X * f_Y$.

**Mellin transform.** For a density on $(0, \infty)$,

$$
	\mathcal{M}[f](s) = \int_0^\infty x^{s-1} f(x)\, dx = \mathbb{E}\big[X^{s-1}\big]
$$

The Mellin transform turns multiplicative convolution into multiplication, just as the Fourier transform does for ordinary convolution. For positive independent $X$ and $Y$,

$$
	\mathcal{M}[f_{XY}](s) = \mathcal{M}[f_X](s)\, \mathcal{M}[f_Y](s)
$$

This follows from the factorized expectation with $g(x) = x^{s-1}$ and $h(y) = y^{s-1}$. The test function $(xy)^{s-1} = x^{s-1}\, y^{s-1}$ is itself a Kronecker product, and it depends on $(x, y)$ only through $xy$. Power functions are the characters of the multiplicative group, in the same way that $e^{i\omega x}$ are the characters of the additive group. Substituting $x = e^t$ makes this exact: $\mathcal{M}[f_X](s) = \mathbb{E}\big[e^{(s-1)\log X}\big]$ is the moment generating function of $\log X$, and $\log Z = \log X + \log Y$ turns the product into a sum. For variables taking both signs, split them into sign and magnitude and apply the transform to $|X|$ and $|Y|$.

*Example.* For $X, Y \sim \mathrm{Uniform}(0, 1)$ independent, $\mathcal{M}[f_X](s) = 1/s$. So $\mathcal{M}[f_{XY}](s) = 1/s^2$, the Mellin transform of $f_{XY}(z) = -\ln z$ on $(0, 1)$. This matches the direct integral $\int_z^1 dx/x = -\ln z$.

## Spectral Mapping Theorem

For $A \in M_n(\mathbb{C})$ and $f$ holomorphic on an open set containing the spectrum $\sigma(A)$,
$$\sigma\bigl(f(A)\bigr) = f\bigl(\sigma(A)\bigr) = \{ f(\lambda) : \lambda \in \sigma(A) \},$$
and eigenvectors carry over: $Ax = \lambda x \Rightarrow f(A)x = f(\lambda)x$. So $\sin\lambda$ is an eigenvalue of $\sin A$, $e^{t\lambda}$ of $e^{tA}$, $1/\lambda$ of $A^{-1}$, and there are no others. No diagonalizability is needed. **Refinement:** with the spectral decomposition $A = \sum_\lambda (\lambda P_\lambda + D_\lambda)$ (eigenprojections $P_\lambda$, eigennilpotents $D_\lambda$) and Taylor coefficients $a_{k,\lambda} = f^{(k)}(\lambda)/k!$,
$$f(A) = \sum_{\lambda \in \sigma(A)} \Bigl( f(\lambda)\,P_\lambda + \sum_{k=1}^{m_\lambda - 1} a_{k,\lambda}\, D_\lambda^k \Bigr),$$
and by uniqueness of the decomposition this *is* the spectral decomposition of $f(A)$: eigenvalues of $A$ with the same image $f(\lambda) = \nu$ merge, their projections add, and their nilpotent parts combine. Only the first $m_\lambda - 1$ derivatives of $f$ at each eigenvalue matter, and $f'(\lambda) = 0$ shortens the Jordan chain. **Uses:** reading off the stable and unstable directions of $e^{tA}$ without computing it, inverting $A$ through $f(z) = 1/z$, and the convergence proof of the power method (take $f(z) = z^k$). Full notes with proofs and examples: [The Spectral Mapping Theorem](post.html?file=posts/math/linear-algebra/spectral-mapping-theorem.md).

## Fat Shattering Dimension

A scale-sensitive complexity measure for classes of real-valued functions, generalizing VC dimension. A set $S = \{x_1, \dots, x_n\}$ is $\gamma$-shattered by a function class $\mathcal{G}$ if there exists a witness vector $r \in \mathbb{R}^n$ such that for every labeling $y \in \{-1, +1\}^n$, some $g \in \mathcal{G}$ satisfies $y_i(g(x_i) - r_i) \geq \gamma$ — meaning $g$ can be pushed at least $\gamma$ above or below each threshold $r_i$ in whichever direction the labeling demands. The fat shattering dimension $\text{fat}_\gamma(\mathcal{G})$ is the size of the largest set that can be $\gamma$-shattered. Unlike VC dimension (which is the $\gamma = 0$ binary case), it captures the margin structure of real-valued function classes and is central to generalization bounds for regression and margin-based classification.

## Ledoux–Talagrand Contraction Lemma

**Tags:** learning-theory, probability, empirical-processes

Composing with a Lipschitz function cannot increase Rademacher complexity by more than the Lipschitz constant. Let $\varepsilon_1, \ldots, \varepsilon_n$ be independent Rademacher signs ($\pm 1$ with probability $\tfrac12$ each), $T \subseteq \mathbb{R}^n$ a bounded set, and $\varphi_1, \ldots, \varphi_n : \mathbb{R} \to \mathbb{R}$ each $L$-Lipschitz. Then

$$
	\mathbb{E}_\varepsilon \sup_{t \in T} \sum_{i=1}^n \varepsilon_i\, \varphi_i(t_i) \;\le\; L\; \mathbb{E}_\varepsilon \sup_{t \in T} \sum_{i=1}^n \varepsilon_i\, t_i
$$

For a function class $\mathcal{F}$ and a sample $x_1, \ldots, x_n$, take $T = \{(f(x_1), \ldots, f(x_n)) : f \in \mathcal{F}\}$. This gives the form used in learning theory:

$$
	\hat{\mathfrak{R}}_n(\varphi \circ \mathcal{F}) \le L\, \hat{\mathfrak{R}}_n(\mathcal{F})
$$

**Proof idea.** Condition on $\varepsilon_2, \ldots, \varepsilon_n$ and write $A(t) = \sum_{i \ge 2} \varepsilon_i \varphi_i(t_i)$. Averaging over $\varepsilon_1$ gives

$$
	\tfrac12 \sup_{t, s \in T} \big[\varphi_1(t_1) - \varphi_1(s_1) + A(t) + A(s)\big]
$$

Since $\varphi_1(t_1) - \varphi_1(s_1) \le L|t_1 - s_1|$, and swapping $t$ and $s$ shows the absolute value can be dropped, this is at most the same expression with $\varphi_1(u)$ replaced by $Lu$. Repeat for each coordinate.

**Absolute-value version.** The original statement (Ledoux and Talagrand, 1991, Theorem 4.12) is for $\sup_t \big|\sum_i \varepsilon_i \varphi_i(t_i)\big|$. It needs $\varphi_i(0) = 0$ and costs a factor of 2. It also holds with $\mathbb{E}\, G(\cdot)$ in place of $\mathbb{E}$, for any convex increasing $G$.

**Uses.** Generalization bounds for Lipschitz losses: bound the complexity of the class, then contract through the loss. Margin bounds: the ramp loss is $1/\gamma$-Lipschitz, which gives the $1/\gamma$ factor. Layer-by-layer ("peeling") bounds for neural networks with Lipschitz activations.

**Vector-valued extension.** For $\varphi_i : \mathbb{R}^K \to \mathbb{R}$ that are $L$-Lipschitz in $\ell_2$, Maurer (2016) shows

$$
	\mathbb{E} \sup_{f} \sum_i \varepsilon_i\, \varphi_i(f(x_i)) \le \sqrt{2}\, L\; \mathbb{E} \sup_{f} \sum_{i, k} \varepsilon_{ik}\, f_k(x_i)
$$

with independent signs $\varepsilon_{ik}$. This handles multiclass losses and vector-valued layers.

**Sources.** Michel Ledoux and Michel Talagrand (1991), *Probability in Banach Spaces: Isoperimetry and Processes*, Springer, Theorem 4.12. Andreas Maurer (2016), [A vector-contraction inequality for Rademacher complexities](https://arxiv.org/abs/1605.00251), *ALT 2016*.

## Resolution of the Identity

The statement that the identity operator on a Hilbert space can be decomposed as a sum (or integral) over a complete set of projectors. In the discrete case, given an orthonormal basis $\{|e_i\rangle\}$, this is $I = \sum_i |e_i\rangle\langle e_i|$ — any vector $|v\rangle = \sum_i \langle e_i | v \rangle |e_i\rangle$ is recovered by "inserting the identity." For a self-adjoint operator $T$ with continuous spectrum, the sum generalizes to a projection-valued measure $\Omega_T$: $I = \int_{-\infty}^{\infty} d\Omega_T(\lambda)$, and the spectral theorem gives $T = \int \lambda\, d\Omega_T(\lambda)$. In physics (Dirac notation) the continuous case is written formally as $I = \int |x\rangle\langle x|\,dx$, which is how one inserts a completeness relation to move between position, momentum, or energy representations. The Borel functional calculus extends this further: given the spectral decomposition, any Borel function $h$ can be applied to $T$ via $h(T) = \int h(\lambda)\,d\Omega_T(\lambda)$.

## Woodbury Matrix Identity

For $A \in \mathbb{R}^{n \times n}$, $U \in \mathbb{R}^{n \times k}$, $C \in \mathbb{R}^{k \times k}$, $V \in \mathbb{R}^{k \times n}$ with $A$ and $C$ invertible: $(A + UCV)^{-1} = A^{-1} - A^{-1}U(C^{-1} + VA^{-1}U)^{-1}VA^{-1}$. The key insight is that inverting the $n \times n$ matrix $A + UCV$ reduces to inverting the $k \times k$ matrix $C^{-1} + VA^{-1}U$, so when $k \ll n$ and $A^{-1}$ is already known, the update is much cheaper than a full $O(n^3)$ inversion. When $U = u$ and $V = v^\top$ are vectors (rank-1 case), this reduces to the Sherman–Morrison formula. Derived from block inversion of a $(n+k) \times (n+k)$ matrix via the Schur complement. Central to the Kalman filter (where the state covariance is updated by a low-rank observation model), recursive least squares, and the matrix determinant lemma $\det(A + UCV) = \det(C^{-1} + VA^{-1}U)\,\det(C)\,\det(A)$.

## Sherman–Morrison Formula

Given an invertible matrix $A$ and column vectors $u, v$, the inverse of the rank-1 update $A + uv^\top$ is $(A + uv^\top)^{-1} = A^{-1} - \frac{A^{-1} u v^\top A^{-1}}{1 + v^\top A^{-1} u}$, valid whenever $1 + v^\top A^{-1} u \neq 0$. Instead of recomputing the full inverse from scratch ($O(n^3)$), this updates it in $O(n^2)$ using only matrix-vector products with the already-known $A^{-1}$. A special case of the Woodbury identity $(A + UCV)^{-1} = A^{-1} - A^{-1}U(C^{-1} + VA^{-1}U)^{-1}VA^{-1}$, which handles rank-$k$ updates. Used in quasi-Newton methods (e.g. BFGS, where each step applies a rank-2 update to the approximate inverse Hessian) and online/streaming settings where a matrix is modified one row or column at a time. A statistical instance: the second-moment matrix $\mathbb{E}[xx^\top] = \Sigma + \mu\mu^\top$ is a rank-one update of the covariance (see **Moment Matrix vs. Covariance Rank**). See [Wikipedia: Sherman–Morrison formula](https://en.wikipedia.org/wiki/Sherman%E2%80%93Morrison_formula).

## Determinant–Trace Identity: $\det(e^A) = e^{\mathrm{tr}(A)}$

The identity holds for **every** square matrix $A \in \mathbb{C}^{n \times n}$: real or complex, diagonalizable or not, singular or not. There are no exceptions:

$$\det\!\bigl(e^A\bigr) \;=\; e^{\mathrm{tr}(A)}.$$

**Intuition.** This is the matrix lift of the scalar identity $\exp\bigl(\sum_i \lambda_i\bigr) = \prod_i \exp(\lambda_i)$. Three spectral facts do all the work: **(1) the eigenvalues of $e^A$ are $e^{\lambda_i}$** where $\lambda_i$ are the eigenvalues of $A$ (since every analytic function of $A$ acts as the corresponding scalar function on each eigenvalue — if $Av = \lambda v$ then $e^A v = e^\lambda v$, and this extends to the generalized eigenspaces in the Jordan form); **(2) $\mathrm{tr}(A) = \sum_i \lambda_i$**; **(3) $\det(M) = \prod_i \mu_i$** for $M$'s eigenvalues. Chaining them: $\det(e^A) = \prod_i e^{\lambda_i} = e^{\sum_i \lambda_i} = e^{\mathrm{tr}(A)}$. So the identity is just "$\exp$ converts sums to products" read through the spectral decomposition.

**One-line proof via Schur / Jordan.** Triangularize $A = T^{-1}\Lambda T$ with $\Lambda$ upper-triangular carrying the eigenvalues $\lambda_1, \ldots, \lambda_n$ on its diagonal (counted with algebraic multiplicity). Then $e^A = T^{-1} e^\Lambda T$ is also triangular with diagonal entries $e^{\lambda_i}$, so
$$\det(e^A) = \prod_i e^{\lambda_i} = e^{\sum_i \lambda_i} = e^{\mathrm{tr}(A)}.$$
Holds over $\mathbb{R}$ or $\mathbb{C}$, for any $A$ (no diagonalizability required — the Jordan form has the same diagonal).

**Differential-equations proof (Liouville / Jacobi).** The matrix ODE $\Phi'(t) = A\Phi(t)$, $\Phi(0) = I$ has solution $\Phi(t) = e^{tA}$. Its determinant satisfies Jacobi's formula $\tfrac{d}{dt}\det\Phi = \mathrm{tr}(A)\det\Phi$, giving $\det\Phi(t) = e^{t\,\mathrm{tr}(A)}$; set $t = 1$.

**Why it matters.** (i) **Lie groups from Lie algebras.** If $\mathrm{tr}(A) = 0$ then $\det(e^A) = e^0 = 1$, so $\exp$ maps the trace-zero matrices $\mathfrak{sl}(n)$ into the unit-determinant group $\mathrm{SL}(n)$, and products of such exponentials give *all* of $\mathrm{SL}(n)$. A single exponential is not always enough: in $\mathrm{SL}(2,\mathbb{R})$, $\begin{pmatrix}-1 & 1\\ 0 & -1\end{pmatrix}$ is not $e^A$ for any real $A$. Trace zero does **not** give rotations. $A = \mathrm{diag}(1,-1)$ has trace $0$, but $e^A = \mathrm{diag}(e, e^{-1})$ is not orthogonal. To get the **special orthogonal group** $\mathrm{SO}(n)$, restrict to **skew-symmetric** $A$ ($A^\top = -A$, the Lie algebra $\mathfrak{so}(n)$). Then $e^A (e^A)^\top = e^A e^{-A} = I$, so $e^A$ is orthogonal, and since skew-symmetric matrices have zero diagonal, $\mathrm{tr}(A) = 0$ and the identity gives $\det(e^A) = 1$. Because $\mathrm{SO}(n)$ is compact and connected, $\exp : \mathfrak{so}(n) \to \mathrm{SO}(n)$ is onto: every rotation is $e^A$ for some skew-symmetric $A$. This is the Lie-algebra / Lie-group link for volume-preserving flows. (ii) In continuous dynamical systems $\dot x = Ax$, the phase-volume expansion rate is $\mathrm{tr}(A)$ — a system is **volume-preserving** iff $\mathrm{tr}(A) = 0$, **dissipative** iff $\mathrm{tr}(A) < 0$ (Liouville's theorem for Hamiltonian flows is the nonlinear generalization). (iii) In numerical linear algebra this gives the cheapest stable way to evaluate $\log\det M$ for $M \succ 0$: $\log\det M = \mathrm{tr}(\log M)$, which plays nicely with Lanczos / Hutchinson stochastic trace estimation without forming eigenvalues. (iv) For probabilistic models (Gaussians, normalizing flows), the Jacobian log-determinant of an infinitesimal transformation $I + \epsilon A$ is $\epsilon\,\mathrm{tr}(A) + O(\epsilon^2)$ — the identity's linearization.

## Similitude (Similarity Transformation)

A map $x \mapsto sOx$ that combines a uniform scaling $s > 0$ with a rotation $O \in \mathbf{SO}(d)$. It preserves shape (angles and length ratios) but not size. Similitudes form the group $\mathbf{Sim} = (0,\infty) \times \mathbf{SO}(d)$. Some definitions also include a translation.

## Whitening Transformation

A linear change of variables that turns a random vector $X \in \mathbb{R}^n$ with mean $\mu$ and covariance $\Sigma$ (assumed PD) into a vector $Y = W(X - \mu)$ with $\mathbb{E}[Y] = 0$ and $\mathrm{Cov}(Y) = I$ — so that $Y$'s components are **uncorrelated with unit variance**, like white noise (hence "whitening" / "sphering"). The defining condition on the whitening matrix is
$$W \Sigma W^\top = I \quad \Longleftrightarrow \quad W^\top W = \Sigma^{-1}.$$
This has infinitely many solutions — if $W$ whitens then so does $QW$ for any orthogonal $Q$ — so one picks a specific $W$ per application. **Common choices.** (i) *ZCA / Mahalanobis whitening:* $W = \Sigma^{-1/2}$ (the symmetric PD square root). Uniquely minimizes $\mathbb{E}\|Y - X\|^2$ among whitenings — preserves the original features as much as possible. (ii) *PCA whitening:* $W = \Lambda^{-1/2} U^\top$ where $\Sigma = U\Lambda U^\top$. Axis-aligns the decorrelated data to the principal components, useful when you want to rank dimensions by variance or truncate. (iii) *Cholesky whitening:* $W = L^{-1}$ with $\Sigma = LL^\top$. Triangular and cheap — the default in GLS-style implementations since it corresponds to regressing $i$-th observation on earlier ones. (iv) *ZCA-cor / PCA-cor:* variants whitening the correlation matrix first, which preserves interpretability of features with heterogeneous units. The non-uniqueness is a feature: ZCA minimizes distortion, PCA aligns with variance, Cholesky respects causal/temporal ordering. **Uses.** In **GLS**, premultiplying the linear model by $L^{-1}$ (where $\Omega = LL^\top$) whitens the noise and reduces to plain OLS on the transformed system — which is exactly the Gauss–Markov/Aitken derivation. In **ML preprocessing**, whitening inputs removes the feature covariance so downstream algorithms (ICA, k-means, many clustering and matching-pursuit methods) see an isotropic geometry; PCA whitening followed by rotation is the standard first step in **ICA** (decorrelation is necessary but not sufficient for independence). In **neural nets**, batch-norm is a stochastic running-mean standardization and ZCA-whitening augmentation has been used as data preprocessing; "whitened" features behave better for methods sensitive to condition number. **Caveats.** In high dimensions $\hat\Sigma$ from finite samples is ill-conditioned or singular, so practical whitening uses shrinkage-regularized covariance $(\hat\Sigma + \lambda I)^{-1/2}$ (Ledoit–Wolf). In infinite-dimensional / functional settings the covariance operator has unbounded inverse, and only *partial* whitening is meaningful.

## Gauss–Markov Theorem

The foundational optimality result for ordinary least squares (OLS). For the linear model $y = X\beta + \varepsilon$ under four assumptions —
1. **Linearity in parameters:** $\mathbb{E}[y \mid X] = X\beta$ (the regressors may be nonlinear in raw variables).
2. **Strict exogeneity:** $\mathbb{E}[\varepsilon \mid X] = 0$ (errors uncorrelated with the regressors in expectation).
3. **Full column rank:** $X$ has rank $p$, so $X^\top X$ is invertible.
4. **Spherical errors:** $\mathrm{Cov}(\varepsilon \mid X) = \sigma^2 I$ — homoskedastic *and* uncorrelated across observations.

— the OLS estimator $\hat\beta = (X^\top X)^{-1} X^\top y$ is **BLUE**: among all **linear unbiased** estimators $\tilde\beta = Cy$ (with $C$ a function of $X$ only and $\mathbb{E}[\tilde\beta] = \beta$ for all $\beta$), OLS has minimum variance in the Loewner-order sense,
$$\mathrm{Cov}(\tilde\beta) \;-\; \mathrm{Cov}(\hat\beta) \;=\; \mathrm{Cov}(\tilde\beta) - \sigma^2(X^\top X)^{-1} \;\succeq\; 0.$$
Equivalently, for every linear combination $c^\top\beta$, $\mathrm{Var}(c^\top \hat\beta) \leq \mathrm{Var}(c^\top \tilde\beta)$. **What it does *not* require.** No Gaussianity, no i.i.d.-ness beyond the second-moment conditions, no symmetry or finite higher moments. Under Gaussian noise OLS becomes the MLE and additionally attains the Cramér–Rao bound among *all* unbiased estimators (linear or not), but Gauss–Markov itself restricts attention to linear estimators. **What it does not say.** Nothing about bias-variance tradeoff: shrinkage estimators (ridge, James–Stein, PCR) are *biased* and therefore outside the theorem's scope — and indeed achieve lower MSE than OLS in many regimes (see the Shrinkage entry). **Aitken's extension.** When assumption 4 fails — $\mathrm{Cov}(\varepsilon) = \Omega$ for some known non-scalar PD matrix $\Omega$ — OLS remains unbiased but loses BLUE status; **GLS** with the whitened objective $\|y - X\beta\|_{\Omega^{-1}}^2$ recovers it (Aitken 1935). The heteroskedastic-only special case recovers **WLS** optimality with weights $1/\sigma_i^2$. **Proof idea.** For any competing $\tilde\beta = Cy$ with $CX = I$ (the unbiasedness constraint), write $C = (X^\top X)^{-1}X^\top + D$ with $DX = 0$, expand $\mathrm{Cov}(\tilde\beta) = \sigma^2 CC^\top = \sigma^2(X^\top X)^{-1} + \sigma^2 DD^\top$, and observe $DD^\top \succeq 0$ with equality iff $D = 0$.

## Weighted Least Squares (WLS)

An OLS variant for the linear model $y = X\beta + \varepsilon$ with *heteroskedastic* but *uncorrelated* errors: $\mathrm{Var}(\varepsilon_i) = \sigma_i^2$, $\mathrm{Cov}(\varepsilon_i, \varepsilon_j) = 0$ for $i \neq j$. The estimator minimizes a weighted sum of squared residuals,
$$\hat\beta_{\mathrm{WLS}} = \arg\min_\beta \sum_{i=1}^n w_i (y_i - x_i^\top \beta)^2 = (X^\top W X)^{-1} X^\top W y,$$
where $W = \mathrm{diag}(w_1, \dots, w_n)$ is the diagonal weight matrix with **BLUE weights** $w_i = 1/\sigma_i^2$ — down-weighting noisier observations exactly in proportion to their precision. **Interpretation:** equivalent to OLS on the rescaled problem $\tilde y_i = y_i/\sigma_i$, $\tilde x_i = x_i/\sigma_i$, which has homoskedastic unit-variance noise. Under independent Gaussian errors $\varepsilon_i \sim \mathcal{N}(0, \sigma_i^2)$ with *known* $\sigma_i$, WLS is the maximum-likelihood estimator; its covariance is $\mathrm{Cov}(\hat\beta_{\mathrm{WLS}}) = (X^\top W X)^{-1}$ (when $w_i = 1/\sigma_i^2$). **Relationship to GLS:** WLS is exactly GLS with a diagonal noise covariance $\Omega = W^{-1} = \mathrm{diag}(\sigma_i^2)$ — no cross-observation correlation is modeled. **Feasible WLS:** when $\sigma_i^2$ is unknown, fit a preliminary OLS, estimate a variance function $\sigma_i^2 = g(x_i; \theta)$ from the squared residuals, and plug in $\hat w_i = 1/\hat\sigma_i^2$; iterating gives *iteratively reweighted least squares* (IRLS), which is also the engine behind M-estimators (robust regression) and GLM fitting.

## Half-Quadratic Regularizer

A framework for minimizing objectives containing a *non-quadratic* penalty $\phi(r)$ — on residuals, gradients, or coefficients — by replacing $\phi$ with a family of **quadratic surrogates** parameterized by auxiliary weights, then alternating between updating the weights in closed form and solving a weighted quadratic subproblem for the model parameters. Under mild regularity, any sufficiently well-behaved $\phi$ admits the **multiplicative half-quadratic decomposition** (Geman–Reynolds 1992)
$$\phi(r) \;=\; \min_{w \geq 0} \left\{ \tfrac{1}{2}\, w\, r^2 + \psi(w) \right\},$$
where $\psi$ is a convex conjugate-like function determined by $\phi$; a dual **additive** form $\phi(r) = \min_v \{\tfrac{1}{2}(r - v)^2 + \xi(v)\}$ (Geman–Yang 1995) gives an alternative surrogate based on a shifted quadratic. Substituting into an objective of the form $F(\beta) = \sum_i \phi(y_i - x_i^\top\beta) + \text{(data term)}$ yields a joint problem in $(\beta, w)$; block-coordinate descent alternates
(i) **weight update** $w_i \gets \arg\min_w \{\tfrac12 w r_i^2 + \psi(w)\}$ (closed form, depends only on current residuals), and
(ii) **parameter update** $\beta \gets \arg\min_\beta \sum_i w_i (y_i - x_i^\top \beta)^2$ — a **weighted least-squares** solve. This is an instance of majorization–minimization (Hunter–Lange 2004): each iteration majorizes $F$ by a quadratic upper bound tight at the current iterate, so $F$ decreases monotonically, even when $F$ itself is nonconvex.

**IRLS as a special case.** Iteratively Reweighted Least Squares (see [IRLS — Wikipedia](https://en.wikipedia.org/wiki/Iteratively_reweighted_least_squares)) is exactly the HQ scheme applied to $\ell_p$-like penalties $\phi(r) = |r|^p$: the weight update gives
$$\beta^{(t+1)} = \arg\min_\beta \sum_i w_i^{(t)} (y_i - x_i^\top \beta)^2, \qquad w_i^{(t)} = |y_i - x_i^\top \beta^{(t)}|^{\,p-2}.$$
For $p = 2$ it collapses to a single WLS solve; for $p = 1$ (least absolute deviations, basis pursuit / compressed sensing) stabilization $w_i = 1/\max(\delta, |r_i|)$ is required, which is equivalent to the quadratic smoothing of a Huber penalty near the origin. For $0 < p < 1$ (nonconvex sparse recovery) the same recipe still converges monotonically to a stationary point.

**Scope.** HQ / IRLS handles any penalty admitting a quadratic majorant — Huber, Tukey biweight, Welsch, Geman–McClure, Cauchy, log-sum (reweighted-$\ell_1$), Charbonnier, and total variation — and is the standard engine behind robust M-estimators, Fisher scoring for GLMs, and iteratively reweighted-$\ell_1$ for enhanced sparsity (Candès–Wakin–Boyd 2008). The appeal is that each inner solve is a *convex* weighted quadratic — cheap, well-conditioned, and compatible with sparse linear algebra — even when the overall objective is non-smooth or nonconvex.

## Generalized Least Squares (GLS)

An extension of ordinary least squares for the linear model $y = X\beta + \varepsilon$ when the noise covariance is $\mathrm{Cov}(\varepsilon) = \Omega$, a known symmetric positive-definite matrix — not necessarily $\sigma^2 I$. The estimator minimizes the Mahalanobis residual $\|y - X\beta\|_{\Omega^{-1}}^2 = (y - X\beta)^\top \Omega^{-1}(y - X\beta)$, giving
$$\hat\beta_{\mathrm{GLS}} = (X^\top \Omega^{-1} X)^{-1} X^\top \Omega^{-1} y, \qquad \mathrm{Cov}(\hat\beta_{\mathrm{GLS}}) = (X^\top \Omega^{-1} X)^{-1}.$$
Operationally, GLS is OLS on a "whitened" problem: take any factor $\Omega = L L^\top$ (e.g., Cholesky) and pre-multiply by $L^{-1}$ to get $L^{-1} y = L^{-1} X \beta + L^{-1}\varepsilon$ whose noise is isotropic, then apply OLS. **Aitken's theorem (1935)** is the Gauss–Markov analogue: among linear unbiased estimators of $\beta$, $\hat\beta_{\mathrm{GLS}}$ has minimum variance (BLUE) when $\Omega$ is correctly specified. **Special cases:** $\Omega = \sigma^2 I$ recovers OLS; $\Omega$ diagonal recovers *weighted* least squares (WLS), with weights $w_i = 1/\Omega_{ii}$ that down-weight noisier observations. **Feasible GLS (FGLS):** when $\Omega$ is unknown, estimate it (typically from OLS residuals under a parametric model — AR(1) for autocorrelation, a variance function for heteroskedasticity), then plug in $\hat\Omega$; asymptotically equivalent to GLS but only approximately BLUE in finite samples. **Uses:** heteroskedastic errors (cross-sectional data with varying noise scales), autocorrelated errors (time series, panel data), clustered/grouped data, and any setting where the residuals' covariance structure is not i.i.d.

## Total Least Squares (TLS)

A regression method for the errors-in-variables setting, where both the design matrix $X$ *and* the response $y$ are noisy: $X = X_0 + E$, $y = y_0 + r$ with $X_0 \beta = y_0$. Where OLS minimizes only the vertical residual $\|y - X\beta\|^2$ (treating $X$ as exact), TLS minimizes the combined perturbation $\|[E \; r]\|_F^2$ subject to $(X - E)\beta = y - r$ — i.e., the smallest joint correction to both $X$ and $y$ that makes the system consistent. **SVD solution:** form the augmented matrix $[X \; y] \in \mathbb{R}^{n \times (p+1)}$, compute its SVD $[X\;y] = U\Sigma V^\top$, and use the right singular vector $v_{p+1}$ corresponding to the smallest singular value $\sigma_{p+1}$; partitioning $v_{p+1} = \begin{bmatrix} v_X \\ v_y \end{bmatrix}$ gives $\hat\beta_{\mathrm{TLS}} = -v_X / v_y$ (valid when $v_y \neq 0$). This is a direct consequence of the Eckart–Young theorem: zeroing out $\sigma_{p+1}$ yields the nearest rank-$p$ matrix to $[X \; y]$ in Frobenius norm, which is exactly the smallest joint perturbation making the augmented system rank-deficient (hence consistent). **Geometric interpretation:** in the univariate case (fitting a line to $(x_i, y_i)$ points), TLS minimizes *orthogonal* (perpendicular) distances to the line rather than vertical distances — this is **orthogonal regression**, and when the $x$- and $y$-errors share units and variance it coincides with Deming regression. **Comparison with OLS:** OLS is biased when $X$ is noisy (attenuation bias, pulling slopes toward zero); TLS removes that bias when the noise is isotropic across $[E \; r]$. **Extensions:** *generalized* TLS scales the augmentation by a known noise covariance; *truncated* TLS handles near-rank-deficient $[X \; y]$ by zeroing multiple trailing singular values, combining errors-in-variables correction with SVD-filter-style regularization.

## Shrinkage (Statistics)

The practice of pulling a raw estimate toward a reference value (often zero, or a grand mean) to trade bias for reduced variance and achieve lower mean squared error. The foundational result is Stein's paradox (1956) and the James–Stein estimator (1961): for estimating the mean of a multivariate Gaussian in dimension $p \geq 3$, the MLE $\hat\mu = x$ is *inadmissible* — the shrunken estimator $\hat\mu_{JS} = \left(1 - \frac{(p-2)\sigma^2}{\|x\|^2}\right) x$ strictly dominates it in MSE for every true $\mu$, despite being biased. This showed that unbiasedness is not optimality. Most modern regularization methods are shrinkage estimators: ridge regression shrinks OLS coefficients smoothly via $\hat\beta_\lambda = (X^\top X + \lambda I)^{-1} X^\top y$; lasso shrinks via soft-thresholding and induces sparsity; principal component regression shrinks by hard-thresholding in the SVD basis. Bayesian posterior means are shrinkage estimators where the prior sets the target and strength. Empirical Bayes methods estimate the shrinkage strength from the data itself (Efron–Morris). The unifying theme: combining a noisy direct estimate with "other information" — whether a prior, a low-dimensional subspace, or simply the origin — can beat using the direct estimate alone.

## Ridge, Lasso, and Elastic Net

A family of penalized least-squares estimators that differ only in the penalty norm, and together cover the most common regularized regression setups:

$$\hat\beta(\lambda, \alpha) \;=\; \arg\min_\beta \;\tfrac{1}{2}\|y - X\beta\|_2^2 \;+\; \lambda\!\left(\alpha \|\beta\|_1 + \tfrac{1-\alpha}{2}\|\beta\|_2^2\right).$$

$\alpha = 0$ is **ridge** (pure $\ell_2$), $\alpha = 1$ is **lasso** (pure $\ell_1$), $0 < \alpha < 1$ is **elastic net**.

**Ridge ($\ell_2$ / Tikhonov).** Closed form $\hat\beta_{\mathrm{ridge}} = (X^\top X + \lambda I)^{-1} X^\top y$. Replaces the possibly ill-conditioned Gram matrix with the strictly positive-definite $X^\top X + \lambda I$, so a unique solution exists even when $p > n$ or $X$ is rank-deficient. **SVD picture:** with $X = U\Sigma V^\top$, ridge is the smooth spectral filter $\hat\beta = \sum_i \frac{\sigma_i}{\sigma_i^2 + \lambda}(u_i^\top y)\,v_i$ — damp small-$\sigma_i$ directions (high-variance in OLS), pass through large-$\sigma_i$ directions almost unchanged. Contrast with PCR's hard-threshold filter. **Bayesian interpretation:** MAP under a Gaussian prior $\beta \sim \mathcal{N}(0, \tau^2 I)$ with $\lambda = \sigma^2/\tau^2$. **Effective degrees of freedom:** $\mathrm{tr}[H_\lambda] = \sum_i \sigma_i^2/(\sigma_i^2 + \lambda)$, used in GCV / AIC tuning. Shrinks every coefficient continuously toward zero but sets none exactly to zero — **no sparsity**. Same machinery appears as **Tikhonov regularization** for inverse problems and **weight decay** in neural networks.

**Lasso ($\ell_1$).** Tibshirani (1996). The $\ell_1$ penalty is the tightest convex relaxation of the non-convex $\ell_0$ count penalty, and — unlike $\ell_2$ — produces **exact sparsity**: coefficients are set to exactly zero, so lasso performs simultaneous estimation and variable selection. **Geometry:** the $\ell_1$ ball has corners on the coordinate axes, so level sets of the least-squares objective typically touch it at a corner, forcing some $\hat\beta_j = 0$. **Orthonormal design closed form:** when $X^\top X = I$, lasso is coordinatewise **soft-thresholding** $\hat\beta_j = \mathrm{sign}(z_j)\max(|z_j| - \lambda, 0)$ with $z = X^\top y$ — compare ridge's proportional shrinkage $z_j/(1+\lambda)$ and best-subset's hard thresholding $z_j\,\mathbb{1}[|z_j| > \lambda]$. **KKT conditions** characterize the active set: on the support, $X_S^\top(y - X\hat\beta) = \lambda\,\mathrm{sign}(\hat\beta_S)$; off-support, $|x_j^\top(y - X\hat\beta)| \leq \lambda$. **Bayesian interpretation:** MAP under a Laplace prior. **Solution path:** piecewise linear in $\lambda$ (LARS; Efron et al., 2004). **Guarantees:** under restricted-eigenvalue or irrepresentability conditions on $X$, lasso achieves near-minimax prediction error $O(\sigma^2 s \log p / n)$ and consistent support recovery, where $s$ is the sparsity of the true $\beta$. **Caveats:** biased on the selected support (selected coefficients are shrunk even when truly nonzero); unstable under high predictor correlation (arbitrarily picks one of a correlated group and drops the rest); can select at most $n$ variables in the $p > n$ regime. These two failure modes motivate elastic net.

**Elastic Net.** Zou & Hastie (2005). A convex combination of the two penalties. At $\alpha = 1$ it is lasso; at $\alpha = 0$ it is ridge. The $\ell_2$ term makes the effective Gram matrix $X^\top X + \lambda(1-\alpha) I$ well-conditioned (fixing lasso's instability under correlation) while the $\ell_1$ term preserves sparsity. **Grouping effect:** coefficients of two predictors with correlation $\rho$ differ by $O(\sqrt{1 - \rho})$, so tightly correlated predictors enter or leave the model together instead of being arbitrarily picked between. In the $p > n$ regime, elastic net can select more than $n$ variables, unlike lasso. **Equivalence:** elastic net on $(X, y)$ rewrites as lasso on an augmented design $\tilde X = \binom{X}{\sqrt{\lambda(1-\alpha)}\,I}$, $\tilde y = \binom{y}{0}$, so any lasso solver handles it. **Tuning:** usually $\alpha$ on a coarse grid (e.g. 0.1, 0.5, 0.9, 1.0) × $\lambda$ on a fine regularization path, chosen by cross-validation. `glmnet`'s parametrization matches the formula above exactly.

**When to prefer which.** Ridge: many small effects, no reason to expect sparsity, ill-conditioning is the main problem. Lasso: a truly sparse underlying signal with uncorrelated or well-conditioned predictors. Elastic net: sparse-ish signal with correlated predictors, or $p \gg n$ where lasso's $n$-variable cap bites.

**Unified spectral / filter view.** All three are SVD filters: ridge filter $\sigma_i/(\sigma_i^2 + \lambda)$ (smooth), PCR filter $\mathbb{1}[i \leq k]/\sigma_i$ (hard truncation), lasso / elastic net filter is coordinate-system-dependent and does not admit a simple $\sigma_i$-only expression — the $\ell_1$ penalty couples the SVD basis to the standard basis, which is exactly what makes it select variables in the original coordinates rather than in principal directions.

**Video:** [Ridge, Lasso, and Elastic Net — visual explainer](https://youtu.be/CNPh2bG2QMQ).

## Principal Component Regression (PCR)

A regression method that performs OLS after projecting the (centered) design matrix $X \in \mathbb{R}^{n \times p}$ onto its top $k$ principal components. Given the SVD $X = U\Sigma V^\top$, form derived covariates $W_k = X V_k$ using the top-$k$ right singular vectors, solve $\hat\gamma_k = \arg\min_\gamma \|y - W_k \gamma\|^2$ by OLS, and map back: $\hat\beta_k = V_k \hat\gamma_k = \sum_{i=1}^{k} \frac{u_i^\top y}{\sigma_i} v_i$. When $k = p$ (and $X$ has full column rank), PCR reduces to OLS. For $k < p$ it is a shrinkage estimator: variance strictly decreases, $\text{Var}(\hat\beta_{\mathrm{ols}}) - \text{Var}(\hat\beta_k) \succeq 0$, at the cost of bias unless the true $\beta$ lies in $\text{span}(V_k)$. **Relation to SVD filtering / ridge:** PCR corresponds to the hard-threshold filter $g(\sigma_i) = \sigma_i^{-1} \cdot \mathbb{1}[i \leq k]$, whereas ridge uses the smooth filter $g(\sigma_i) = \sigma_i / (\sigma_i^2 + \lambda)$ — ridge shrinks every direction continuously while PCR either keeps or kills it. **Motivation:** multicollinearity inflates OLS variance in directions of small $\sigma_i$; discarding those directions stabilizes the estimate. **Critique:** component selection is *unsupervised* — it depends only on $X$'s variance structure, so directions with small $\sigma_i$ that happen to be highly predictive of $y$ are thrown away. Partial Least Squares (PLS) addresses this by choosing directions that maximize covariance with $y$, and supervised PCR (Bair et al., 2006) first screens covariates by marginal correlation with $y$ before applying PCR.

## Partial Least Squares Regression (PLS)

A regression method that, like PCR, projects the design matrix $X \in \mathbb{R}^{n \times p}$ onto a low-dimensional subspace before fitting — but chooses that subspace *supervised* by the response $y$. Where PCR's $k$-th direction $v_k$ maximizes $\mathrm{Var}(Xv)$ subject to orthogonality with earlier directions, PLS's $k$-th direction $w_k$ maximizes the squared covariance $\mathrm{Cov}(Xw, y)^2 = (w^\top X^\top y)^2$ subject to $\|w\| = 1$ and orthogonality to earlier score vectors. This fixes PCR's main weakness: a direction with tiny $\sigma_i$ but strong correlation with $y$ will be picked up by PLS and discarded by PCR. **Algorithms:** *NIPALS* extracts one component at a time by alternating between estimating a weight vector $w \propto X^\top y$, forming scores $t = Xw$, regressing $y$ on $t$, then deflating $X \leftarrow X - t p^\top$ with $p = X^\top t / \|t\|^2$ and deflating $y$ analogously; *SIMPLS* (de Jong, 1993) computes all components directly from the original (undeflated) matrices with orthonormal scores, giving identical predictions more efficiently. **Relationships:** with one component PLS reduces to a rescaled univariate regression on $X^\top y$; with $k = \mathrm{rank}(X)$ components PLS recovers OLS; it can be viewed as a compromise between OLS, PCR, and canonical correlation analysis (CCA maximizes correlation rather than covariance, so it ignores variance in $X$). **Uses:** chemometrics (spectroscopy, where $p \gg n$ and predictors are highly collinear), bioinformatics (gene expression vs. phenotype), neuroimaging, and sensometrics — broadly, ill-conditioned high-dimensional regression where the signal is thought to lie in directions that are neither high-variance in $X$ alone nor low-dimensional in $y$ alone but in the covariance between them.

## SVD Filtering

Given $A = U \Sigma V^\top$, replace each singular value $\sigma_i$ by $g(\sigma_i)$ for some filter function $g : \mathbb{R}_+ \to \mathbb{R}_+$ (or more generally $G : \mathbb{R}_+^k \to \mathbb{R}_+^k$ acting on the entire singular value vector), producing a modified matrix $\tilde{A} = U\, g(\Sigma)\, V^\top$. Solving $\min \|Ax - b\|$ through the filtered pseudo-inverse $\tilde{A}^\dagger$ yields implicit regularization — the choice of $g$ determines which regularizer. For example, $g(\sigma) = \sigma / (\sigma^2 + \lambda)$ recovers the Tikhonov-regularized solution to $\min \|Ax - b\|^2 + \lambda \|x\|^2$; more generally, $g(\sigma) = \sigma / (\sigma^2 + \lambda \sigma_\Gamma^2)$ where $\sigma_\Gamma$ are the singular values of a penalty matrix $\Gamma$ recovers the general Tikhonov solution $\min \|Ax - b\|^2 + \lambda \|\Gamma x\|^2$. Setting $g(\sigma) = 1/\sigma$ for the top $k$ values and $0$ otherwise gives truncated SVD. The framework unifies many classical regularization methods as different spectral filters on the same decomposition.

## Gaussian Mean Width

For a set $K \subseteq \mathbb{R}^n$, the **Gaussian mean width** is
$$w(K) = \mathbb{E}_{g \sim \mathcal{N}(0, I_n)}\!\left[\sup_{x \in K} \langle g, x \rangle\right],$$
where $g$ is a standard Gaussian vector. It measures the "size" of $K$ as seen from a random direction drawn from the Gaussian measure — the expected value of the support function $h_K(g) = \sup_{x \in K} \langle g, x \rangle$. For a symmetric set ($K = -K$) the definition is often written with a factor of $2$: $w(K) = \mathbb{E}[\sup_{x \in K} \langle g, x \rangle - \inf_{x \in K} \langle g, x \rangle]$. **Canonical examples.** The Euclidean ball $B_2^n$ has $w(B_2^n) = \mathbb{E}[\|g\|_2] \approx \sqrt{n}$; the $\ell^1$ ball $B_1^n$ (vertices $\pm e_i$) has $w(B_1^n) = \mathbb{E}[\|g\|_\infty] \approx \sqrt{2 \log n}$; a $k$-sparse set has $w \approx \sqrt{k \log(n/k)}$. **Why it matters.** The Gaussian mean width controls several high-dimensional phenomena. (i) *Compressed sensing / dimension reduction (Gordon's theorem):* if $m \gtrsim w(K)^2 / \delta^2$, a random Gaussian measurement matrix $\Phi \in \mathbb{R}^{m \times n}$ preserves the geometry of $K$ with distortion $\delta$ — the effective "statistical dimension" of the set is $w(K)^2$. (ii) *Covering numbers (Sudakov's inequality):* $\log N(K, \varepsilon B_2^n) \lesssim w(K)^2/\varepsilon^2$, bounding how many $\varepsilon$-balls are needed to cover $K$. The dual (Dudley's entropy integral) runs the other way: $w(K) \lesssim \int_0^\infty \sqrt{\log N(K, \varepsilon B_2^n)}\, d\varepsilon$. (iii) *Statistical learning:* the Rademacher complexity of a hypothesis class is controlled by (and often proportional to) the Gaussian mean width of the class via Gaussian–Rademacher comparison. **Relation to other widths.** The classical mean width $\bar{w}(K) = \int_{S^{n-1}} h_K(u)\, d\sigma(u)$ (uniform average over the sphere) and the Gaussian mean width agree up to a $\sqrt{n}$ factor: $w(K) = \sqrt{n/2\pi}\,\bar{w}(K)$ for origin-symmetric $K$, by rotational invariance and the surface-area formula. **Subadditivity and dilation:** $w(K_1 + K_2) = w(K_1) + w(K_2)$ (since $h_{K_1+K_2} = h_{K_1} + h_{K_2}$) and $w(\lambda K) = |\lambda| w(K)$; for a single point $w(\{p\}) = \mathbb{E}[\langle g, p \rangle] = 0$ since $\mathbb{E}[g] = 0$, so $w$ measures spread, not location.

## Mutual Coherence

For a dictionary $D \in \mathbb{R}^{d \times m}$ (or $\mathbb{C}^{d \times m}$) with unit-norm columns $a_1, \dots, a_m$, the **mutual coherence** is
$$\mu(D) = \max_{1 \le i \ne j \le m} |a_i^* a_j|,$$
the largest absolute inner product between any two distinct columns. It measures how "similar" the most correlated pair of atoms in the dictionary is — $\mu = 0$ requires orthogonality (only possible when $m \le d$), while $\mu = 1$ means two atoms are identical. **Welch bound.** Coherence cannot be made arbitrarily small for overcomplete dictionaries ($m > d$):
$$\mu(D) \ge \sqrt{\frac{m - d}{d(m-1)}},$$
a lower bound established by Welch (1974); the equality case is achieved by equiangular tight frames (ETFs). **Role in sparse recovery.** Coherence controls the difficulty of recovering a sparse signal $y \approx Dx$ from measurements. Key results: (i) *Uniqueness:* if a solution $x$ satisfies $\|x\|_0 < \tfrac{1}{2}(1 + 1/\mu)$, it is the unique sparsest representation of $y = Dx$. (ii) *OMP guarantee:* OMP recovers any $s$-sparse solution exactly in $s$ steps if $\mu < 1/(2s - 1)$. (iii) *Basis pursuit ($\ell_1$):* exact recovery is guaranteed under similar coherence-based sparsity conditions. These bounds are often pessimistic compared to RIP-based guarantees (which apply to random dictionaries), but coherence is deterministic and computable — making it the practical metric for dictionary design and analysis. **Relation to spark.** The spark of $D$ (smallest number of linearly dependent columns) satisfies $\operatorname{spark}(D) \ge 1 + 1/\mu$, so the coherence bound on uniqueness is a lower bound on the spark-based uniqueness threshold. **History.** Introduced by Donoho and Huo (2001) for unions of two orthobases; generalized by Donoho and Elad (2003) to arbitrary overcomplete dictionaries.

## Babel Function

A generalization of mutual coherence introduced by Joel Tropp (2004) that measures the maximum total correlation between one fixed atom and any group of $p$ other atoms in a dictionary. For unit-norm columns $a_1, \dots, a_m$ of $D$:
$$\mu_1(p) = \max_{|\Lambda| = p}\; \max_{j \notin \Lambda}\; \sum_{i \in \Lambda} |a_i^* a_j|.$$
When $p = 1$, $\mu_1(1) = \mu(D)$ — the Babel function reduces to mutual coherence. For larger $p$ it captures cumulative interference: how much a single atom can "overlap" with an entire support set of size $p$, not just its closest neighbor. **Why it matters.** Mutual coherence-based guarantees are often too conservative because they only penalize the single worst pairwise correlation; real recovery depends on the aggregate coherence of the support. The Babel function tightens this: Tropp's **Exact Recovery Condition (ERC)** states that OMP recovers a signal supported on $\Lambda$ if $\mu_1(|\Lambda|) < 1$ — a strictly weaker (easier to satisfy) requirement than the pairwise coherence condition $\mu < 1/(2|\Lambda| - 1)$. More precisely, the ERC $\mu_1(|\Lambda|) + \mu_1(|\Lambda| - 1) < 1$ is sufficient for both OMP and basis pursuit to recover the support exactly. **Interpretation.** Whereas mutual coherence describes the worst-case atom–atom similarity, the Babel function describes the worst-case atom–group similarity, making it the natural tool for analyzing greedy pursuit algorithms that build the support incrementally. It interpolates between mutual coherence ($p=1$) and the total coherence structure of the full dictionary ($p = m-1$).

## Gall's Law

"A complex system that works has evolved from a simple system that worked. A complex system built from scratch won't work." — John Gall, *Systemantics* (1975).

The law is an empirical observation about system design: working complexity is always grown, never installed. Attempting to engineer a large, intricate system from first principles produces something that fails in ways too entangled to debug — because the interactions between components at scale are only discovered through use, not through upfront specification. The corollary is that the correct approach is to build the simplest possible system that does *something useful*, let it run in the real world, then evolve it incrementally. Each increment can be verified against a working baseline, and failures remain local enough to diagnose. **Examples.** The World Wide Web grew from a simple hypertext proposal at CERN into a global infrastructure — it worked at each stage along the way. CORBA was designed as a universal distributed-object system all at once; it notoriously failed to work reliably at any stage. Unix began as a one-page thought experiment for a single machine; TCP/IP began as a protocol for a handful of nodes. **Software implications.** Gall's Law is the systemic argument for iterative development, MVPs, and strangler-fig migrations (replace a legacy monolith by growing a new system around it rather than rewriting it). It also explains why ambitious rewrites-from-scratch fail so often: the old system, however ugly, embeds years of hard-won knowledge about edge cases; the new system starts with none of it. **Caveats.** The law is descriptive, not a proof — there are counterexamples (some systems were designed top-down and work), but the failure mode it describes is common enough to warrant a strong prior toward incremental design.

## Natural Exponential Family (NEF)

The special case of an exponential family where the natural parameter and the natural sufficient statistic are both just the data itself (the identity map), rather than some transformation of it. A univariate NEF has density (or mass function)
$$f_X(x \mid \theta) = h(x)\, \exp\bigl(\theta x - A(\theta)\bigr),$$
with $h$ a base measure and $A(\theta)$ the **cumulant function** (log-partition function), $A(\theta) = \log \int h(x) e^{\theta x}\, dx$; the $p$-dimensional version replaces $\theta x$ with $\boldsymbol{\theta}^\top \mathbf{x}$. Because $\theta$ couples linearly to $x$ itself, the moment generating function collapses to a shift of $A$: $M_X(t) = \exp(A(\theta + t) - A(\theta))$, so the cumulant generating function is $K_X(t) = A(\theta+t) - A(\theta)$, and differentiating at $t=0$ gives $\mathbb{E}[\mathbf{X}] = \nabla A(\theta)$, $\mathrm{Cov}(\mathbf{X}) = \nabla\nabla^\top A(\theta)$ — mean and covariance read straight off the derivatives of $A$.

**Variance function.** Since $A$ is strictly convex on the natural parameter space, $\mu(\theta) = \nabla A(\theta)$ is invertible, letting one reparameterize by the mean $\mu$ instead of $\theta$ and write the variance as a function of the mean alone, $\mathrm{Var}(X) = V(\mu)$. This **mean–variance relationship** $V(\mu)$ is a complete invariant of the family (up to affine reparameterization of $x$) — it alone pins down the distribution, which is why NEFs are so convenient for GLM-style modeling: choosing a variance function *is* choosing a distributional family.

**Morris' classification (NEF-QVF).** Carl Morris (1982) classified every NEF whose variance function is at most quadratic in the mean, $V(\mu) = \nu_0 + \nu_1 \mu + \nu_2 \mu^2$. Exactly six such families exist: Normal ($V(\mu) = \sigma^2$, constant), Poisson ($V(\mu) = \mu$, linear), Gamma with fixed shape ($V(\mu) = \mu^2/r$), Binomial with fixed $n$ ($V(\mu) = \mu - \mu^2/n$), Negative Binomial with fixed $r$ ($V(\mu) = \mu + \mu^2/r$), and the Generalized Hyperbolic Secant distribution ($V(\mu) = \mu^2/n + n$). Bernoulli, exponential, and geometric arise as special cases of these. The inverse Gaussian distribution is also a NEF but with a *cubic* variance function, so it falls outside the QVF classification.

**Closure under convolution.** NEFs are closed under convolution: if $X_1, \dots, X_n$ are i.i.d. draws from a NEF, their sum stays within the same family (typically a different member of it, indexed differently) — a direct consequence of $A(\theta)$ additivity under independence. Combined with the variance-function characterization, this is the structural fact underlying dispersion-family constructions in GLM theory (e.g. Tweedie models interpolate/extrapolate along variance-function exponents $V(\mu) = \mu^p$).

## Equifinality

In an open system, a given end state can be reached from many different initial conditions and by many different paths ([Wikipedia](https://en.wikipedia.org/wiki/Equifinality)). The term comes from the developmental biologist Hans Driesch and was made a general principle by Ludwig von Bertalanffy in general systems theory; William T. Powers later carried it into perceptual control theory. The contrast is with closed systems, where the final state is fixed by the initial conditions and the dynamics, so tracing effect back to cause is well posed. Open systems — organisms, societies, economies, most things worth modeling — offer no such guarantee: the same outcome may be produced by unrelated histories.

The methodological bite is that observing an outcome underdetermines its cause, so explanation cannot proceed by elimination alone. **Developmental psychopathology.** Childhood depression can follow from parental divorce, abuse, or a parent's substance use; no single pathway is necessary. The companion term *multifinality* names the converse, where a shared starting condition fans out into different outcomes, and the pair together frame why risk factors are neither necessary nor sufficient. **Archaeology.** Agriculture, metallurgy, and writing appear independently in unconnected cultures along different trajectories, which blocks the inference from a shared artifact to a shared cause or contact. **Organizations.** Firms can reach comparable competitive positions through substantially different competencies, so benchmarking a rival's practices need not transfer the advantage. **Environmental modeling.** Keith Beven's GLUE (Generalized Likelihood Uncertainty Estimation) is built on the observation that many distinct parameter sets fit hydrological data about equally well; the distinction drawn there is between *process* equifinality in the real system and *model* equifinality among the conceptual ones, the latter being a statement about identifiability rather than about the world.

For inverse problems this is the non-uniqueness story told in systems language: a forward map that is not injective admits a set of preimages, and what the data support is that whole set rather than a point in it. Reporting a single fitted parameter vector, or a single narrative cause, is then a choice made by the regularizer or the prior, not a fact recovered from the evidence.

## Grötschel–Lovász–Schrijver Theorem (Equivalence of Separation and Optimization)

For a convex set $K \subseteq \mathbb{R}^n$ you can be given access in two ways. An **optimization oracle** takes $c \in \mathbb{Q}^n$ and returns a point of $K$ maximizing $c^\top x$. A **separation oracle** takes $y \in \mathbb{Q}^n$ and either says $y \in K$ or returns a hyperplane $a^\top x \leq b$ that holds on $K$ but fails at $y$. **Theorem (Grötschel, Lovász, Schrijver, 1981):** for a well-described polyhedron (one whose facets have encoding length at most $\varphi$), optimizing over $P$ is solvable in polynomial time if and only if separating from $P$ is. More precisely, each problem reduces to the other in oracle-polynomial time, polynomial in $n$, $\varphi$ and the input size. A version for general convex bodies uses the *weak* (approximate, $\varepsilon$-tolerant) problems and needs bounds $0 < r \leq R$ with $B(a_0, r) \subseteq K \subseteq B(0, R)$. **Why it holds.** *Separation $\Rightarrow$ optimization* goes through the **ellipsoid method** (Shor, Yudin–Nemirovski, Khachiyan 1979). Bisect on the objective value. For each guess $t$, decide whether $P \cap \{c^\top x \geq t\}$ is empty: keep an ellipsoid containing that set, query the oracle at its center, and replace it with the smallest ellipsoid containing the half returned by the cut. Each step shrinks the volume by a factor $e^{-1/(2(n+1))}$, so after polynomially many steps the set is found nonempty or certified empty. Facet complexity bounds how small a nonempty polytope's volume can be and lets you round to an exact vertex. The method never sees the constraint list, only the cuts. *Optimization $\Rightarrow$ separation* uses **polarity**: with $0$ in the interior, $y \notin P$ exactly when some $c \in P^\circ$ has $c^\top y > 1$. Separating from $P$ is then optimizing over the polar $P^\circ$, and an optimization oracle for $P$ is a separation oracle for $P^\circ$. Running the first direction on $P^\circ$ closes the loop. **Why it matters.** The number of constraints stops mattering. Only the complexity of finding a violated one counts. Some results that follow: polynomial-time algorithms over the **perfect matching polytope** (exponentially many odd-set constraints, separated by Padberg–Rao minimum odd cuts), maximum-weight stable sets and colorings in **perfect graphs** (via the Lovász theta function, an SDP), the first polynomial-time **submodular function minimization**, and the converse direction, an NP-hardness transfer: if optimizing over a polytope is NP-hard, so is separating from it. The theorem is about complexity classification, not practice. The ellipsoid method is too slow to use, and combinatorial algorithms were later found for most of these problems. **Further reading:** M. Grötschel, L. Lovász, A. Schrijver, "The ellipsoid method and its consequences in combinatorial optimization," *Combinatorica* 1(2):169–197, 1981; and the book *Geometric Algorithms and Combinatorial Optimization* (Springer, 1988).

## Price Elasticity of Demand

The percentage change in quantity demanded per percentage change in price:

$$
\varepsilon = \frac{\partial Q}{\partial P}\cdot\frac{P}{Q} = \frac{d\ln Q}{d\ln P}.
$$

It is unit-free, so it compares across goods and currencies. For ordinary goods $\varepsilon < 0$ (higher price, lower demand), and it is often quoted as the magnitude $|\varepsilon|$. Demand is **elastic** if $|\varepsilon| > 1$, **inelastic** if $|\varepsilon| < 1$, **unit elastic** if $|\varepsilon| = 1$, and in the limits **perfectly inelastic** ($\varepsilon = 0$) or **perfectly elastic** ($|\varepsilon| \to \infty$). Exceptions with $\varepsilon > 0$ are Giffen goods (an inferior staple whose price rise makes consumers too poor to afford substitutes) and Veblen goods (luxuries valued because they are expensive).

**Revenue.** With revenue $R = PQ$,

$$
\frac{dR}{dP} = Q + P\frac{dQ}{dP} = Q\,(1 + \varepsilon).
$$

So raising the price raises revenue when demand is inelastic ($-1 < \varepsilon < 0$), lowers it when demand is elastic ($\varepsilon < -1$), and leaves it unchanged at unit elasticity. A revenue-maximizing seller with no costs prices where $\varepsilon = -1$, and a monopolist always operates on the elastic part of the demand curve (Lerner index $(P - MC)/P = 1/|\varepsilon|$).

**Measurement.** The **constant-elasticity** demand curve $Q = A P^{\varepsilon}$ is a straight line in log-log coordinates, $\ln Q = \ln A + \varepsilon \ln P$, so $\varepsilon$ is the slope of a log-log regression. Between two observed points, the **arc (midpoint) elasticity** $\dfrac{\Delta Q/\bar Q}{\Delta P/\bar P}$ (with $\bar Q, \bar P$ the averages) gives the same answer whichever direction the price moves. On a linear demand curve, elasticity varies along the curve.

**What makes demand elastic.** Close substitutes, the good being a luxury rather than a necessity, a large share of the budget, a narrowly defined market (one brand vs. all food), and a longer time horizon (people adjust habits and equipment over time, so long-run elasticity usually exceeds short-run). Gasoline, for example, is quite inelastic in the short run but noticeably more elastic over years.

**Related.** *Income elasticity* ($d\ln Q/d\ln I$) separates normal from inferior goods, and *cross-price elasticity* ($d\ln Q_i/d\ln P_j$) separates substitutes (positive) from complements (negative). Elasticity of demand for an energy service is what decides whether efficiency gains backfire; see the **Jevons Paradox** entry in Phenomena.

*Source: [Wikipedia: Price elasticity of demand](https://en.wikipedia.org/wiki/Price_elasticity_of_demand)*

## Imaginary Time

**Tags:** physics, quantum-mechanics, statistical-mechanics, quantum-field-theory

Replace real time $t$ with $t = -i\tau$ for a real $\tau$. This is the **Wick rotation**. It is a formal change of variables, not a claim that time is imaginary, and it turns several hard oscillatory problems into easier decaying ones.

- *Geometry:* the Minkowski interval $-c^2 dt^2 + d\mathbf{x}^2$ becomes the Euclidean $c^2 d\tau^2 + d\mathbf{x}^2$, so spacetime of signature $(3,1)$ becomes Euclidean $\mathbb{R}^4$.
- *Dynamics:* Schrödinger evolution $e^{-iHt/\hbar}$ becomes $e^{-H\tau/\hbar}$, a diffusion-like semigroup. In a path integral, the oscillating weight $e^{iS/\hbar}$ becomes the damped weight $e^{-S_E/\hbar}$, with $S_E$ the Euclidean action. Quantum field theory then looks like statistical mechanics, and Monte Carlo sampling becomes possible.
- *Temperature:* the partition function $Z = \mathrm{Tr}\, e^{-\beta H}$ is imaginary-time evolution over $\tau = \beta\hbar$ with the trace closing the path into a loop. So thermal equilibrium at temperature $T$ is a theory on a circle of circumference $\hbar/(k_B T)$, periodic for bosons and antiperiodic for fermions. The allowed frequencies are the **Matsubara frequencies**.
- *Ground states:* for large $\tau$, $e^{-H\tau}|\psi\rangle$ is dominated by the lowest-energy eigenstate that overlaps $|\psi\rangle$. This is how imaginary-time evolution finds ground states in quantum Monte Carlo and in tensor network methods (see **Matrix Product State (MPS)**).
- *Gravity:* requiring the Wick-rotated Schwarzschild metric to be smooth at the horizon forces imaginary time to be periodic, and the period gives the Hawking temperature (Gibbons and Hawking, 1977). The Hartle–Hawking no-boundary proposal uses the same Euclidean continuation for the early universe.

When the rotation can be undone is a theorem, not an assumption: the Osterwalder–Schrader axioms give conditions (notably reflection positivity) under which a Euclidean field theory corresponds to a genuine relativistic quantum theory.

*Source: [Wikipedia: Imaginary time](https://en.wikipedia.org/wiki/Imaginary_time)*

## Multiple Time Dimensions

**Tags:** physics, relativity, spacetime, speculative-physics

Spacetimes with more than one timelike direction, that is, metrics of signature $(p, q)$ with $q \ge 2$ minus signs. Ordinary spacetime is $(3,1)$. These are speculative as descriptions of the physical world, but they are well-defined mathematical objects, and some appear as tools.

**Why one time seems special.** With two or more times, the field equations become *ultrahyperbolic* rather than hyperbolic. For a hyperbolic equation such as the wave equation, data on a spacelike slice determines the future stably. For ultrahyperbolic equations the initial value problem is generally ill-posed: solutions need not exist or depend continuously on the data, unless the data satisfy extra nonlocal constraints. Tegmark (1997) used this to argue that observers able to predict anything need exactly one time dimension. Other problems include closed timelike curves arising easily, and particles that could decay into states that are stable with one time.

**Where extra times appear.**

- *Embedding space for conformal symmetry:* the conformal group of 4D Minkowski space is $SO(4,2)$, which acts linearly on $\mathbb{R}^{4,2}$, a space with two times. Physical spacetime is recovered as a projective null cone inside it (Dirac, 1936). This is now a standard calculational tool in conformal field theory.
- *Two-time physics (Bars):* a $(d,2)$ formulation with an extra gauge symmetry that removes the second time, so that different gauge choices give different familiar $(d-1,1)$ systems.
- *F-theory (Vafa, 1996):* a 12-dimensional description of type IIB string theory, often written with signature $(10, 2)$, where the extra two dimensions are mostly bookkeeping for the string coupling.

The **Wick rotation** of **Imaginary Time** goes the other way, changing $(3,1)$ to $(4,0)$ with no time at all. Both show that the number of time directions is a choice of signature, and that the physics depends heavily on it.

*Source: [Wikipedia: Multiple time dimensions](https://en.wikipedia.org/wiki/Multiple_time_dimensions)*

## Nash Embedding Theorems

**Tags:** differential-geometry, riemannian-geometry, isometric-embeddings, nonlinear-pdes

Every smooth Riemannian manifold $(M,g)$ admits a smooth **isometric embedding** into some finite-dimensional Euclidean space. Intrinsic geometry can therefore be realized as the geometry induced on a submanifold of $\mathbb{R}^N$. An embedding $f$ is isometric when

$$
g_p(u,v) = \langle df_p(u),df_p(v)\rangle_{\mathbb{R}^N},
\qquad\text{equivalently}\qquad
g_{ij} = \sum_{\alpha=1}^{N}\partial_i f^\alpha\,\partial_j f^\alpha.
$$

This preserves lengths of curves and hence intrinsic distances measured along the embedded manifold; ambient straight-line distances can be shorter.

**Two different regularity regimes.** The **Nash–Kuiper theorem** ($C^1$, Nash 1954; Kuiper 1955) says a smooth strictly short embedding into $\mathbb{R}^N$, with $N\geq\dim M+1$, can be approximated uniformly by $C^1$ isometric embeddings. “Short” means it contracts every nonzero tangent vector. Fine corrugations supply the missing metric: even a round sphere admits a $C^1$ isometric embedding inside an arbitrarily small ball. Such flexibility need not survive higher regularity.

**Nash's smooth theorem** (1956) allows sufficiently many ambient dimensions to obtain smooth embeddings. Its proof introduced smoothing into Newton iteration to overcome loss of derivatives, motivating the later **Nash–Moser theorem**. The embedding theorem realizes a metric geometrically; Nash–Moser supplies a broader analytic method for solving nonlinear equations.

*Source: [Wikipedia: Nash embedding theorems](https://en.wikipedia.org/wiki/Nash_embedding_theorems)*

## Convolution of Set Functions (Subset, OR, XOR)

**Subset convolution** generalizes discrete convolution by replacing integer addition with disjoint union of sets. For set functions $f,g:2^N\to\mathbb R$,

$$
(f*g)(S)=\sum_{A\sqcup B=S}f(A)g(B)
=\sum_{A\subseteq S}f(A)g(S\setminus A).
$$

More generally, set operations induce different convolutions: disjoint union (subset convolution), union (OR convolution), and symmetric difference (XOR convolution). These connect naturally to **incidence algebras, Möbius inversion, zeta transforms, and Fourier analysis on the Boolean cube**. In particular, the zeta transform converts union convolution into pointwise multiplication, while ranked Möbius transforms enable fast subset convolution.

**References**

- [Lurie — Math 155, Lecture 6](https://people.math.harvard.edu/~lurie/155notes/lecture6.pdf): Combinatorial species and disjoint-set decompositions.
- [Stanley — *Enumerative Combinatorics*, Vol. 1, §§3.6–3.7](https://math.mit.edu/~rstan/ec/ec1toc.html): Incidence algebras and Möbius inversion.
- [Tutorial — Zeta Transform, Möbius Transform, and Subset Convolution](https://codeforces.com/blog/entry/72488): Algorithmic exposition.
- [Björklund et al. — *Fourier Meets Möbius: Fast Subset Convolution*](https://arxiv.org/abs/cs/0611101): $O(n^2 2^n)$ algorithm.

**Keywords:** Set functions, subset convolution, Boolean lattice, incidence algebra, Möbius inversion, zeta transform, combinatorial species, Walsh–Hadamard transform.

## Cooperative Coevolution

An **evolutionary computation** method that decomposes a solution into components and evolves a separate subpopulation for each component. Each individual represents a partial solution; its fitness is evaluated by combining it with representatives from the other subpopulations and scoring the resulting complete solution. Selection and variation occur within each subpopulation, while evaluation couples their progress.

**Example.** To optimize $f(x_1,x_2,x_3)$, maintain one population of candidate values for each coordinate. A candidate $u$ in the first population can be scored as $f(u,r_2,r_3)$, where $r_2,r_3$ are representatives of the other populations. A common choice is their current best individuals. As those collaborators change, so can the fitness of $u$; the components must adapt together.

Introduced by **Potter and De Jong (1994)**, the approach has been used for large-scale function optimization and neural-network training. The central design choices are how to decompose the solution and which collaborators to use during evaluation.

*Source: [Wikipedia: Cooperative coevolution](https://en.wikipedia.org/wiki/Cooperative_coevolution)*

## Ridge Function

A multivariate function that depends on its input through a single scalar projection:

$$
f(x)=g(a^\top x+b),\qquad x\in\mathbb{R}^d,
$$

where $g:\mathbb{R}\to\mathbb{R}$ is the **profile function**, $a\in\mathbb{R}^d$ is a direction vector, and $b\in\mathbb{R}$ is a shift. For nonzero $a$, the function is constant on every hyperplane $a^\top x=c$: if $a^\top v=0$, then $f(x+v)=f(x)$. Its variation is therefore one-dimensional even when the input space is high-dimensional.

**Example.** $f(x_1,x_2)=\exp(-(x_1+x_2)^2)$ has a Gaussian profile along the direction $(1,1)$ and stays constant along lines $x_1+x_2=c$, forming a ridge along $x_1+x_2=0$.

Ridge functions appear in **projection pursuit** and **neural networks**: a neuron $\sigma(w^\top x+b)$ is a ridge function, and a shallow network with a linear output combines such functions with different directions and shifts.

*Source: [Wikipedia: Ridge function](https://en.wikipedia.org/wiki/Ridge_function)*

## Kolmogorov n-Width

The smallest worst-case error achievable by approximating a set with a single linear subspace of dimension at most $n$. For a nonempty bounded set $K$ in a normed space $X$,

$$
d_n(K;X)=\inf_{\substack{V\subseteq X\text{ linear}\\\dim V\leq n}}
\sup_{x\in K}\inf_{v\in V}\|x-v\|_X.
$$

Choose one subspace $V$ for the entire set, approximate each $x$ by its closest point in $V$, measure the worst error, then optimize over subspaces. Small $d_n$ means that $K$ lies close to an $n$-dimensional linear space. The widths cannot increase with $n$, and depend on the ambient norm.

**Example.** For the filled ellipse $K=\{(a u,b v):u^2+v^2\leq1\}$ with $a\geq b>0$, Euclidean distance gives $d_1(K;\mathbb{R}^2)=b$: the major-axis line is optimal, and the minor semiaxis is its worst approximation error. Allowing two dimensions gives $d_2=0$.

Kolmogorov widths quantify the limits of approximation by fixed linear subspaces, including reduced-basis models. They measure a worst-case approximation error; **Gaussian Mean Width** instead measures spread through random linear projections.

*Source: [Yu. V. Malykhin — Widths and rigidity (2024), §2.1](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=9958&wshow=paper)*

## Kolmogorov–Nagumo Mean (Quasi-Arithmetic Mean)

A mean obtained by transforming values, taking their arithmetic average, and transforming back. For a continuous strictly monotone function $\varphi:I\to\mathbb{R}$ on an interval $I$,

$$
M_\varphi(x_1,\ldots,x_m)
=\varphi^{-1}\!\left(\frac{1}{m}\sum_{i=1}^{m}\varphi(x_i)\right),
\qquad x_i\in I.
$$

The weighted version replaces $1/m$ by weights $w_i\geq0$ with $\sum_i w_i=1$. The choice of transform determines the averaging rule: $\varphi(x)=x$ gives the **arithmetic mean**; $\varphi(x)=\log x$ gives the **geometric mean** for positive inputs; and $\varphi(x)=1/x$ gives the **harmonic mean** for positive inputs. More generally, $\varphi(x)=x^p$ gives the power mean of order $p\neq0$ on positive inputs.

For example, transforming $1$ and $9$ with $\log$, averaging, and exponentiating gives $3$, whereas their arithmetic mean is $5$. Replacing $\varphi$ by $a\varphi+b$ with $a\neq0$ leaves the mean unchanged. This is an averaging construction, distinct from both **Kolmogorov n-Width** and **Gaussian Mean Width**.

*Source: [Sbert, Poch, Chen & Elvira — Stochastic Order and Generalized Weighted Mean Invariance (2021), Definition 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8227010/)*

## Projection Pursuit

A method for finding informative low-dimensional projections of high-dimensional data by optimizing a **projection index**. For observations $x_1,\ldots,x_N\in\mathbb{R}^d$, a one-dimensional version searches for

$$
a^\star\in\operatorname*{arg\,max}_{\|a\|_2=1}
I(a^\top x_1,\ldots,a^\top x_N),
$$

where $I$ scores the projected data. The index defines what counts as interesting: variance yields the first principal-component direction, while indices measuring non-Gaussianity can reveal clusters, asymmetry, or other structure. Additional projections seek structure not captured by earlier ones.

**Example.** Two clusters may be separated along a low-variance direction while a perpendicular direction contains large Gaussian noise. PCA can favor the noise direction; an index sensitive to bimodality can favor the direction separating the clusters.

**Connection to ridge functions.** Projection pursuit regression fits an additive model

$$
\widehat f(x)=\beta_0+\sum_{j=1}^{m}g_j(a_j^\top x),
$$

learning both projection directions $a_j$ and univariate profiles $g_j$. Each summand is a **Ridge Function**. Exploratory projection pursuit searches for structure in the predictors; the regression version chooses projections and profiles to predict a response. Searching over directions generally requires nonconvex numerical optimization.

*Source: [Wikipedia: Projection pursuit](https://en.wikipedia.org/wiki/Projection_pursuit)*

## Projection Pursuit Regression

A supervised extension of **Projection Pursuit** that predicts a response using a sum of learned **Ridge Functions**:

$$
y_i=\beta_0+\sum_{j=1}^{m}g_j(a_j^\top x_i)+\varepsilon_i,
\qquad \|a_j\|_2=1.
$$

Both the directions $a_j$ and the smooth univariate functions $g_j$ are estimated from data, typically by minimizing squared prediction error. A common fitting procedure adds terms to explain residuals, alternating between smoothing along a projected coordinate and updating its direction. **Backfitting** revisits earlier terms using residuals from all the other terms. The number of terms and smoothing strength control model complexity.

**Example.** The response $y\approx(x_1+x_2)^2$ can be represented by one term with $a=(1,1)/\sqrt{2}$ and $g(t)=2t^2$. Expanding the square reveals an interaction $2x_1x_2$: although PPR is additive in projected coordinates, it can model interactions among the original variables.

PPR learns each profile separately; a conventional shallow neural network usually uses a prescribed activation function. Direction fitting is generally nonconvex, and interpreting several overlapping projections can be difficult.

*Source: [Wikipedia: Projection pursuit regression](https://en.wikipedia.org/wiki/Projection_pursuit_regression)*

## Targeted Projection Pursuit

An interactive form of **Projection Pursuit** in which a user specifies a desired low-dimensional view by moving points in a scatter plot. The method adjusts the projection to bring the displayed data closer to those target positions. The user's visual goal guides the search, rather than a fixed index such as variance or non-Gaussianity.

**Example.** In a plot of gene-expression samples colored by diagnostic class, a user can move groups apart to ask whether a projection of the measured features can separate them. The resulting projection shows how closely that arrangement can be achieved, while its feature weights help identify variables associated with the separation. An arbitrary target arrangement need not be achievable by a linear projection.

Used for exploratory visualization and feature selection. **Projection Pursuit Regression** learns projections to predict observed responses; targeted projection pursuit uses desired plot positions to steer visual exploration.

*Source: [Wikipedia: Targeted projection pursuit](https://en.wikipedia.org/wiki/Targeted_projection_pursuit)*
