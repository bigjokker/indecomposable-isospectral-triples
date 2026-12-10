# Indecomposable isospectral lattice triples in every dimension at least four

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25068465.svg)](https://doi.org/10.5281/zenodo.25068465)

For every dimension at least four the construction gives infinitely many similarity classes of triples. The three even integral lattices in each triple are indecomposable, pairwise nonisometric and have the same ordinary theta series. Taking their duals gives irreducible isospectral flat tori. The result bounds the choir number from below. The rank-four triples are the seeds (3,1,c) of the exact-three paper, which already gives ♭₄ ≥ 3; this edition adds indecomposability in every dimension n ≥ 4.

Read the [manuscript](paper/main.pdf) or its [LaTeX source](paper/main.tex). The proof for the varying dimension is uniform. The small enumerations for its base lattices can be checked directly with Python 3.9 or later.

    python -I -B check.py

The program enumerates nine graph residues per member, all twelve hexagonal symmetries, and the complete short shells that distinguish the three rank-four bases. It also constructs sample Grams in dimensions five and six. The three integral basis changes are in [bases.json](bases.json). To build the manuscript locally, run `tectonic --outdir paper paper/main.tex` from this directory with Tectonic and its TeX bundle available.

This preprint is by **bigjokker**. The manuscript acknowledges AI-assisted research, drafting and checks. It has been reviewed internally by AI systems; no independent human review has been completed. See the [publication by Mårdby, Rowlett and Rydell](https://doi.org/10.1090/proc/17579), [their preprint v1](https://arxiv.org/abs/2412.16709v1) and [the rank-four exact-three paper](https://doi.org/10.5281/zenodo.23853936) for background.

Cite as: bigjokker (2026). *Indecomposable isospectral lattice triples in every dimension at least four*. Preprint, first edition of 10 December 2026. Zenodo. [doi:10.5281/zenodo.25068466](https://doi.org/10.5281/zenodo.25068466) (this edition); all versions: [10.5281/zenodo.25068465](https://doi.org/10.5281/zenodo.25068465). [Citation metadata](CITATION.cff)

Contact: wwwtim222@proton.me. Questions, corrections and literature references are welcome, by email or as a [GitHub issue](https://github.com/bigjokker/indecomposable-isospectral-triples/issues).

[Licensing](LICENSE.md) · [Font credits](THIRD_PARTY.md) · [Changes](CHANGES.md) · [SHA-256 inventory](SHA256SUMS)
