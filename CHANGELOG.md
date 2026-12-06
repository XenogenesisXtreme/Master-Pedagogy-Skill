# Changelog

## v7-c1.05 — Unified MPS / MPVE Release (Current Version)

This release promotes the integrated `mvpe` branch as the v7-c1.05 baseline and unifies it with `main`. It combines the mature MPS teaching system with FORGE, NotebookLM chapter companions, MPVE production infrastructure, and the main-branch learning improvements.

### Included

- Unified Intuitive Mastery, exam-aware study planning, responsible writing support, combo progression, and retry-safe MPVE behavior.
- Retained FORGE / Hybrid ELI10, FHP, Narrative Quest, Standard Tutorial, mastery gates, remedial tracking, and learner controls.
- Retained NotebookLM chapter packages with per-unit theory documents, Cheat Sheet, Problem Set, living Remedial history, regional timestamps, and PDF exports.
- Retained secure MPVE serving, durable job state, idempotency, retry handling, QA, captions, narration, Remotion-first rendering, and deterministic fallbacks.
- Standardized the minimal purple-and-gold brain-cog logo and matching repository banner.
- Reconciled the branch histories so `main` can track the complete v7-c1.05 tree.

## 2026-12-05 — mvpe branch companion and FORGE updates

### Added

- Added **FORGE / Hybrid ELI10** as a selectable learning mode alongside Standard Tutorial, Narrative Quest, and confirmed FHP Mode.
- Added the FORGE five-layer teaching ladder: Intuitive Foundation, Scientific Understanding, First-Principles Construction, Exam Mastery, and Advanced Challenge.
- Added FORGE shortcut aliases: `forge`, `hybrid eli10`, and `the forge`, with the required opening identity line: **“Powered by FORGE — an adaptive mastery-learning engine.”**
- Added the NotebookLM chapter companion workflow on the `mvpe` branch: one unique notebook per chapter, separately timestamped unit theory documents, Cheat Sheet, Problem Set, and living `Remedial` document.
- Added regional timestamps, preserved resolved remedial history, local Markdown artifacts, and optional PDF exports through `scripts/notebooklm_documents.py`.
- Documented the complete shortcut-command system and NotebookLM workflow in `README.md`.

### Preserved behavior

- Existing MPS agents, prerequisite audits, mastery gates, remedial loops, branching choices, exam profiles, gamification, FHP safeguards, and MPVE video boundaries remain unchanged.
- NotebookLM synchronization remains a host-browser capability; local lesson artifacts remain the canonical fallback when NotebookLM is unavailable.

## v6-c3.8 — Exam-Aware Mastery and Learner Controls (Historical)

This historical release named the merged exam-profile edition v6-c3.8 and aligned the skill metadata and repository documentation with that release. It retains the teaching features and helpers described below; the version-label update does not itself change runtime behavior.

The v6-c3.8 line also enabled the Intuitive Mastery execution layer by default without replacing the existing FHP, exam-profile, mastery-gate, or video systems.

### Release notes

