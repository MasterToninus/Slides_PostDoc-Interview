# Instructions for interview talks

## Archive and provenance

The historical baseline is commit `b04034e`. The author classifies the earlier interviews under `Archive-Interview/Pre-AI/`. The July 2026 Sapienza Be for ERC talk belongs in `Archive-Interview/Post-AI/`; it combines historical material with documented ChatGPT assistance. Use the disclosure for inherited material and individual asset credits.

Preserve archived slide content, notes, historical metadata and credits. Record and scope technical maintenance separately. Start an AI-assisted adaptation in `Archive-Interview/Post-AI/` when one is requested. Use a year-first filename such as `YYYY-Institution-interview.tex`; identify the baseline and ensure the new source resolves its theme, figures and bibliography. Record whether the talk is a draft, approved or delivered only when supported by evidence.

## Preparing an interview

1. Recover the actual checkpoint, call, interview invitation, linked proposal and cover letter, and any approved talk. Preserve the author's queue and separate approvals. For a requested sync, inspect the working tree, fetch and fast-forward only where safe. Preserve concurrent edits.
2. Check the invitation for the audience, language, speaking time, Q&A allocation, requested topics and delivery format. When using the application prompt, verify current AI rules and required disclosures, distinguishing binding requirements from recommendations and academic opinions. Record the source and unresolved points. Consult the shared [application workflow](https://github.com/MasterToninus/Research-Statement/blob/HEAD/docs/ai/application-workflow.md).
3. Select the relevant frames from `Corpus-interview.tex`, then cross-check them against the proposal and cover prepared for this call. Verify scientific claims against CORPUS and publications, and career facts against the current CV. For 2026–2027 the generic core is CORPUS section 1 and ERC objective O1. Check both directions across the talk, proposal and cover for hypotheses, joint credits, results versus planned work, timelines and local fit. Identify a verified host group or contact when relevant and distinguish possible interactions from agreed collaborations.
4. Allocate speaking time to the main argument. Use an existing example or figure where it helps the audience follow the mathematics; place optional technical detail in backup frames. To shorten, remove whole lines before compressing retained mathematics. The author's generic drop order is numerical/discretisation, quantum algorithms, graded geometry, abstract higher Courant, algebraic/Cartan calculus, then twisted Dirac. Preserve the scope actually agreed for this interview.
5. Present only changed frames and speaker notes for substantive review, retaining LaTeX notation. Black denotes author-written or explicitly approved wording, red denotes proposed AI edits, and orange denotes exploratory AI suggestions. Keep original results and proofs grounded in the author's work. Record actual assistance, inherited material and author review in the [shared per-call AI-use matrix](https://github.com/MasterToninus/Research-Statement/blob/HEAD/docs/AI-policy-disclosure/ai-use-matrix.md). Track slide approval separately from proposal and cover approval.
6. Apply the mandatory source-header convention below to every new, edited or renamed LaTeX source, including standalone figures. Identify the event associated with each date and credit actual assistance. Compile from the documented working directory, check slides and notes for clipping and missing assets, and distinguish a successful build from a timed rehearsal.

## Git branches

- Use `main` by default. Reuse any branch the author designates for the task and preserve uncommitted work.
- Create a branch only if the author explicitly requests one or asks for a pull request that requires one. Pass this rule to delegated agents.
- Never create local or remote branches just for drafts, backups, tests, LaTeX builds or PDF previews. Use a temporary directory or an existing authorised workflow on the current branch. Do not push temporary commits to trigger CI.
- This policy does not grant permission to commit, push or rewrite history.

## Git and author review

Before an authorised commit, report changes in Italian. Write the commit subject in English. Existing approvals apply only to their documented scope. Contact, submission and publication of interview material require the author's instruction.

<!-- BEGIN USER COMMIT PROVENANCE POLICY -->
## Commit provenance policy (17 October 2026)

Apply this convention whenever you create or propose a new commit message for this user's repositories:

- Start the subject with `[AI] ` for predominantly AI-generated content (approximately 90% AI).
- Start the subject with `[AI-Human] ` for content developed interactively by the human and an AI.
- Use no provenance tag only for content classified as human-authored. Never omit the tag to present AI-generated or AI-assisted changes as human-only.

Use exactly these capitalizations and put the tag before any existing conventional-commit prefix, for example `[AI-Human] docs: revise the AI policy`. Classify the origin of the committed changes, not the account running Git. A prompt or approval alone does not turn predominantly AI-generated content into human-authored content. State uncertainty rather than inventing an exact percentage or silently claiming human provenance.

Check the subject before committing and retain the appropriate tag in any newly authored squash or merge message. Pass this convention to delegated agents and commit-message generators. When initializing a new repository for this user, carry this policy into its agent instructions.

This prospective rule supersedes older tag spellings; preserve historical commit messages and records. Continue to respect the current task's scope and existing commit/push permissions. This labeling policy does not itself require a commit or push.
<!-- END USER COMMIT PROVENANCE POLICY -->

Source policies: [Research-Statement](https://github.com/MasterToninus/Research-Statement/blob/HEAD/AGENTS.md) and [Cover-Letter](https://github.com/MasterToninus/Cover-Letter/blob/HEAD/AGENTS.md).

## Human corpus and interview-specific AI work

The author refines and expands `Corpus-interview.tex`, the editable thematic collection with no time or slide limit. Use the corpus as a read-only source when preparing an interview. A request to prepare a talk authorises selection, shortening and reordering in that talk alone. Obtain separate author instruction for changes to the corpus. Preserve meaningful variants, source comments and speaker notes.

For each actual invitation, select frames by audience, requested topics and speaking time. Distinguish speaking time from Q&A. Shorten in the call-specific copy, keep optional technical detail in backup, and indicate the planned minutes for each main section. Save the editable source as `Archive-Interview/Post-AI/YYYY-Institution-interview.tex`. Credit the corpus and record the actual AI adaptation and author review. Resolve styles, bibliography, figures and logos from the repository root. Keep the current project styles and all bibliographies at the root. Put retired styles directly in `Archive-Interview/Pre-AI/`. Never copy or load them in `Post-AI/` or in a root presentation.

Use `Corpus-interview.tex` as the visual reference for every AI-drafted slide, including the toninus theme, MultiPlexus cover, date and location, and checkpoint dividers. In the 15-minute base and its derivatives, show the section title directly without a preceding blank frame. For 2026, start from [the 15-minute base](2026-15mins-interview.tex). Read [the editable order](docs/interview-structure.md) before drafting. Change that table when the author revises the general structure. Keep section rows and their slide IDs together. Check the planned time. For each archived source, test both the repository root and the folder containing the source.

The Corpus, annual base and every Post-AI interview must load the same root packages through `\usetheme[interview]{toninus}`. Use `\ToninusCover` once and let `\section` and `\section*` trigger `\checkpoint`. Change colours, title boxes, dividers and profile layout in [toninus-layout.sty](toninus-layout.sty). Preserve the author review settings for each document.

In Post-AI, use this setup after `\documentclass` and before other project commands.

```tex
\makeatletter
\def\input@path{{../}{../../}}
\makeatother
\usetheme[interview]{toninus}
```

The theme loads [interview-paths.sty](interview-paths.sty) for graphics and the repository root. Only Pre-AI sources use [interview-archive.sty](Archive-Interview/Pre-AI/interview-archive.sty) and the historical `-legacy.sty` files. Use `-recorder` to check that the project styles in each Post-AI `.fls` match those of the Corpus and annual base. Prefix standalone paths and BibTeX databases with `\InterviewRoot`, as in `\includestandalone{\InterviewRoot Pictures/figure-multisym}` and `\bibliography{\InterviewRoot bibfile}`. Check the log for failed figure builds even when the main PDF exists.

Keep the illustration, author, date and location on the cover only. Show just the number and title on section pages. Use ToninusMist on both and white on content frames. Use the shared field lines in the lower left and upper right corners and the matching asymmetric title box on the cover and all dividers, including the starred appendix. Check that long titles clear the curves. For academic history, use the title "Academic background" and a dated list with dates on the left and degrees or positions on the right. Use `\ProfileEntry` with `\faGraduationCap` for degrees and `\faSearch` for research posts. Separate the three groups with `\ToninusTimelineRule` and finish with `\ToninusProfileLogos`. See [slide visibility](docs/guidelines/slide-visibility.md). Keep the historical talks independent of the current review mode.

Write interview-specific decks as ordinary Beamer sources in presentation order. Use literal `\section{...}` and `\begin{frame}...\end{frame}` blocks with each note inside its frame. Keep the shared theme commands for the cover, dividers and recurring elements. Do not define a command per slide or use a separate list of commands to arrange an archived talk. Keep the disclosure after `\section*{Appendix}`. Put the Q&A frames last, behind the single `\InterviewExtras` switch. Preserve `\InterviewNotes`. Only the annual base reads the Markdown order through `\InterviewOrder`. Later changes to the general outline must leave archived talks reproducible. Fill the host fields from verified sources and tailor the disclosure. Follow the content decisions for [Bicocca](docs/guidelines/2026-Bicocca.md) and [Napoli](docs/guidelines/2026-Napoli.md) when working on these drafts.

Keep the four Research context frames in the order specified by the author in [the outline](docs/interview-structure.md). Use Fields, States, Forms and Questions for classical field theory, states and multisymplectic geometry, observables and higher brackets, then conservation, reduction and quantization.

### Mathematical blocks and joint work

Follow the Corpus and the author's talks on constraints and reduction. Choose an environment by its mathematical role. Use `defblock` for definitions, `exblock` for examples, `thmblock` or `propblock` for proved results, `remblock` for remarks, `upshotblocktitle` for consequences and `outlookblock` for proposed work. Keep ordinary Beamer blocks for motivation and exposition. Never promote a conjecture or a test to a theorem by styling it.

Use `\vfill` between consecutive conceptual units on each content frame, including backup slides. Keep the collaboration line with its result, an equation with its explanation, and the two columns of an example together. Use the timeline rule for the academic profile. Leave the cover and section pages centred.

Place the credit on a separate line above the result, outside all frame and block titles. Keep mathematical titles free of icons and author lists. Mark each joint-work heading once with `\JournalWork{collaborators}{arXiv ID}`, `\PreprintWork{collaborators}{arXiv ID}` or `\OngoingWork{collaborators}` according to the verified publication record. The theme supplies "With" automatically. Use an initial and surname for each collaborator or cited author in slides, notes and backup frames. Keep the two together with a nonbreaking space, e.g. `D.~Fiorenza`. Retain the speaker's full name on the cover. Retain the names and link or status in text. Use plain citations for the host's papers. Check both the timed slides and the backup in the rendered PDF.

## Mandatory LaTeX source header

Start every `.tex` source with the author's [LaTeX header convention](https://github.com/MasterToninus/Research-Statement/blob/HEAD/docs/ai/agent-instructions.md#latex-source-headers). Check the first block before committing, including the basename after a rename. Use the following field order and comment box.

```tex
%+------------------------------------------------------------------------+
%| NOTE: [Purpose and documented status]
%|       File: [Exact filename including .tex]
%| DATE: [YYYY-MM-DD and the event recorded]
%| Author: [Documented author]
%| Credits: [Source, template and actual assistance]
%+------------------------------------------------------------------------+
```

Preserve historical metadata beneath the header. Distinguish a technical change from a scientific revision, approval or delivery. Record unknown authorship explicitly. For new standalone figures, use lowercase descriptive names separated by hyphens.

## Maintain the local AI disclosure

For every distinct AI activity affecting interviews, the corpus or repository maintenance, update [the activity log](docs/AI/ACTIVITY_LOG.md) and [the full disclosure table](docs/AI/FULL_AI_DISCLOSURE.md) as part of the same task. Update existing rows when refining the same activity. Record the human, tool, known model, date, exact function, affected talk/frames/assets, evidence, retained extent, checks and actual author review. Identify inherited AI contributions when selecting a corpus frame. Distinguish technical editing, generated text, images, speaker notes and scientific sources. Record uncertainties and separate draft, approval and delivery.

Use one stable activity ID per intervention. For the current first-effect commit enter `PENDING`; fill it at the next independently necessary authorised commit. Use `UNKNOWN` for historical gaps. Never make a separate commit solely to fill its own hash. Maintain these local records even when a per-call entry also belongs in the shared application matrix. Keep private prompts and personal correspondence out of public records.

## Interview documentation

Keep the [documentation index](docs/README.md) up to date. Use the same year and institution key as the archived talk.

- Maintain one Markdown dossier per talk in [docs/ai-science/](docs/ai-science/), named `YYYY-Institution.md`. Consolidate scientific interactions, host research, related papers, worked examples and open questions there. Cite the source of each connection. Distinguish documented collaborations, proposed interactions and unresolved points. Preserve the historical scope of archived material.
- Use [docs/guidelines/](docs/guidelines/) for presentation style, timing, content choices, rehearsal scripts and navigation. Link to the scientific dossier for background. Keep the executable order table for the annual base in [docs/interview-structure.md](docs/interview-structure.md).
- Record official requirements and approval status in the [selection record](docs/selection-guidelines/README.md). Link it to the talk, its preparation guidelines and its scientific dossier.

## Postdoc selection records

When working on an individual postdoc selection, create or update its Markdown record in [docs/selection-guidelines/](docs/selection-guidelines/). Use the exact pattern `AAAA-Istitute-info.md`: replace `AAAA` with the four-digit selection year and `Istitute` with the institution key used for the interview source. For example, `2026-Sapienza-info.md` pairs with `2026-Sapienza-interview.tex`. Reuse the same record throughout that selection. For distinct calls at the same institution in the same year, qualify the institution key with a short call identifier to keep the records distinct.

Record the call or invitation reference, host group, specific interview instructions, language, speaking and Q&A time, and requested topics as they become known. Distinguish confirmed requirements from working choices. Link the prepared talk when available. This repository is public: use public links and a concise summary of private invitations, omitting access codes and personal correspondence.
