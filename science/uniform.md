# A required basis change creates a finite range

[Branch model](branches.md) · [General weights](weighted.md)

## Pairing gives the upper bound

Each diagonal filter Bᵢ commutes with its local dephaser as a map on operators. Pair vertices (1,2), (3,4) and so on. For each pair move the two local filters away from the Hadamard joining them. The pairs are disjoint, so no filter must move in opposite directions. The connecting gates and filters outside the pairs may be absorbed into the intervening one-Kraus matrices.

In Pauli coordinates D has entries (t,t,1). Conjugation by H exchanges X,Z and changes the sign of Y. The paired map D H D therefore sends X to t Z, Z to t X and Y to −t² Y. Its ordered singular values are (t,t,t²). A possible leftover dephaser contributes (1,t,t). The products in the [filtered bound](branches.md) are exactly tᵃ, tᵇ, tⁿ with a = ⌊n/2⌋ and b = ⌈n/2⌉. This proves the conditional upper bound. It also bounds the average since the total accepted probability is at most one.

## X readout attains the bound

Each X bra gives either I or Z times 1/√2. Hence every fixed record has probability 2^(2−n) for every error word, even when the outcome signs vary. The known Pauli factors can be propagated into endpoint corrections. The remaining Hadamards send the unknown Z errors on alternating vertices into X and Z classes at one end. Within each class only the parity matters. The two independent parity signs have means tᵃ and tᵇ.

The resulting state is Bell diagonal up to fixed local basis changes. The largest Bell weight is the probability that both parities are even,

> p = (1+tᵃ)(1+tᵇ)/4.

A Bell-diagonal state's concurrence is max(0,2p−1), since spin flip preserves its Bell projectors. Expanding recovers the upper bound on every record. This proves equality for the average as well.

## Range and temperature

At t = 1 any path yields a Bell pair. At t = 0 the state is maximally mixed. For every fixed intermediate t the three powers vanish as n grows and there is a finite last entangled path, if any. Even an adjacent pair requires t > √2−1.

For n = 2r, positivity is equivalent to tʳ > √2−1. Thus r must be strictly below log(1+√2)/(−log t). The odd-length value lies between its neighboring even-length values by monotonicity. As βJ grows with uniform J > 0, −log tanh(βJ) is asymptotic to 2 exp(−2βJ). The largest n with positive concurrence is consequently asymptotic to log(1+√2) exp(2βJ). The number of graph edges is n−1.

At t = 0.8 a path of seven vertices still yields positive concurrence. At eight vertices every accepted outcome is separable. Probabilistic filtering cannot restore a pair beyond this cutoff.
