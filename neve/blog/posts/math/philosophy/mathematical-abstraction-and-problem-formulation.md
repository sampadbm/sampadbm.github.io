---
title: On Mathematical Abstraction and Problem Formulation
date: 2026-11-29
authors: [sampad]
tags: [math, philosophy-of-math, abstraction, problem-solving, attention]
summary: A question about attention on graphs leads to reflections on mathematical abstraction, invariance, and the assumptions introduced by a problem's formulation.
---

## Motivation

I was recently thinking about whether attention mechanisms could be developed for mathematical objects beyond those ordinarily represented as sequences of vectors. Graphs were one of the first examples that came to mind.

In the familiar formulation of dot-product attention, queries and keys are vectors, and their compatibility is computed through an inner product. Graphs, however, do not naturally form a vector space. There is no canonical notion of adding arbitrary graphs or multiplying a graph by a scalar that gives the collection of graphs the usual vector space structure.

Of course, graphs can be represented using adjacency matrices, node embeddings, or other numerical objects. Graph attention networks already operate on graph-structured data through vector-valued node representations. But I was interested in whether attention could be formulated more intrinsically in terms of the structure of the objects themselves.

My initial question was whether one could define an analogue of an inner product between graphs.

Then I realized that I had implicitly carried an assumption from one mathematical formulation into a setting where it might not be necessary.

Why did I need an inner product in the first place?

I wanted a mechanism for determining relationships between objects and using those relationships to select or combine information. An inner product was one way of constructing a compatibility function, but there was no reason to regard it as a necessary component of the problem.

This led me to a different question: what mathematical structures generalize the properties of inner products, and which of those properties are actually relevant?

I began looking into positive-definite kernels, Riemannian metrics, bilinear pairings, Hilbert $C^*$-modules, and enriched categories. These constructions preserve, modify, or replace different aspects of inner-product structure. They are not all generalizations in the same formal sense.

But the mathematical constructions were not the most interesting part of the investigation. What interested me more was the change in how I had approached the problem.

Initially, I was trying to extend an existing mathematical operation to a new collection of objects. When that became difficult, I began examining the assumptions that had led me to choose that operation.

This is an instance of what I think of as *meta-thinking in mathematics*: reasoning not only about the mathematical problem, but also about its formulation, the assumptions that enter that formulation, and the alternatives that become available when those assumptions are reconsidered.

## The problem and its formulation

A mathematical problem is rarely approached independently of some representation or framework.

We introduce variables, choose spaces, define operations, and translate the original question into a mathematical language. We then reason within that language.

But the translation itself involves choices.

Some assumptions come from the problem. Others come from the representation or technique we have selected. These are often difficult to distinguish because a familiar mathematical formulation can become almost inseparable from the problem it was designed to solve.

In my example, attention became associated with inner products because of a particular implementation. When I considered graphs, the absence of a natural inner product therefore appeared to be an obstacle.

But this was not necessarily an intrinsic obstruction. It arose partly because I had restricted my search to a particular mathematical construction.

There were two possible responses.

The first was to adapt the objects to the method: represent graphs as vectors and apply the existing attention mechanism.

The second was to reconsider the method: identify which mathematical properties were essential to attention and investigate constructions possessing those properties without necessarily preserving the original vector-space formulation.

Neither approach is inherently preferable. A suitable representation can expose important structure, while a more abstract formulation can sometimes obscure properties that matter for the application.

The distinction is whether we recognize the assumptions introduced by our choice of representation.

More precisely, *intrinsic* should not mean *representation-free*. Mathematical and computational constructions necessarily use representations. The relevant question is whether their properties depend on arbitrary choices in those representations.

For instance, two graphs that differ only by a relabeling of their vertices represent the same underlying unlabeled graph. A graph-level comparison intended to depend only on the graph structure should respect that equivalence.

This observation suggests that the relevant mathematical issue may be less about constructing an inner product and more about identifying which structural properties the desired operation should preserve.

## Pólya and the reformulation of problems

George Pólya discusses a related phenomenon in *How to Solve It* through what he calls the *inventor's paradox*: a more ambitious problem can sometimes be easier to solve than the original one.