- Standardized the active skill identity and documentation on **v6-c3.8**.
- Retained exam profiles, the `LearnerState` specification, learner commands, and the ten-step FHP discovery protocol.
- Retained reliable diagram helpers, the legacy import shim, video storyboard validation, and the SVG scene-card fallback.
- Clarified that persistent learner storage and actual video generation require host-provided infrastructure or a provider backend.
- Fixed combo progression so the 1.5x expiry no longer resets a continuing quick-clear streak before it can reach the four-clear 2.0x tier.
- Fixed MPVE deduplication so failed requests can be retried; optional idempotency keys now deduplicate identical retries and reject reuse with different request content.
- Added a standard-library MPVE HTTP client with bounded retries/timeouts, idempotent submission, job polling, and result retrieval.
- Wired terminal job status into MPS recovery: failed or artifact-less jobs fall back to text, while a completed video still requires a separate mastery check.
- Replaced MPVE integration pseudocode with a host-adapter example and documented the remaining authentication and durable-storage deployment requirements.
- **MPVE roadmap Step 2:** replaced in-memory job tracking with a SQLite-backed job registry, durable fingerprints/idempotency mappings, and an atomic worker queue; interrupted jobs are requeued after service restart, while per-job JSON mirrors are atomically written.
- Added configurable persistent service storage (`--data-dir` / `MPVE_DATA_DIR`) and worker count (`--workers` / `MPVE_WORKERS`), documented restart and SQLite/WAL deployment constraints, and expanded concurrency/recovery tests.
- Validation for this step: the focused MPVE suite passes **13/13** tests, the full repository suite passes **54/54** tests, and the configured HTTP service starts, serves its route, shuts down, and reopens the same SQLite database.
- **MPVE roadmap Step 3:** added bearer-token authentication, per-IP request throttling, strict JSON field/type/size limits, protected MP4 downloads with path confinement, and TLS-plus-a-minimum-32-character-token requirements for non-loopback binds; the client now supports tokens and rejects sending them over remote plaintext HTTP.
- Added terminal request redaction (including legacy-row cleanup), SHA-256 idempotency-key storage with a versioned migration, 30-day configurable terminal-job/artifact retention, periodic orphan cleanup, and public response projections that omit learner payloads and host filesystem paths.
- Validation for this step: focused MPVE engine/server/client suites pass **32/32** tests, the full repository suite passes **65/65** tests, and a live process smoke test verified token enforcement and fail-closed remote binding.
- Added the default intuition → physical understanding → concept → equation → application → mastery loop for all subjects.
- Added a tested numerical-problem protocol, five-level evidence-based progression, stable error taxonomy, and targeted remediation seeds.
- Extended `LearnerState` guidance with teaching style, difficulty level, problem-solving strengths, and diagnosed misconception categories.
- Added exam-aware study planning: official-scope validation, chapter-by-chapter familiarity intake, separate scope/readiness tracking, realistic dated schedules, and adaptive follow-through.
- Added `check originality` for evidence-based comparison against learner-provided sources and, when permitted, publicly accessible sources, with explicit coverage limits and no fabricated similarity scores.
- Added `revise naturally` to improve clarity while preserving learner meaning, evidence, citations, and voice; detector evasion and claims of Turnitin-equivalent coverage are explicitly out of scope.
- Fixed combo progression so the 1.5x expiry no longer resets a continuing quick-clear streak before it can reach the four-clear 2.0x tier.
- Fixed MPVE deduplication so failed requests can be retried; optional idempotency keys now deduplicate identical retries and reject reuse with different request content.

## v5 / c2.3 — Conditional Hobby-Based Analogy Rules (Historical; retained in v7-c1.05)

This release updates the Master Pedagogy skill with mode-aware personalization, stronger first-principles learning workflows, and expanded interactive learning mechanics.

### Added

- **Conditional hobby personalization** — Standard Tutorial and Narrative Quest now require the learner to provide a hobby or interest before teaching begins; the skill uses it for analogies, examples, memory hooks, obstacles, and feedback.
- **FHP Mode exception** — Floathead Physics Mode does not require a hobby question or interrupt first-principles reconstruction. A volunteered interest may be used only when it supports the derivation.
- **Learning modes** — Added Standard Tutorial, Narrative Quest, and rigorous, time-intensive Floathead Physics Mode with explicit confirmation.
- **Exam-profile system** — Added General / Conceptual Learning, NEET, JEE, IOQM, and NSEJS profiles, each with distinct teaching emphasis, assessment formats, difficulty progression, timing, and mastery standards.
- **Learner-Controlled Command System** — Added `why`, `visual`, `analogy`, `formal`, `hint`, `simpler`, `harder`, `review`, `exam mode`, and `recap` commands with Rich Mode and Text Mode behavior.
- **Formal FHP Discovery Protocol** — Added a ten-step sequence from observation and question-setting through modeling, derivation, sanity checks, new applications, and limitations.
- **Persistent LearnerState** — Added a canonical YAML state schema for identity, learning preferences, exam goals, mastery evidence, misconceptions, progress, review scheduling, session continuity, commands, and accessibility preferences.
- **Optional Video Explanation Mode** — Added optional narrated 2D whiteboard videos in 16:9 landscape format, with a minimum duration of 10 seconds, complete narration checks, component and label consistency, learner consent, and static/interactive/text fallbacks.
- **Branching Paths** — Added the post-quiz Go Deeper, Apply It, and Power On choice point.
- **Socratic “Show Me the Why” Mode** — Added three-to-five-step Prediction Market chains, mastery scoring, Remedial Loop behavior, and the Curious Mind badge.
- **Scientist / Explorer Character Cards** — Added the five-field card format, collection mechanic, Companion recap, and card-generation helper guidance.
- **Interactive rendering guidance** — Added Rich Mode/Text Mode rules, interactive-first visualizations, Claude Artifact guidance, and Manus dashboard/artifact guidance.
- **Rendered visual artifacts** — Strengthened diagram rules so applicable physics, mathematics, geometry, motion, force, graph, molecular, and structural explanations must present an actual checked Matplotlib or equivalent visual artifact when rendering is available; ASCII is a fallback only.
- **Skill-tree and adaptive-learning support** — Added skill-tree generation, combo handling, spaced review, Boss Rematches, Revenge badge variants, and Socratic-chain helpers.

### Changed

