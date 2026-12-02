# A translational supertile made from all 261 tesseract nets

We obtain an affirmative answer to [Joseph O’Rourke’s question](https://mathoverflow.net/q/420028). The assembly uses one properly rotated and translated copy of every row of [Moritz Firsching’s catalogue](https://firsching.ch/mo/198722/unfoldings). Each row consists of eight integer cube anchors. The certificate gives 261 placements and a spanning tree of 260 full-square face contacts.

For the resulting 2,088 anchors the values of `x + 2y + 4z` represent every residue modulo 2,088 exactly once. Hence every integer anchor is uniquely a certified anchor plus a vector in the kernel of this map. Translations by that kernel cover all unit grid cubes. Two overlapping interiors would share a point off the grid planes, contradicting uniqueness of its containing unit cube. A basis of periods is `(2088,0,0)`, `(-2,1,0)`, `(-4,0,1)`.

- [Standalone Lean proof](Solution.lean), theorem `MO420028Direct.supertile_exists`. Checked in Lean 4.33.1 with Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake env lean Solution.lean` in that environment. The axiom report contains `propext`, `Classical.choice` and `Quot.sound`.
- [Placement certificate](certificate.json), [source coordinate rows](direct/cube-unfoldings.txt) and [independent verifier](direct/verify_certificate.py). Run `python direct/verify_certificate.py` from this directory, with assertions enabled. Source coordinates come from [Firsching’s text file](https://firsching.ch/mo/198722/cube-unfoldings.txt) in its original row order.

The standalone proof and certificate have SHA-256 digests `c547119c6e195bc4e3dff0397b96492286e69d6e9e75bead4b88ff1b88da2074` and `99d9dad26f15e4b8eb89cf1780564f67f061aba43a8f3e274fb61ae3c353693f` respectively.