One of his examples concerns a regular octahedron and a given line in space. The task is to construct a plane containing the line that bisects the volume of the octahedron.

Instead of reasoning directly about the geometry of a regular octahedron, consider the more general problem:

Given a centrally symmetric solid and a line, construct a plane containing the line that bisects the solid's volume.

Any plane through the center of symmetry divides the solid into two regions of equal volume. Therefore, a plane containing the given line and the center of symmetry solves the problem.

The general problem is easier because it isolates the property that matters: central symmetry. The particular geometry of the octahedron is largely irrelevant.

The important step was not the solution of the general problem, but recognizing which feature of the original object made the solution possible.

Pólya gives another example illustrating that the useful reformulation need not always involve greater generality.

Suppose we want to prove that

$$
1^3+2^3+\cdots+n^3
$$

is a perfect square for every positive integer $n$.

A stronger statement is

$$
\sum_{k=1}^{n}k^3
=
\left(\frac{n(n+1)}2\right)^2.
$$

The second statement specifies exactly which square the sum equals. It is logically stronger, yet easier to prove by induction because it provides an explicit expression that can be compared at consecutive values of $n$.

These examples illustrate two different transformations of a problem.

In the first, we remove unnecessary restrictions and identify a more general property.

In the second, we strengthen the statement by making its structure more explicit.

Both can make the problem more tractable.

This is worth distinguishing from a simplistic account of abstraction as continually removing assumptions.

Sometimes removing assumptions reveals the relevant structure. Sometimes introducing additional structure makes the problem easier to investigate.

The appropriate direction depends on the mathematical difficulty we are trying to understand.

In my attention example, asking about more general notions of comparison was useful because it separated properties that had been bundled together in the inner product.

But eventually I may need to proceed in the opposite direction, introducing more specific requirements until the proposed mechanism is sufficiently constrained to admit meaningful mathematical analysis.

## Klein and the choice of invariants

Felix Klein's Erlangen program provides a different perspective on abstraction.

Klein proposed organizing geometries through transformation groups and the properties preserved by those transformations.

In Euclidean geometry, distances and angles are preserved under isometries. Under general invertible affine transformations, these quantities need not be preserved, but collinearity and parallelism remain invariant.

Thus, the mathematical properties regarded as essential depend on the transformations under consideration.

More formally, if a group $G$ acts on a space $X$, we can investigate functions satisfying

$$
f(g\cdot x)=f(x),
\qquad g\in G.
$$

Changing the group changes which properties remain invariant.

This perspective is relevant to my original question.

Consider a graph represented by an adjacency matrix $A$. If $P$ is a permutation matrix, then

$$
A'=PAP^\top
$$

represents the same graph with relabeled vertices.

A graph-level function intended to depend only on the underlying graph structure should satisfy

$$
f(PAP^\top)=f(A).
$$

If a node-level function takes both an adjacency matrix $A$ and a node-feature matrix $X$, an appropriate requirement may instead be equivariance:

$$
F(PAP^\top,PX)=PF(A,X).
$$

These conditions describe how the function should behave under changes of representation.

They do not require us to abandon matrices or vectors. They specify which aspects of the resulting computation must be independent of the chosen vertex labeling.

Of course, invariance alone is insufficient to define a useful graph comparison. A constant function is invariant under every permutation but carries no information about the graph. Additional requirements are needed to determine which structural differences should be detected and which should be ignored.

This connects to [Mathematics and the Problem of Distinguishability](post.html?file=posts/math/philosophy/mathematics-and-distinguishability.md): which properties suffice to distinguish objects, and when does agreement on those properties imply structural equivalence?

This illustrates a further distinction: identifying invariants constrains a mathematical construction, but does not necessarily determine it.

Nevertheless, the question has changed considerably.

Instead of asking how to impose an inner product on graphs, I can ask which transformations a proposed compatibility function should respect, which distinctions it should preserve, and which properties should be independent of the representation.

Klein's approach does not directly answer these questions. It provides a mathematical viewpoint in which they arise naturally.

There is also a useful distinction between Pólya and Klein.

