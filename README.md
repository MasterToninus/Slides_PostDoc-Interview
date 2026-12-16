# Postdoctoral interview talks

LaTeX Beamer slides by Antonio Michele Miti for postdoctoral and fellowship interviews. The talks cover multisymplectic geometry, higher structures and classical field theory. Each source adapts the research programme to a particular interview.

The [pre-AI archive](Archive-Interview/Pre-AI/) holds the earlier interviews. Sapienza Be for ERC (July 2026) is the earliest interview with documented AI assistance in this collection. Its [source](Archive-Interview/Post-AI/2026-Sapienza-interview.tex) combines reused Bicocca material with an AI-assisted draft, illustrations and notes. See the [full disclosure](docs/AI/FULL_AI_DISCLOSURE.md), [activity log](docs/AI/ACTIVITY_LOG.md) and [editing instructions](AGENTS.md).

## Preparing a 2026 interview

The [documentation index](docs/README.md) links every archived talk to its [scientific dossier](docs/README.md#interazioni-scientifiche). Use the [presentation guidelines](docs/guidelines/README.md) for slide style, timing, content and rehearsal, and the [selection records](docs/selection-guidelines/README.md) for official requirements and approval status.

| Source | Purpose |
| --- | --- |
| [Corpus-interview.tex](Corpus-interview.tex) | Author-maintained collection of reusable frames and visual reference for new slides. |
| [2026-15mins-interview.tex](2026-15mins-interview.tex) | Reusable English version of the approved Bicocca talk. Edit the host details and the two collaboration topics for the next interview. |
| [docs/interview-structure.md](docs/interview-structure.md) | The table sets the running order of the 15-minute base. Recompile it to preview changes. |
| [Milano-Bicocca](Archive-Interview/Post-AI/2026-Bicocca-interview.tex) and [Napoli Federico II](Archive-Interview/Post-AI/2026-Napoli-interview.tex) | Edit the sections and frames directly in each source. Define `\InterviewNotes` for the annotated handout or `\InterviewExtras` for the separate Q&A slides. |

Review the red draft wording and orange proposals before tailoring the talk to a [selection](docs/selection-guidelines/README.md). Archive a self-contained running order for each specific invitation.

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

Use pdfLaTeX and BibTeX with a current TeX distribution. The examples below use `latexmk` to manage repeat passes. The corpus and older talks use `-shell-escape` to build standalone figures in [Pictures](Pictures/) when the PDFs are missing or out of date. Enable it only for trusted sources.

```sh
latexmk -pdf -shell-escape Corpus-interview.tex
latexmk -pdf 2026-15mins-interview.tex
latexmk -pdf -shell-escape Archive-Interview/Post-AI/2026-Sapienza-interview.tex
```

Run the commands above from the repository root. You can also open an archived source directly in its own folder. For example, from [Post-AI](Archive-Interview/Post-AI/) run `latexmk -pdf 2026-Bicocca-interview.tex`. From [Pre-AI](Archive-Interview/Pre-AI/) run `latexmk -pdf -shell-escape 2022-UCSC-interview.tex`. Run BibTeX from the same directory as pdfLaTeX if you manage the passes yourself.

## Shared slide style

The Corpus, the annual base and all [Post-AI](Archive-Interview/Post-AI/) interviews use `\usetheme[interview]{toninus}`. The [theme](beamerthemetoninus.sty) loads the same five supporting packages from the root.

- [toninus-layout.sty](toninus-layout.sty) defines the colours, frame titles, cover, section dividers and academic timeline. Call `\ToninusCover` once. Both `\section` and `\section*` insert a divider automatically.
- [interview-paths.sty](interview-paths.sty) locates the root, [pictures](Pictures/) and [logos](Logos/) from either working directory. Standalone figures compile into `Pictures/`. In the Corpus and Sapienza, `\ToninusDiagram` and `\ToninusLiftingDiagram` read Beamer figures as TeX to preserve their overlays.
- [custom-style.sty](custom-style.sty) and [math.sty](math.sty) supply shared commands and notation. [interview-order.sty](interview-order.sty) reads the editable outline when requested.

All bibliography databases stay at the root. The [Pre-AI folder](Archive-Interview/Pre-AI/) alone contains `interview-archive.sty`, `beamerthemetoninus-legacy.sty` and `custom-style-legacy.sty` beside the historical sources. The [supplementary frames](Archive-Interview/Pre-AI/supplementary-frames.tex) are also represented in the Corpus.

## Repository history

On 14 December 2026, ChatGPT squashed the repository's entire Git history up to that point into [a single commit](https://github.com/MasterToninus/Slides_PostDoc-Interview/commit/d10c71121a0984d9c05611256bdb019276872c6d). All files from the 19:19 CET snapshot were preserved. The shorter history has little practical impact because this working archive of interview slides was never intended for publication.

Later that day, ChatGPT restored the 26 original commits from 10 May 2021 through [15 July 2026](https://github.com/MasterToninus/Slides_PostDoc-Interview/commit/b04034ee8ae0daf9bbc0a33e5142c20472709e44). The AI changes made before the squash in December remain in a single commit.

## License

[GNU General Public License, version 3](LICENSE).
