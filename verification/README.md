# Reproducing the finite checks

[Overview](../README.md) · [Analytical result](../science/README.md) · [Python source](check.py)

Run from the repository root in a Python 3.12 environment with the [tested package versions](requirements.txt). The checks need no external data.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script builds graph amplitudes in the computational basis, applies the dephasing factors entry by entry and contracts the interior bras. It uses the spin-flip eigenvalues to evaluate concurrence. Uniform paths from two to eight vertices are tested at three contrasts with X outcomes and seeded complex filters. The four-site calculation enumerates both X outcomes and both Y outcomes at each interior site, one common basis at a time.

## Expected output

```text
Path contractions and the eight-site cutoff passed.
Four-site nonuniform chain: X gives zero, Y gives 0.0297152.
```

The direct calculations allow absolute error 2×10⁻⁷ in agreement with the concurrence formulas. The uniform eight-site and nonuniform X cutoffs are checked below 10⁻⁸. The random filters are a reproducible stress test. Only the analytical argument covers every separable branch.
