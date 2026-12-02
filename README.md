# A fifth-power counterexample for conjugate subgroups

**Peiwei Wu and Qian Peng**  
The University of Melbourne  
Version 1.0.0, December 3, 2026  
Corresponding author: Qian Peng.

For the intersection $A=HK\cap KH$ of the two products of conjugate subgroups, let $C_A(g,h)=\mathbf 1_A(g^{-1}h)$. The manuscript constructs a finite symmetric group and two conjugate stabilizers for which $\operatorname{tr}(C_A^5)<|A|^5$. This answers the universal odd-exponent question by taking $k=2$ in the proposed $2k+1$ inequality. [Original MathOverflow question](https://mathoverflow.net/questions/510001)

## Materials

| File | Contents |
| --- | --- |
| [fifth-power-counterexample.pdf](fifth-power-counterexample.pdf) | Research manuscript, including the one-coordinate finite-field estimate. |
| [fifth-power-counterexample.tex](fifth-power-counterexample.tex) | Complete LaTeX manuscript source. |
| [calculation/solution-note.md](calculation/solution-note.md) | Short reviewer note and the explicit length of the permutation words. |
| [calculation/tag-transfer.md](calculation/tag-transfer.md) | The 96 edge states, Fourier multiplicities and exact limiting fraction. |
| [calculation/finite-estimates.md](calculation/finite-estimates.md) | Singular configurations, finite error bounds and group size. |
| [calculation/limit.py](calculation/limit.py) | Recalculates the exact ideal deficit by rational matrix arithmetic. |
| [proof/mo-510001.lean](proof/mo-510001.lean) | Submission file for the venue's pinned Lean environment and problem statement. |
| [proof/platform-verdict.json](proof/platform-verdict.json) | Full result from the official local platform checker for the submitted proof. |
| [metadata.json](metadata.json) | English descriptive metadata and archival identifiers. |

## Reproducing the calculations

With Python 3 and SymPy installed, run the following command from the release directory.

```sh
python3 calculation/limit.py
```

The script prints the exact positive fraction $1-v_*$, whose decimal expansion begins $8.701564737240386\cdot10^{-38}$. It checks strict rational bounds both on this fraction and on the finite error. The largest matrix it raises to a power has order six. Build the manuscript with Tectonic using the following command.

```sh
tectonic fifth-power-counterexample.tex
```

The official submission file has SHA-256 `fcfc222b68e0eaff0230457e54262603ac354f3561d59c88e5a704d43cbd4b49`. The checker accepted `OMA.disproof` for the negation of `OMA.S_mo_510001.main` with the axioms `propext`, `Classical.choice`, and `Quot.sound`. The recorded result can be inspected in the JSON without recompilation. To reproduce the check, obtain the platform tree at submission commit `7c40f7b26205cedbd791984e31532a924718f5fd`. In that checkout, prepare its pinned formal-conjectures environment and invoke the supplied checker.

```sh
bash tools/oma.sh setup
bash tools/check.sh proofs/mo-510001.lean verdict.json
```

The pinned formal-conjectures commit is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, with Lean `v4.33.1` and Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`. The checked proof and its exact platform environment are also identified by the [solution pull request](https://github.com/lefttosolve2/open-math-agents/pull/184000) and [immutable submission commit](https://github.com/zxcipo753/open-math-agents/commit/7c40f7b26205cedbd791984e31532a924718f5fd).

## Citation and contributions

Peiwei Wu and Qian Peng, *A fifth-power counterexample for conjugate subgroups*, version 1.0.0 (2026). [Version DOI](https://doi.org/10.5281/zenodo.24751357) · [Research repository](https://github.com/zxcipo753/conjugate-subgroup-fifth-moment)

Peiwei Wu and Qian Peng directed the investigation of the public problem and selected the general fifth-power case and a counterexample search for further study. Codex developed the construction and its proof, carried out the finite-field and rational calculations, wrote the Lean formalization, ran the checker, and drafted the manuscript. Qian Peng is the corresponding author.
