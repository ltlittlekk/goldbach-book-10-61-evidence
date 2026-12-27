# A counterexample to Bugeaud's Problem 10.61

**Goldbach verified the refutation on 27 December 2026.** The public record credits [@ltlittlekk](https://github.com/ltlittlekk). The [official verification commit](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/54162174da76d7c8eb5545c8cae47d3e819a8598) and the [Lean theorem](lean/Conjectures/Cuts/Refute9d23e16de781e80561548adf.lean) give the precise statement and proof.

[MR-0001](https://github.com/ltlittlekk/math-results/blob/MR-0001-v1/results/MR-0001/README.md) · [English research note](note/Pisot-Cantor-1061.pdf) · [中文手稿与说明](manuscripts/README.md) · [Verification instructions](#reproduction) · [Sources and licences](SOURCES.md)

## The question and the answer

For a real base $\alpha>2$, start with $[0,1]$ and keep the two closed end intervals of relative length $1/\alpha$. Repeat on every surviving interval. This gives the Cantor set

$$
C(\alpha)=\left\{(\alpha-1)\sum_{k=1}^{\infty}\varepsilon_k\alpha^{-k}\,\middle|\, \varepsilon_k\in\{0,1\}\right\}.
$$

A Pisot number is a real algebraic integer greater than one whose other conjugates have modulus less than one. Mendès France asked whether the restriction $\xi\in C(\alpha)$ always prevents uniform distribution of the fractional parts of $\xi\alpha^n$ for Pisot bases $\alpha>2$.

**No.** There is a quadratic Pisot base $\alpha>2$ and one point $\xi\in C(\alpha)$ such that, for every $0\le u\le v\le1$,

$$
\lim_{N\to\infty}\frac{1}{N}
\#\{1\le n\le N:\{\xi\alpha^n\}\in[u,v]\}=v-u .
$$

Here the inner braces denote the fractional part. One point works for all the intervals, including intervals of length zero. The proof establishes existence without listing the infinite sequence of digits. The research note describes an unbounded family. The platform verdict concerns the negation of the original universal assertion.

**中文摘要**　Mendès France 于 1967 年提出这个问题。对整数底数 3，康托集的点可以只用三进制数字 0 和 2 表示。乘以 3 再取小数部分会移去首位，轨道始终避开中间三分之一。这个直觉不能推广到全部 Pisot 底数。存在大于 2 的二次 Pisot 数和对应康托集中的一个点，使轨道落入每个闭区间的频率趋于区间长度。Goldbach 已正式验收整题反驳。

## Record of the proof

| Version | Material | Check |
| --- | --- | --- |
| [v1](EVIDENCE-v1.json) | Three original Chinese manuscripts | [Original digest commit](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/commit/01baf67f97d6fab96a307727235969e17954a547) |
| [v2](EVIDENCE-v2.json) | First Lean bundle, returned at the import precheck | [Digest commit](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/commit/ce2efce77d291c02fdb6b64b0764885ce944ed07) |
| [v3](EVIDENCE-v3.json) | 106 accepted Lean files, 643,205 bytes | [Digest commit](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/commit/91aeb19aca4cdb680d8f24cf9066b9de5a4fa4ae) · [Goldbach task](https://www.goldbach.tech/problems/book-problems/api/task?lemma=L-book-problems-book-152-problem-10-61) |

The one change from v2 to v3 moved nine intact attribution blocks below the imports. The remaining 97 files are identical. All 106 file paths and Git blob IDs in v3 match the official commit. The [frozen proposition](statement.txt) is stored as UTF-8 without a trailing newline. The original manifests, including v1, are unchanged.

## Reproduction

For the offline checks, run the following in the repository root with Python 3.10 or later.

```sh
python verify.py
```

This checks the proposition, the file sizes and SHA-256 digests in all three manifests, and the dependency graph. It recovers the v2 layout in memory. The v3 alias order is the lexicographic order of the source paths with forward slashes.

To compile with Lean 4.36.0, use [Elan](https://github.com/leanprover/elan) and the pinned [mathlib revision](lean/lakefile.toml). Use the committed Lake manifest. The cache command needs internet access for dependencies.

```sh
cd lean
lake exe cache get
lake env python ../verify.py --lean
```

If the pinned dependencies are already installed, run just the last command from the Lean directory. With a matching external mathlib installation already on `LEAN_PATH`, use `python ../verify.py --lean` there. The script first compiles the proposition in isolation, then all 106 modules in dependency order in a fresh temporary directory. It checks the final proof against that proposition and inspects eight axiom reports. The allowed set is `propext`, `Classical.choice` and `Quot.sound`. The replay does not submit anything.

The [research note](note/main.tex) can be typeset with `cd note` followed by `tectonic main.tex`. It describes the construction and includes a table linking mathematical steps to Lean modules. The note has not undergone journal peer review. See [sources](SOURCES.md) for the use of AI, related work and provenance. The evidence records make no claim to global priority.
