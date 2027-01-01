# How much noise can be paired on an inhomogeneous path?

[Experiment](README.md) · [Uniform case](uniform.md) · [Finite checks](../verification/README.md)

Assume every path contrast tᵢ is positive. A zero contrast gives complete dephasing at that vertex in the [branch representation](branches.md), forcing zero concurrence. Put wᵢ = −log tᵢ and W = ∑ᵢ wᵢ. Let A be the largest total weight of a subset containing no adjacent vertices.

For every nonzero success record the concurrence is at most

> max(0, exp(−(W−A)) + exp(−A) + exp(−W) − 1)/2.

If either parity class has total weight A, X measurements attain this bound on every branch. There are also devices where a different basis does strictly better than X.

## Splitting dephasing into pairs

Assign to each edge e a nonnegative amount aₑ, with the amounts incident to any vertex i summing to at most wᵢ. Denote the total assigned amount by P. At vertex i split the dephaser into commuting factors with exponents aₑ for the incident edges and an unpaired remainder rᵢ. This is exact since dephasing contrasts multiply. All these factors commute with the diagonal filter, so arrange the assigned factors on the appropriate sides of that filter. Now each edge carries a pair with its joining Hadamard. A remainder stays as a separate unital channel.

The pair with exponent aₑ has singular values exp(−aₑ), exp(−aₑ), exp(−2aₑ). Remainders contribute 1, exp(−rᵢ), exp(−rᵢ). Since ∑ᵢ rᵢ = W−2P, the ordered products are exp(−P), exp(−(W−P)), exp(−W). For 0 ≤ P ≤ W/2 the sum decreases with P, as follows by differentiation. The best bound from these pairings uses the largest feasible P.

## Why the optimum is W−A

Connect a source to odd vertices with capacity wᵢ. Orient path edges from odd to even and assign each capacity W+1. Connect even vertices to the sink with capacities wᵢ. Flows correspond exactly to feasible allocations, and a minimum cut never severs a path edge since its capacity exceeds the cost of cutting all source edges.

The odd vertices on the sink side and even vertices on the source side of such a cut cover every edge. Conversely each vertex cover defines such a cut of its weight. By max-flow min-cut, the maximum allocation is the minimum cover weight. Complementing a cover produces an independent set, so this equals W−A. For a path, the running optimum of the independent weight satisfies A(i) = max(A(i−1), A(i−2)+wᵢ) with A(0)=0 and A(1)=w₁. Evaluating the upper bound thus takes linear time.

For X readout the two parity means are exp(−Wₒ) and exp(−Wₑ), with Wₒ,Wₑ the odd and even sums. This gives equality whenever one sum equals A.

## A four-site switch

Take contrasts (0.8³, 0.8, 0.8, 0.8³). X readout has parity means 0.8⁴ and 0.8⁴, giving zero concurrence. Instead measure both interior sites in Y. Up to recorded Pauli signs the diagonal factors are S = diag(1,i). Moving the four possible Z faults to the left through the prefix operators I, H, H S H, H S H S H sends their axes to Z, X, −Y, Z. Signs drop out of the dephasing maps.

The two outer errors now preserve the same axis. The spatial contractions are 0.8², 0.8⁷, 0.8⁷ because each rotation axis is damped by the errors on the other axes. These Pauli channels commute and have nonnegative contractions. Their largest Choi Bell weight is one quarter of one plus the sum of those contractions. The concurrence on every branch is **0.0297152**. The weighted upper bound is **0.03495808** since the endpoints give A = −6 log 0.8. The gap remains unresolved. The example shows why the uniform optimal basis cannot simply be imposed on every profile.
