# Learning guide

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific argument](../science/README.md) · [Worked checks](../verification/README.md)

## Starting point

Marc Hein, Wolfgang Dür, Jens Eisert, Robert Raussendorf, Maarten Van den Nest, Hans Jürgen Briegel, [Entanglement in Graph States and its Applications](https://arxiv.org/pdf/quant-ph/0602096v1) (quant-ph/0602096v1).

Start with §2.1 for the controlled-phase picture and §2.2 for the stabilizers. Use Proposition 7 in §3 to remove off-path vertices and Proposition 16 in §8.2 to understand the noiseless endpoint protocol. The present problem adds thermal phase errors. A graph rule for a chosen measurement gives a candidate score. Proving optimality also requires controlling every local filter.

## A first experiment

On a path of three spins, an X measurement of the middle spin leaves a Bell pair when there is no noise. A phase flip at either end contributes to the same endpoint error class after the basis changes. Two such flips cancel. The middle flip contributes to the other class. Their parity means are t² and t, so the largest Bell probability is (1+t²)(1+t)/4. The question is whether accepting an unusual outcome could improve that value. Pairing a dephaser with its neighbor keeps the unavoidable change of axis even for those outcomes.

## From the example to the result

Use [M01–M11](milestones.md#background) to reconstruct the assumptions. Then follow [M12–M30](milestones.md#the-argument) through the following steps.

- [How one successful branch becomes a channel with filters](../science/branches.md)
- [Why paired errors give the exact cutoff](../science/uniform.md)
- [What changes under unequal couplings](../science/weighted.md)

One copy is shared across separate laboratories. The exact formula assumes a tree with uniform contrast. A weighted bound handles unequal couplings, and a four-site example shows that switching from X to Y can restore entanglement.
