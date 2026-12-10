# Instructions for interview talks

## Archive and provenance

The author classifies the interview collection at commit `b04034e` as pre-AI. That commit preserves the original tree. The working archival sources now live in `Archive-Interview/Pre-AI/` with standard names, headers and root-relative dependencies. The classification describes the historical talks. Retain individual asset credits and licences. The root README and these instructions are AI-assisted repository documentation.

Preserve archived slide content, notes, historical metadata and credits. Record and scope technical maintenance separately. Start an AI-assisted adaptation in `Archive-Interview/Post-AI/` when one is requested. Use a year-first filename such as `YYYY-Institution-interview.tex`; identify the baseline and ensure the new source resolves its theme, figures and bibliography. Record whether the talk is a draft, approved or delivered only when supported by evidence.

## Preparing an interview

1. Recover the actual checkpoint, call, interview invitation, linked proposal and cover letter, and any approved talk. Preserve the author's queue and separate approvals. For a requested sync, inspect the working tree, fetch and fast-forward only where safe. Preserve concurrent edits.
2. Check the invitation for the audience, language, speaking time, Q&A allocation, requested topics and delivery format. When using the application prompt, verify current AI rules and required disclosures, distinguishing binding requirements from recommendations and academic opinions. Record the source and unresolved points. Consult the shared [application workflow](https://github.com/MasterToninus/Research-Statement/blob/HEAD/docs/ai/application-workflow.md).
3. Select the relevant frames from `Corpus-interview.tex`, then cross-check them against the proposal and cover prepared for this call. Verify scientific claims against CORPUS and publications, and career facts against the current CV. For 2026–2027 the generic core is CORPUS section 1 and ERC objective O1. Check both directions across the talk, proposal and cover for hypotheses, joint credits, results versus planned work, timelines and local fit. Identify a verified host group or contact when relevant and distinguish possible interactions from agreed collaborations.
4. Allocate speaking time to the main argument. Use an existing example or figure where it helps the audience follow the mathematics; place optional technical detail in backup frames. To shorten, remove whole lines before compressing retained mathematics. The author's generic drop order is numerical/discretisation, quantum algorithms, graded geometry, abstract higher Courant, algebraic/Cartan calculus, then twisted Dirac. Preserve the scope actually agreed for this interview.
5. Present only changed frames and speaker notes for substantive review, retaining LaTeX notation. Black denotes author-written or explicitly approved wording, red denotes proposed AI edits, and orange denotes exploratory AI suggestions. Keep original results and proofs grounded in the author's work. Record actual assistance, inherited material and author review in the [shared per-call AI-use matrix](https://github.com/MasterToninus/Research-Statement/blob/HEAD/docs/AI-policy-disclosure/ai-use-matrix.md). Track slide approval separately from proposal and cover approval.
6. Apply the mandatory source-header convention below to every new, edited or renamed LaTeX source, including standalone figures. Identify the event associated with each date and credit actual assistance. Compile from the documented working directory, check slides and notes for clipping and missing assets, and distinguish a successful build from a timed rehearsal.

## Git and author review

Before an authorised commit, report changes in Italian. Write the commit subject in English. Prefix predominantly AI-generated changes with `[AI] ` and interactively developed changes with `[AI-Human] `. Omit the prefix only for human-authored changes. Classify the intervention being committed, preserving the provenance of the underlying material. Apply the same convention to new squash and merge messages. Existing approvals apply only to their documented scope. Contact, submission and publication of interview material require the author's instruction.

Source policies: [Research-Statement](https://github.com/MasterToninus/Research-Statement/blob/HEAD/AGENTS.md) and [Cover-Letter](https://github.com/MasterToninus/Cover-Letter/blob/HEAD/AGENTS.md).

## Human corpus and interview-specific AI work

The author refines and expands `Corpus-interview.tex`, the editable thematic collection with no time or slide limit. Use the corpus as a read-only source when preparing an interview. A request to prepare a talk authorises selection, shortening and reordering in that talk alone. Obtain separate author instruction for changes to the corpus. Preserve meaningful variants, source comments and speaker notes.

For each actual invitation, select frames by audience, requested topics and speaking time. Distinguish speaking time from Q&A. Shorten in the call-specific copy, keep optional technical detail in backup, and indicate the planned minutes for each main section. Save the editable source as `Archive-Interview/Post-AI/YYYY-Institution-interview.tex`. Credit the corpus and record the actual AI adaptation and author review. Resolve styles, bibliography, figures and logos from the repository root. Keep all project `.sty` and `.bib` files at the root.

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
