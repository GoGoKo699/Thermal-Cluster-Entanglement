# Localizing entanglement on a thermal tree

[Branch reduction](branches.md) · [Uniform temperature](uniform.md) · [Unequal couplings](weighted.md) · [Overview](../README.md)

## State and allowed operations

Let G be a finite tree with a spin-1/2 particle at each vertex. For vertex v let Kᵥ be X on v times Z on every neighbor. The Hamiltonian is the negative sum of Jᵥ Kᵥ with Jᵥ nonnegative. Use inverse temperature β and set tᵥ = tanh(βJᵥ). In the uniform case write t for their common value.

The product U of controlled-Z gates on all edges conjugates each Xᵥ to Kᵥ. The Gibbs state is therefore U applied to the product of one-site states (I+tᵥX)/2. Equivalently, prepare the ideal graph state, then independently apply Z at v with probability (1−tᵥ)/2. The equivalence uses commutation of Z with every controlled-Z. We include tᵥ = 0 and 1 as boundary values.

Choose two distinct target vertices. The unique path connecting them contains n vertices, **including the two targets**. Give one copy of the state to separate laboratories, one per vertex. A successful branch returns one qubit at each target and discards the remaining outputs. Allow a trace-nonincreasing separable operation across the laboratories, hence also adaptive local operations with classical communication. No joint quantum operations across laboratories, extra shared entanglement or additional copies are supplied.

Score an outcome of nonzero probability by the concurrence of the normalized two-qubit output, in the convention of [Wootters](../references/README.md). A Bell pair scores one and every separable state scores zero. The average score weights every outcome by its probability, counting rejected attempts as zero.

## Uniform theorem

Write a = ⌊n/2⌋ and b = ⌈n/2⌉. The largest conditional score and the largest average score are both

> C(n,t) = max(0, tᵃ + tᵇ + tⁿ − 1)/2.

No postselected record beats this number. Measuring every off-path spin in Z and each interior path spin in X attains it on every record, with the local byproducts tracked. The two endpoints need no filtering. The method requires one measurement per nontarget vertex and a classical record for Pauli corrections.

## Why only the path matters

**Upper bound.** Give each path laboratory its thermal path spin. It can independently prepare the product one-site inputs for every off-path tree attached to that vertex and apply the remaining controlled-Z gates locally. Every extra edge lies in one such enlarged laboratory. The commuting gates produce the original tree state exactly. A separable protocol on the full tree, simulated inside these enlarged laboratories, is still separable across path vertices. Local ancillas and discarding them are already included. The path optimum therefore bounds the tree optimum.

**Attainment.** Measuring an off-path site in Z removes it from the graph. Outcome one puts a known Z on its neighbors and outcome zero puts none. Its private phase flip contributes at most a global phase to that branch. The off-path outcomes are independent of the remaining phase errors because graph-state computational amplitudes have constant magnitude. Correct the known byproducts, or change the interpretation of the subsequent X results. This leaves exactly the stipulated thermal path.

The path proof proceeds through [filtered qubit maps](branches.md) and [paired dephasing](uniform.md). For unequal couplings the path reduction still holds, with a [weighted bound and an example where Y beats X](weighted.md). The argument need not survive a cycle connecting two path laboratories.
