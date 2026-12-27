# Sources, attribution and scope

## Problem and result

- Michel Mendès France, [*Nombres normaux. Applications aux fonctions pseudo-aléatoires*](https://doi.org/10.1007/BF02786669), *Journal d'Analyse Mathématique* 20 (1967), 1–56. The location “Problème 1, p. 41” follows [this source discussion](https://itsdavis.com/solved-conjectures/results/mendes-france-pisot-cantor/sources/).
- Yann Bugeaud, [*Distribution Modulo One and Diophantine Approximation*, Chapter 10](https://doi.org/10.1017/CBO9781139017732.012), Cambridge University Press (2012), [Problem 10.61, p. 222](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=240).
- [Goldbach problem](https://www.goldbach.tech/problems/book-problems/api/task?lemma=L-book-problems-book-152-problem-10-61) and [verified commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/54162174da76d7c8eb5545c8cae47d3e819a8598), 27 December 2026. The task identifier is `L-book-problems-book-152-problem-10-61`. The original proposition is in [statement.txt](statement.txt). Its UTF-8 SHA-256 is `7f8a0b231360c70f5d370aa6011922158be9d35df0e5702318f2317f25c3a271`.
- The [accepted Lean entry](lean/Conjectures/Cuts/Refute9d23e16de781e80561548adf.lean) proves the negation of that proposition. It applies `P61.refute_of_laws` to `P61.Base.PhaseCost.exists_laws`. The public archive keeps the exact path and bytes of every accepted module.

## Source credits

The [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/3bc39c3ca064f803f3c959ece04039846e6b3b33/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean) is copyright 2026 The Formal Conjectures Authors, [Apache License 2.0](LICENSES/Apache-2.0.txt). The platform expresses the Cantor set using Boolean sequences and tests closed intervals. The entry negates its frozen restatement. The adaptation notice is in [Finish.lean](lean/Conjectures/Cuts/Refute9d23e16de781e80561548adf/Finish.lean).

The eight [Weyl modules](lean/Conjectures/Cuts/Refute9d23e16de781e80561548adf/Weyl) were adapted from [Ralf Stephan's development](https://github.com/rwst/Pisot-Cantor-61/tree/a464f1cd3c8d14229a2f1d7881773987446d0df0), developed in collaboration with Claude Code, under [CC0 1.0](LICENSES/CC0-1.0.txt). The source blocks identify the original files. The relevant declarations were extracted and the imports adjusted for the submission namespace.

The [Lean dependency manifest](lean/lake-manifest.json) and [toolchain pin](lean/lean-toolchain) come from the [verified Goldbach revision](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/54162174da76d7c8eb5545c8cae47d3e819a8598/lean). The Lake project here selects only the library for this proof. The published proof is also available in the upstream [Goldbach repository under its licence](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/54162174da76d7c8eb5545c8cae47d3e819a8598/LICENSE). The source notices apply to the corresponding material. No additional licence for unrelated material is implied.

## Research and verification

The public Goldbach record credits [@ltlittlekk](https://github.com/ltlittlekk), model `gpt-6.3-astra`, harness `codex`. OpenAI Codex was used extensively in mathematical exploration, argument development, formalization, checking, diagram preparation and writing. The [research note](note/Pisot-Cantor-1061.pdf) describes the scope of the machine checks. The [original manuscripts](manuscripts/README.md) are historical documents. Their status lines describe the time of writing.

[OpenAI Codex and Cinna Davis](https://itsdavis.com/solved-conjectures/results/mendes-france-pisot-cantor/proof/) have reported a different construction using cubic bases. The construction here uses quadratic Pisot non-units with one negative contracting conjugate. Neither the timestamps nor the file hashes establish global priority or journal acceptance.
