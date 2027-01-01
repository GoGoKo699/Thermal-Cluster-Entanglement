# How far can a thermal tree carry entanglement?

**A rare measurement record cannot extend the range.** On a tree with uniform graph-state coupling J, a pair of sites can share exactly as much concurrence on an ordinary run as on the best postselected branch.

Let n count the vertices of the unique connecting path, including both ends. Set t = tanh(βJ), a = ⌊n/2⌋ and b = ⌈n/2⌉. The optimal conditional and average concurrence is

> max(0, tᵃ + tᵇ + tⁿ − 1)/2.

Measure the spins outside the path in Z, then measure its interior spins in X. Every outcome attains the formula after tracking the known Pauli corrections.

| Path vertices at t = 0.8 | Best concurrence |
| --- | ---: |
| 2 | 0.62 |
| 7 | 0.0656576 |
| 8 or more | 0 |

An intervening basis change forces neighboring phase errors to damp different directions. The effect survives arbitrary separable filtering.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## Follow the argument

- [How one successful branch becomes a channel with filters](science/branches.md)
- [Why paired errors give the exact cutoff](science/uniform.md)
- [What changes under unequal couplings](science/weighted.md)

## Scope

One copy is shared across separate laboratories. The exact formula assumes a tree with uniform contrast. A weighted bound handles unequal couplings, and a four-site example shows that switching from X to Y can restore entanglement.

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) gives the expected values and the limits of the finite tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
