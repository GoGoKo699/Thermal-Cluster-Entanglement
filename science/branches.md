# One successful outcome is a filtered channel

[Experiment](README.md) · [Pairing](uniform.md) · [Sources](../references/README.md)

## Refine the record

A separable outcome is a sum of product Kraus terms. Refine each discarded local output in a basis. On an interior site i this leaves a bra with entries bᵢ(0), bᵢ(1), while the endpoints have two-by-two matrices L,R. Classically merged records are mixtures with positive probability weights. Convexity of concurrence therefore reduces the converse to each refined term of positive probability. No lower bound on this probability is imposed.

Let Bᵢ be the diagonal matrix of bra entries. Let H be the Hadamard matrix with entries H(a,b) = (−1)^(ab)/√2 for binary a,b. For a fixed phase-error word x denote by Z[i] the matrix Z to the power xᵢ. The coefficient matrix of the unnormalized endpoint vector, before L,R, is M(x)/√2, where

> M(x) = Z[1] H B₂ Z[2] H ⋯ H Bₙ₋₁ Z[n−1] H Z[n].

At n = 2 this means Z[1] H Z[2]. Each edge contributes its graph phase from one Hadamard. Summing each internal spin index multiplies the neighboring matrices with its diagonal bra and error. The n−1 factors of 1/√2 from the edges, plus the displayed extra 1/√2, give the graph-state amplitude 2^(−n/2).

The full vector is (L M(x) Rᵀ ⊗ I)|Φ⟩ for the normalized Bell vector |Φ⟩. Thus averaging the **unnormalized** vectors' projectors over x gives the Choi operator of a composition. Each phase error becomes a dephasing channel Dᵢ that fixes I,Z and multiplies X,Y by tᵢ. The other matrices act by conjugation, with Bᵢ and endpoint matrices allowed to be nonunitary. Left-to-right matrix notation means the rightmost map acts first. Normalizing only after the average accounts for selection bias in the successful record.

## The filtered-product bound used here

We use the [conditional branch inequalities of Entanglement-Swapping-Horizon](https://github.com/GoGoKo699/Entanglement-Swapping-Horizon/blob/b8ee7ba65d0b7ece730dfb0c5c8bc5473bb04ee9/science/converse.md). For a composition of unital trace-preserving qubit channels separated and flanked by arbitrary one-Kraus filters, list the three spatial singular values of channel j in decreasing order. Let q₁,q₂,q₃ be their respective column products. The normalized Choi operator of any nonzero branch has concurrence at most

> max(0, q₁+q₂+q₃−1)/2.

Here is how the premises and normalization apply. The channels used below are dephasings or pairs of them joined by a unitary. Each has a Bell-diagonal Choi state up to local rotations and a spatial matrix of nonnegative determinant. In the cited notation each trace minimum Sⱼ is one, so their product is one. A separable Choi link breaks entanglement outright. A singular two-by-two filter also breaks it. For the remaining filters remove their scalar factors to obtain determinant one. The cited trace bound then gives trace at least one. Its spacelike volume estimates bound the products of the largest one, two and three normalized spatial entries by the corresponding products of q. The resulting homogeneous concurrence bound divided by the trace is the displayed inequality. The source treats rank-deficient links by continuity at fixed filters.

The operation of grouping neighboring channels is essential. Applying the bound to n isolated dephasings would retain the common singular value one and permit a positive upper bound tⁿ at every finite n when t > 0. The next step keeps the **required Hadamard** between certain neighbors.