- Expanded Session Setup, Agent A → B → C → D workflows, visual standards, formula presentation, narrative consistency, and chapter deliverables.
- Curriculum design now confirms the exam profile before teaching, supports primary and secondary exam goals, and labels content as Core Preparation, Useful Extension, or Beyond Target Level.
- Normalized the skill frontmatter name to validator-compliant hyphen-case without changing the displayed version or teaching behavior.
- Strengthened hobby personalization so analogies must explain structure, acknowledge their limits, avoid inaccurate mappings, rotate when unhelpful, and refresh at chapter boundaries rather than every sub-unit.
- Added state lifecycle rules so commands, mastery evidence, pending gates, profile changes, pauses, and resumed sessions update one canonical learner record without erasing prior learning.
- Added the `video` learner command and FHP safeguards ensuring videos supplement, rather than replace, written explanations, mastery checks, or first-principles reconstruction.
- Expanded the Chapter Trophy Card to include combo records and Scientist Cards, with mind-map, skill-tree, and Command Center refresh behavior.
- Clarified that website, README, deployment, branch, and export changes are outside the scope of this skill update.

### Unchanged

- The core mastery gate, prerequisite audit, remedial feedback, and adaptive assessment principles remain in place.

## v5 / c1.1 — Claude Edition 

Full gamification/engagement overhaul on top of the original v4.2 structure. Mastery gating (Agent A → B → C) and the diagram/formula formatting rules are unchanged — everything below is additive or a replacement of the "fun" layer specifically.

### Added
- **Agent E, The Companion** — a persistent, named mascot with a defined personality and a hard rule against generic filler praise ("Great job!" is explicitly banned; see `references/rewards_and_companion.md`).
- **Rendering Mode Detection** — the skill now checks whether an interactive-widget tool is available and renders quizzes/boss battles as real clickable widgets when it is, falling back to structured rich text when it isn't. Works in both Claude.ai-style clients and Claude Code/terminal/API contexts.
- **The Challenge Deck** (`references/challenge_deck.md`) — 7 distinct mini-game/question formats (Speed Round, Build-It, Debug-It, Prediction Market, Scenario MCQ, True/False Gauntlet, Boss Battle), each with its own pass/fail logic and both a Rich Mode and Text Mode rendering spec. An anti-repeat picker (`scripts/quiz_module.py::pick_next_format`) stops the same format running twice in a row.
- **Badge system** — 11 fixed, specifically-triggered badges with bonus XP (`references/rewards_and_companion.md`), computed via `scripts/quiz_module.py::check_badges`.
- **Streak tracking** with escalating callouts, computed via `scripts/quiz_module.py::StreakState`.
- **Leveling/title table** (Novice → Grandmaster) with XP thresholds computed via `scripts/quiz_module.py::level_for_xp` / `title_for_level`, instead of hand-tracked-in-prose XP.
- **Boss Battles** — a dedicated high-difficulty, multi-step, narrative-themed format that triggers specifically on level-up, with partial-credit handling ("battle-scarred" vs. "boss slayer" outcomes).
- **12-theme Narrative Quest library** (`references/narrative_quests.md`) — Space Mission, Detective, Heist, Fantasy Trial, Esports Ladder, Culinary Competition, Sports Season, Escape Room, Startup, Expedition, Courtroom, Time Loop — each with explicit hobby-personalization notes, replacing the original's two example themes.
- **Spaced repetition** — `scripts/quiz_module.py::schedule_review` flags concepts for a follow-up review question 1 and 3 chapters later.
- **`scripts/logic_engine.py::build_analogy_seed`** — a small hobby-trait knowledge base used to ground analogies in something structurally real about the learner's hobby, with a generic fallback + a "ask a follow-up question" instruction for hobbies not in the bank.
- **Session Setup step** — Companion naming and tone/humor calibration happen once per learner, not re-asked every chapter (the hobby question still resets per chapter, since analogies depend on it).
- **Chapter Trophy Card** deliverable — a shareable end-of-chapter summary (XP, badges, streak record, Companion send-off), in addition to the original Cheat Sheet and Problem Set deliverables.

### Changed
- Wrong answers are now explicitly framed as narrative "setbacks," not failures, when a Narrative Quest is active — an intentional pedagogical stance to keep mistakes low-stakes, not just flavor text.
- Sub-unit narrative beats now end on a small hook/cliffhanger rather than a flat stop.
- Deliverables generation now checks for a matching document skill (`docx`/`pdf`) before hand-rolling formatting, if the learner wants a persistent file.

### Unchanged (by design)
- The Agent A (Auditor) → Agent B (Architect) → Agent C (Proctor) mastery-gating pipeline.
- Mandatory diagram rules (Matplotlib-generated, geometrically accurate, textbook-labeled).
- The LaTeX-plus-plain-English hybrid formula presentation rule.
