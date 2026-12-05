# NotebookLM companion workflow

Use this workflow whenever Master Pedagogy is invoked in a Manus session. It is a companion record, not a replacement for `LearnerState` or the in-chat mastery gate.

## Connection gate

At the start of every new chapter, prompt the learner:

> “To keep a chapter-specific study notebook with timestamped theory, diagrams, a cheat sheet, a problem set, and evolving remedial notes, connect NotebookLM. I’ll use the authenticated browser session; if Google asks for sign-in or verification, complete it in the browser. Do not send passwords or one-time codes in chat.”

Open NotebookLM through the authenticated Manus browser. Use a dedicated browser tab group for the active chapter when tab-group controls are available; keep NotebookLM, the local artifact folder, and the active lesson context together. If tab groups are unavailable, use clearly named tabs and do not claim that a tab group was created. Never request or store credentials in `LearnerState`, Markdown, JSON, or prompts. If login is required, ask the learner to complete it in the browser takeover flow.

Do not block teaching forever if NotebookLM is unavailable. Create and maintain the local Markdown/PDF package, tell the learner that synchronization is pending, and retry at the next safe checkpoint.

## Notebook identity and documents

Create exactly one new NotebookLM notebook per new chapter. Use a stable name such as `MPS — [Chapter] — [local date]`. Never reuse another chapter’s notebook. Add or update these sources/documents:

1. One theory document per unit, never one giant theory document. Name it `Unit [number] — [title] — [local date]`. It contains only theory actually explained, definitions, equations with Plain English translations, worked reasoning, assumptions, limitations, and generated diagrams. Do not put quiz questions, answer keys, learner Q&A, XP, or chat transcript into theory documents.
2. A timestamped `Cheat Sheet — [chapter] — [local date]` containing key definitions, Core Truths, formulas, assumptions, diagrams or diagram links, and concise memory hooks.
3. A timestamped `Problem Set — [chapter] — [local date]` containing the chapter’s graduated practice problems. Do not include the learner’s answer history in this document.
4. A living document named exactly `Remedial — [chapter]`. It records every wrong answer or diagnosed weakness with a regional timestamp, concept, observed mistake, error category, weakness diagnosis, remedial note, and exactly two fresh practice questions. Preserve resolved entries; mark them `RESOLVED` with resolution evidence and timestamp instead of deleting them. A later mistake creates a new open entry, even if it concerns a previously resolved concept.

The local canonical package should mirror this structure: `manifest.json`, `units/*.md`, `Cheat Sheet-*.md`, `Problem Set-*.md`, `Remedial.md`, `remedial_ledger.json`, and `pdf/*.pdf`. Use `scripts/notebooklm_documents.py` for deterministic timestamps, append-only remedial state, and PDF attempts.

## Continuous update checkpoints

Update the active unit document immediately after each meaningful explanatory beat, including diagrams once they are rendered and checked. Update `Remedial.md` immediately after an incorrect answer is diagnosed, after the remedial practice result, and after later evidence resolves or reopens a weakness. Update the cheat sheet and problem set when the chapter’s content changes or the chapter closes. Synchronize changed sources to NotebookLM after each sub-unit and again at chapter completion; do not wait for a single end-of-session export.

A wrong answer must first update `LearnerState.mastery.misconceptions` and the remedial ledger, then trigger the existing Remedial Loop. A correct remedial response does not erase the original error; it adds resolution evidence and may lower the concept’s active weakness while preserving history.

## Regional timestamps

Use the learner’s explicitly selected IANA timezone. If none has been selected, ask once at setup; for a learner in India, the likely default is `Asia/Kolkata`, but do not silently assume a region for another learner. Put the full ISO-8601 timestamp and timezone identifier in document metadata and every remedial entry. Filenames may use the local calendar date (`YYYY-MM-DD`), while document bodies use the full regional timestamp.

## Browser synchronization protocol

1. Confirm the chapter notebook identity and local package manifest.
2. Open the chapter’s NotebookLM notebook in the authenticated browser tab group.
3. Create the missing source documents or replace the matching source with the latest local Markdown/PDF content. Prefer Markdown as the editable canonical source and attach PDFs when the learner wants print-ready copies.
4. Verify that the source list contains the per-unit documents, Cheat Sheet, Problem Set, and exactly one Remedial document.
5. Continue the lesson only after the local write succeeds; if the browser operation fails, retain the local package and report synchronization as pending.

Do not expose credentials, use NotebookLM’s generated answers as proof of mastery, or allow synchronization failure to bypass a mastery gate.