Pólya's examples concern the reformulation of a particular problem to expose the structure needed for its solution.

Klein's approach concerns how mathematical theories themselves can be organized according to the transformations and invariants they study.

Both involve examining what is essential, but at different levels.

## Abstraction is not a single hierarchy

I initially described my reasoning as moving one level higher in abstraction.

That captures part of the process, but it also suggests a hierarchy in which concrete objects occupy lower levels and more general mathematical structures occupy higher ones.

Mathematics certainly contains many relationships of this kind. But there is no unique direction in which a mathematical concept can be generalized.

Starting with an inner product, for example, we might relax positivity, change the scalar field, allow algebra-valued pairings, or abandon bilinearity while retaining some notion of compatibility.

These choices lead to different mathematical structures, often with different intended applications.

They need not be comparable in generality.

Moreover, generalization is only one way to change a mathematical formulation.

We can specialize a problem, strengthen a conjecture, introduce an auxiliary construction, identify an invariant, change coordinates, pass to equivalence classes, or decompose a complicated operation into simpler ones.

Some of these transformations remove assumptions. Others introduce additional structure. Still others change the mathematical language without clearly making the problem more general or more specific.

It may therefore be more useful to regard mathematical abstraction as the exploration of alternative formulations rather than movement along a single hierarchy.

The objective is not maximal generality.

A framework that admits too many possibilities may be mathematically elegant but offer little guidance about the specific problem under investigation. Conversely, a carefully chosen restriction may expose exactly the structure needed for a proof or construction.

The question is whether a formulation makes the relevant mathematical relationships easier to recognize and investigate.

## Returning to attention

When I returned to the original problem, I realized that I had initially focused on only one component of attention.

A conventional attention mechanism involves both compatibility scoring and aggregation.

We can describe the first operation through a function

$$
s:\mathcal Q\times\mathcal K\to\mathbb R,
$$

where $\mathcal Q$ and $\mathcal K$ are spaces of queries and keys.

The resulting scores may be normalized into weights

$$
\alpha_i(q)
=
\frac{\exp(s(q,k_i))}
{\sum_j\exp(s(q,k_j))}.
$$

The second operation combines values using those weights. In conventional attention,

$$
y(q)=\sum_i\alpha_i(q)v_i.
$$

The compatibility function need not be an inner product. Learned nonlinear compatibility functions were already used in attention mechanisms before the Transformer.

But the aggregation operation is a different matter.

A weighted sum presupposes an additive structure with scalar multiplication. If the values themselves are graphs, it is not immediately clear what the corresponding aggregation should be.

This suggests separating the two operations.

For values belonging to a space $\mathcal V$, we might investigate an aggregation map

$$
\mathcal A:
\Delta^{n-1}\times\mathcal V^n
\longrightarrow\mathcal W,
$$

where $\Delta^{n-1}$ is the probability simplex and $\mathcal W$ is the desired output space.

The conventional weighted sum is one possible realization.

But this formulation also exposes several questions that had been hidden in the original one.

First, what does it mean to apply attention to graphs? Are entire graphs the queries and keys? Are we aggregating information between nodes of a graph? Or do we want an operation that takes graphs as values and returns another graph?

These are different problems and need not share the same mathematical solution.

Second, the compatibility function and aggregation operation may depend on different structures. The keys could be graphs while the values remain vectors. In that case, only the compatibility operation needs to account for the graph structure.

Third, replacing the usual operations with arbitrary functions does not automatically produce a useful generalization of attention.

If almost any scoring-and-aggregation procedure qualifies, the abstraction may be too weak to characterize anything interesting.

We need to decide which properties are essential: perhaps permutation invariance or equivariance, query-dependent selection, sensitivity to relevant structural relationships, compositional behavior, stability, or computational tractability.

These are candidate requirements, not axioms that every attention mechanism must satisfy.

Determining which ones belong to the problem is itself part of the investigation.

The original question has therefore changed from finding an inner product between graphs to identifying a mathematical formulation of attention appropriate to structured objects.

That is a more difficult and less sharply defined question. But it is closer to the problem I initially wanted to study.

## On meta-thinking in mathematics

