# Postdoctoral interview talks

LaTeX Beamer slides by Antonio Michele Miti for postdoctoral and fellowship interviews. The talks cover multisymplectic geometry, higher structures and classical field theory. Each source adapts the research programme to a particular interview.

The author classifies the complete [historical collection](Archive-Interview/Pre-AI/) as pre-AI. It preserves the sources and assets from commit `b04034e`. The root documentation records the later AI-assisted reorganisation. See the [editing instructions](AGENTS.md) for future adaptations.

## Talks

| Year | Interview | Source and focus |
| --- | --- | --- |
| 2026 | Be for ERC | [MultiPlexus](Archive-Interview/Pre-AI/2026-BeForErc-interview.tex). The twelve-month research plan and the proposed ERC project on $k$-plectic geometry. |
| 2025 | Università Cattolica del Sacro Cuore | [Research overview](Archive-Interview/Pre-AI/2025-Unicatt-interview.tex). Academic background, research statement and proposal. |
| 2025 | Università di Milano-Bicocca | [Research overview](Archive-Interview/Pre-AI/2025-Unimib-interview.tex). Research statement and proposal. |
| 2023 | Università di Torino | [Research overview](Archive-Interview/Pre-AI/2023-Unito-interview.tex). Research proposal and possible collaborations at UniTO. |

The [archive](Archive-Interview/Pre-AI/Archive/) contains the 2021 CTU and EIMI interviews, the 2022 Bologna and Cattolica interviews, and the 2023 Milano-Bicocca and Roma interviews.

## Working with the sources

Open the `.tex` file for the interview you want to adapt. Compile a talk listed above from `Archive-Interview/Pre-AI/` so LaTeX can resolve the local packages, theme and graphics paths. For example, with TeX Live or MiKTeX and `latexmk` installed:

```sh
cd Archive-Interview/Pre-AI
latexmk -pdf 2026-BeForErc-interview.tex
```

For a printable version of the MultiPlexus talk with speaker notes, uncomment `\Handouttrue` near the top of its source and recompile.

The talks share the `toninus` Beamer theme, [slide styles](Archive-Interview/Pre-AI/custom-style.sty) and [mathematical macros](Archive-Interview/Pre-AI/math.sty). [Pictures](Archive-Interview/Pre-AI/Pictures/) contains illustrations and LaTeX figures, including reusable frames on observables and homotopy comomentum maps. Institutional logos are in [Logos](Archive-Interview/Pre-AI/Logos/). The bibliography files are [bibfile.bib](Archive-Interview/Pre-AI/bibfile.bib) and [publications.bib](Archive-Interview/Pre-AI/publications.bib).

## License

[GNU General Public License, version 3](LICENSE).
