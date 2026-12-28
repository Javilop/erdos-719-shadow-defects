# Packing and covering near a triple shadow

**Javi Lopez · 19 December 2026** · [Article](paper.pdf) · [TeX source](paper.tex) · [Verification runs](https://github.com/Javilop/erdos-719-shadow-defects/actions/workflows/verify.yml)

Let F be a family of four-element sets. Its shadow S consists of the triples in at least one member. Let K(S) be the four-sets with all four triples in S. A defect is a member of K(S) outside F.

**Theorem.** If F uses at most 13 points and has at most 36 defects, the least number of triples covering F is at most three times the maximum number of members of F with pairwise disjoint sets of triples.

For [Erdős Problem 719](https://www.erdosproblems.com/719), this yields the rank-three decomposition bound on any number of vertices if each component of tetrahedra under sharing a triple uses at most 13 vertices. For the family of all tetrahedra in a triple system there are zero defects in the shadow of each component. The component restriction is essential to the scope of this result.

## Supplement on thirteen points

[The covering argument and the cut profiles](REVIEW-55t8hy.md) separate the original 36-defect proof from an extension to 38. Both use the deletion theorem for triple packings of size at most ten. The bound through packing number 23 for four-sets is not needed as a separate input. Two tree enumerations check the additional [degree and edge table](checks/profiles38.py). No unrestricted conclusion about rank three is asserted.

## Verification

The proof is in the article. Its reduction at a point invokes [Theorem 1 of Ten triples after deletion and twenty-one four-sets](https://github.com/Javilop/erdos-719-twenty-one/blob/dcefb839b33b163effcc9dcff3b4b9c95b03f050/paper.pdf) with its own dependencies. The following commands reproduce the new finite computations using Python 3.10 or later with the standard library.

```sh
python3 -B -O checks/cuts.py
python3 -B -O checks/arithmetic.py
python3 -B -O checks/negative.py
```

* [Cut table](checks/cuts.py) enumerates connected graphs through eleven edges under necessary cut conditions and combines them by exact cut profiles. Section 8 explains why the search covers every graph required by the proof.
* [Arithmetic](checks/arithmetic.py) verifies the explicit 14-point design, the conditional block probabilities, the cyclic covers and the second moment calculation using rational numbers. The 57 integer cases include both exceptional values.
* [Controls](checks/negative.py) cross-checks the table used for arithmetic against a fresh enumeration. It verifies the rejection of 43 corrupted inputs or intermediate values at the expected checks.

See [expected output](counts.txt) and [file digests](SHA256SUMS). On Linux run `sha256sum --check SHA256SUMS`, or use `shasum -a 256 -c SHA256SUMS` on macOS. To compile the paper with TeX Gyre Pagella, run `tectonic paper.tex`. The workflow tests the computations. It does not formalize the mathematical argument in a proof assistant.

## Authorship and licensing

Javi Lopez directed the work and used OpenAI Codex extensively in research, proof development, coding, testing and writing. The original code is provided under the [MIT license](LICENSE). The article, its source and accompanying text and data are under [CC BY 4.0](LICENSE-DATA). See [source notes](THIRD-PARTY-NOTICES.md) and [citation metadata](CITATION.cff).
