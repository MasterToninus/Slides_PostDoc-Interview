# Postdoctoral interview talks

LaTeX Beamer slides by Antonio Michele Miti for postdoctoral and fellowship interviews. The talks cover multisymplectic geometry, higher structures and classical field theory. Each source adapts the research programme to a particular interview.

The [pre-AI archive](Archive-Interview/Pre-AI/) holds the earlier interviews. Sapienza Be for ERC (July 2026) is the earliest interview with documented AI assistance in this collection. Its [source](Archive-Interview/Post-AI/2026-Sapienza-interview.tex) combines reused Bicocca material with an AI-assisted draft, illustrations and notes. See the [full disclosure](docs/AI/FULL_AI_DISCLOSURE.md), [activity log](docs/AI/ACTIVITY_LOG.md) and [editing instructions](AGENTS.md).

## The interview corpus

[Corpus-interview.tex](Corpus-interview.tex) is the author's open-ended Beamer source. It groups editable frames by subject, preserving speaker notes and distinct variants. Source comments identify the archived file and its original item number, counting explicit frames, title pages and outline commands. Repeated copies share a source list. The reference frame collects the bibliography.

The author expands and refines the corpus. For a particular invitation, the AI selects and trims material in [Archive-Interview/Post-AI](Archive-Interview/Post-AI/), using `YYYY-Institution-interview.tex` and the allotted speaking time.

## Historical talks

| Year | Interview | Source and focus |
| --- | --- | --- |
| 2026 | Be for ERC | [MultiPlexus](Archive-Interview/Post-AI/2026-Sapienza-interview.tex). The twelve-month research plan and the proposed ERC project on $k$-plectic geometry. |
| 2025 | Università Cattolica del Sacro Cuore | [Research overview](Archive-Interview/Pre-AI/2025-UCSC-interview.tex). Academic background, research statement and proposal. |
| 2025 | Università di Milano-Bicocca | [Research overview](Archive-Interview/Pre-AI/2025-UniMiB-interview.tex). Research statement and proposal. |
| 2023 | Università di Torino | [Research overview](Archive-Interview/Pre-AI/2023-UniTO-interview.tex). Research proposal and possible collaborations at UniTO. |

The [archive](Archive-Interview/Pre-AI/) contains the 2021 CTU and EIMI interviews, the 2022 Bologna and Cattolica interviews, and the 2023 Milano-Bicocca and Roma interviews.

## Build

Run from the repository root with pdfLaTeX, BibTeX, `latexmk` and a full TeX distribution. The standalone TikZ and Beamer figures use shell escape to generate their PDFs. Give the archived file as an argument and keep the working directory at the root.

```sh
latexmk -pdf -shell-escape Corpus-interview.tex
latexmk -pdf -shell-escape Archive-Interview/Post-AI/2026-Sapienza-interview.tex
```

The root holds the Beamer themes, shared styles and bibliographies. Files with the `-legacy` suffix retain earlier versions. [Pictures](Pictures/) contains the standalone sources and images. [Logos](Logos/) contains institutional logos. The [supplementary frames](Archive-Interview/Pre-AI/supplementary-frames.tex) are also represented in the corpus.

## License

[GNU General Public License, version 3](LICENSE).