Reflecting on this investigation, I think the important change occurred when I stopped treating the original mathematical formulation as fixed.

Initially, I was reasoning within that formulation. Attention uses inner products; graphs do not naturally have inner products; therefore, perhaps I need to construct one.

The next stage was to reason about the formulation itself. Why was the inner product present? Which of its properties were being used? Could those properties be realized differently? And what other assumptions had I inherited without noticing them?

That is what I mean here by meta-thinking.

It is not a separate mathematical technique. It is a change in what becomes the object of reasoning: from the mathematical objects under investigation to the assumptions, representations, and definitions through which we are investigating them.

There are connections here to Lakatos's *Proofs and Refutations*, in which mathematical concepts and conjectures are revised through the analysis of proofs and counterexamples. There is also a connection to Thurston's *On Proof and Progress in Mathematics*, which treats mathematical understanding as something broader than the production of formal proofs.

For research problems, this seems especially important because the mathematical question itself may not yet be sufficiently well formulated.

A substantial part of the work may consist of deciding what should be defined, what should be assumed, and which properties are worth preserving.

But there is a danger in applying abstraction indiscriminately.

Moving to a more general framework does not guarantee progress. Sometimes the resulting formulation is too permissive. Sometimes an essential obstruction remains even after the language has changed. And sometimes a calculation in a concrete example is more informative than a general theory.

The movement between concrete and abstract formulations therefore matters as much as abstraction itself.

A concrete problem motivates a mathematical formulation. Examining that formulation reveals assumptions and possible alternatives. Returning to the original problem then allows us to determine whether the new viewpoint has clarified anything.

In my attention example, the investigation has not produced a new mechanism. What it has produced is a better separation between the problem, its representation, the compatibility operation, and the aggregation operation.

It has also exposed questions about invariance and structural dependence that were not explicit in my initial formulation.

These are useful developments, but they do not establish that an intrinsically graph-based attention mechanism will be preferable to one based on vector representations.

That remains to be investigated.

For now, the methodological point I want to retain is the importance of examining the dependencies of my own reasoning: which assumptions are genuinely required by the problem, which were introduced by my mathematical formulation, and whether changing that formulation reveals possibilities I had not previously considered.

The immediate research question is now more precise: **what properties would characterize attention on structured objects independently of a particular representation, while remaining restrictive enough to distinguish meaningful mechanisms from arbitrary scoring-and-aggregation procedures?**

That is where I would continue the investigation.

---

## References

1. **George Pólya (1945).** *How to Solve It: A New Aspect of Mathematical Method.* Second edition, 1957. Particularly “Generalization,” “Induction and Mathematical Induction,” and “Inventor's Paradox.” [Text](https://math.hawaii.edu/home/pdf/putnam/PolyaHowToSolveIt.pdf).

2. **Felix Klein (1872).** *Vergleichende Betrachtungen über neuere geometrische Forschungen.* English translation by M. W. Haskell, “A Comparative Review of Recent Researches in Geometry,” *Bulletin of the New York Mathematical Society*, 2 (1893), 215–249. [English text](https://math.ucr.edu/home/baez/erlangen/Klein-erlangen.pdf).

3. **Imre Lakatos (1976).** *Proofs and Refutations: The Logic of Mathematical Discovery.* Cambridge University Press.

4. **William P. Thurston (1994).** “On Proof and Progress in Mathematics.” *Bulletin of the American Mathematical Society*, 30(2), 161–177. [arXiv](https://arxiv.org/abs/math/9404236).

5. **Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio (2014).** “Neural Machine Translation by Jointly Learning to Align and Translate.” [arXiv](https://arxiv.org/abs/1409.0473).

6. **Petar Veličković et al. (2018).** “Graph Attention Networks.” *International Conference on Learning Representations*. [arXiv](https://arxiv.org/abs/1710.10903).

7. **F. William Lawvere (1973).** “Metric Spaces, Generalized Logic, and Closed Categories.” *Rendiconti del Seminario Matematico e Fisico di Milano*, 43, 135–166. [Reprint](https://www.tac.mta.ca/tac/reprints/articles/1/tr1abs.html).
