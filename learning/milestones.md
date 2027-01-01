# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first 11 milestones build the concepts needed to state the experiment. The next 19 connect the construction and its limits. Within each phase the order follows the argument. The prerequisite column points to the previous step of that reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | What makes a graph state? | Follow the sign placed on two occupied neighboring bits by controlled-Z. | Start | [Experiment and theorem](../science/README.md) |
| M02 | Why do the graph stabilizers commute? | Obtain them by conjugating single-site X operators with one unitary. | M01 | [Experiment and theorem](../science/README.md) |
| M03 | How is temperature represented? | Read tanh(βJ) as the X polarization of each uncoupled spin. | M02 | [Experiment and theorem](../science/README.md) |
| M04 | Why can noise be drawn as phase flips? | Use commutation with the graph circuit to move each random Z outside. | M03 | [Experiment and theorem](../science/README.md) |
| M05 | What is the distance between the targets? | Count both endpoints in n and distinguish n from the graph distance. | M04 | [Experiment and theorem](../science/README.md) |
| M06 | Which operations can the parties apply? | Separate local filtering and classical communication from joint quantum gates. | M05 | [Experiment and theorem](../science/README.md) |
| M07 | What is a conditional score? | Normalize the successful record before evaluating concurrence. | M06 | [Experiment and theorem](../science/README.md) |
| M08 | How does the average differ? | Include probabilities and the zero scores of discarded attempts. | M07 | [Experiment and theorem](../science/README.md) |
| M09 | Why does a Bell weight matter? | Apply spin flip to a Bell-diagonal state and obtain the positive-part formula. | M08 | [Uniform](../science/uniform.md) |
| M10 | What do ideal graph measurements achieve? | Delete outside vertices and connect the endpoints along the remaining path. | M09 | [Experiment and theorem](../science/README.md) |
| M11 | What is left to optimize? | State the need for an upper bound even on a low-probability branch. | M10 | [Experiment and theorem](../science/README.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M12 | Why can side trees be supplied for free in the converse? | Simulate every attachment in a single enlarged laboratory. | M11 | [Experiment and theorem](../science/README.md) |
| M13 | Why do Z measurements suffice for deletion? | Track the known signs and the unaffected distribution of path errors. | M12 | [Experiment and theorem](../science/README.md) |
| M14 | How is a coarse successful record refined? | Use product Kraus operators and convexity to isolate an endpoint matrix. | M13 | [Branches](../science/branches.md) |
| M15 | How do the graph phases become Hadamards? | Check entries and total normalization against the computational amplitudes. | M14 | [Branches](../science/branches.md) |
| M16 | Why are internal filters diagonal? | Express an arbitrary local bra as weights on its two spin values. | M15 | [Branches](../science/branches.md) |
| M17 | How is selection bias retained? | Average unnormalized projectors before computing the conditional score. | M16 | [Branches](../science/branches.md) |
| M18 | Where is the Choi representation useful? | Turn independent phase words into a sequence of dephasing channels. | M17 | [Branches](../science/branches.md) |
| M19 | Which existing filtered bound applies? | Match the unital channels and determinant-one normalization to the ordered singular products. | M18 | [Branches](../science/branches.md) |
| M20 | What fails with isolated dephasers? | Observe the uncontracted axis that would survive at every finite length. | M19 | [Branches](../science/branches.md) |
| M21 | Why can two dephasers be paired? | Move the diagonal filters across their own noise without crossing a Hadamard. | M20 | [Uniform](../science/uniform.md) |
| M22 | Which axes does the pair damp? | Compute the image of each Pauli direction under D H D. | M21 | [Uniform](../science/uniform.md) |
| M23 | How does an odd path differ? | Combine the unpaired dephaser with the ordered singular products. | M22 | [Uniform](../science/uniform.md) |
| M24 | Why is every X record equally useful? | Find the norm of the unitary product and propagate known Pauli factors. | M23 | [Uniform](../science/uniform.md) |
| M25 | How do parity probabilities fix concurrence? | Separate alternating classes and compute the largest Bell weight. | M24 | [Uniform](../science/uniform.md) |
| M26 | When is every branch separable? | Solve the strict even-length inequality and place odd lengths between neighbors. | M25 | [Uniform](../science/uniform.md) |
| M27 | What changes at unequal couplings? | Split local contrast exponents across adjacent edges. | M26 | [Weighted](../science/weighted.md) |
| M28 | Why is the best allocation a covering problem? | Connect the source and sink through the two parity classes and identify the cuts. | M27 | [Weighted](../science/weighted.md) |
| M29 | Can X measurements fail to be optimal? | Follow the four-site axis sequence for Y and compare both output states. | M28 | [Weighted](../science/weighted.md) |
| M30 | Which ranges are established? | Distinguish the exact uniform answer, weighted upper bound and unresolved heterogeneous gap. | M29 | [Experiment and theorem](../science/README.md) |
