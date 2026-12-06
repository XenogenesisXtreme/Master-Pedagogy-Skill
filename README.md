# Master Pedagogy Skill v7-c1.05

<p align="center">
  <img src="assets/brand/mps-brain-cog-banner.png" alt="Master Pedagogy System — Powered by FORGE banner" width="100%">
  <br>
  <img src="assets/brand/mps-brain-cog-logo.png" alt="Master Pedagogy System brain-cog logo" width="112">
</p>

An adaptive, mastery-gated tutoring framework for Science, Mathematics, and technical subjects. It combines first-principles teaching with exam-aware curricula, interactive learning mechanics, narrative options, and reusable helper scripts.

The skill is designed for agent clients that can load `SKILL.md` (including Claude and Manus). **Available behavior depends on the host:** interactive widgets, cross-session persistence, rendered visuals, and generated video require supporting tools or application infrastructure.

- **Website version:** COMING SOON (or not)
- **Main instructions:** [`SKILL.md`](SKILL.md)
- **Change history:** [`CHANGELOG.md`](CHANGELOG.md)

## What it includes

- **Exam profiles:** General / Conceptual Learning, NEET, JEE, IOQM, and NSEJS, with profile-specific teaching priorities, question formats, and mastery expectations.
- **Four learning modes:** Standard Tutorial, Narrative Quest, FORGE / Hybrid ELI10, and confirmed Floathead Physics (FHP) Mode.
- **Adaptive mastery workflow:** prerequisite audits, incremental sub-units, quizzes, hints, remedial loops, support mode, and mastery gates.
- **Default Intuitive Mastery:** intuition → physical understanding → concept → equation → application → mastery, with focused micro-lessons, transparent problem solving, error diagnosis, and five evidence-based difficulty levels.
- **Exam-aware study planning:** official-scope checks, chapter-by-chapter familiarity intake, separate scope/readiness labels, and adaptive dated schedules built around the exam date.
- **Writing integrity support:** source-scoped originality review and natural-voice revision that preserves citations; not a Turnitin-equivalent scan and never detector evasion.
- **Learner controls:** a complete shortcut command system for changing explanations, visuals, difficulty, review, exam practice, video, writing support, and learning mode without bypassing mastery gates. Commands include `why`, `visual`, `analogy`, `formal`, `hint`, `simpler`, `harder`, `review`, `exam mode`, `recap`, `check originality`, `revise naturally`, `video`, and `fhp`.
- **Persistent-state specification:** a canonical `LearnerState` schema for preferences, exam goals, mastery evidence, misconceptions, review scheduling, and session continuity.
- **Gamification:** XP, levels, streaks, combos, badges, Boss Battles and Rematches, branching paths, Scientist / Explorer Cards, and spaced review.
- **Visual support:** renderer-safe Mermaid mind maps and skill trees, plus instructions to create and check actual diagrams when rendering is available.
- **Integrated video capability:** MPVE is attached to the existing MPS skill, with validated 16:9 storyboard generation, Cinematic as the default, explicit Whiteboard/Short/FHP overrides, learner-consented analogies, Remotion-first MP4 rendering, provider fallbacks, and real post-render QA.
- **NotebookLM chapter companion:** the current integration is implemented on the `mvpe` branch. It creates one unique NotebookLM notebook per chapter with separately timestamped unit-theory documents, a Cheat Sheet, a Problem Set, and a continuously updated `Remedial` document that preserves resolved weaknesses. Local Markdown remains canonical, with regional timestamps and PDF exports when the converter is available.
- **Reusable teaching workflows:** a subject-module registry with a complete Fluid Mechanics module, JSON-backed local learner-session continuity, and MPS-controlled three-error recovery orchestration.

## Exam profiles

The skill keeps the conceptual core stable while adapting how it is taught and assessed. Select a primary profile before curriculum design; secondary goals can be recorded without mixing incompatible styles in one question set.

| Profile | Emphasis | Typical assessment |
|---|---|---|
| **General / Conceptual Learning** | First principles, intuition, visual models, transfer, and real-world meaning | Explanations, worked examples, varied applications, and learner-generated questions |
| **NEET** | NCERT-aligned Biology, Chemistry, and Physics; precise terminology, diagrams, distinctions, and efficient recall | Single-best-answer MCQs, statement questions, diagram interpretation, distractor analysis, and timed practice |
| **JEE** | Mathematical modeling, derivations, multi-concept links, and rigorous problem solving | Multi-step and numerical problems, algebraic verification, and timed mixed sets |
| **IOQM** | Discovery, proof-oriented reasoning, patterns, invariants, geometry, number theory, and combinatorics | Non-routine problems, proof sketches, structured hints, counterexamples, and transfer |
| **NSEJS** | Integrated junior-science foundations across Physics, Chemistry, Biology, and Earth/space science | Mixed-subject reasoning, experiment and data interpretation, diagrams, and application questions |

Content is labeled **Core Preparation**, **Useful Extension**, or **Beyond Target Level**. Timed practice follows untimed conceptual mastery rather than replacing it.

## Learning modes and controls

- **Standard Tutorial** — direct, structured teaching with grounded analogies based on an interest the learner chooses.
- **Narrative Quest** — the same learning and mastery gates within a persistent story theme.
- **FORGE / Hybrid ELI10** — begins with **“Powered by FORGE — an adaptive mastery-learning engine.”** and progresses through Intuitive Foundation, Scientific Understanding, First-Principles Construction, Exam Mastery, and Advanced Challenge.
- **Floathead Physics (FHP)** — a rigorous, time-intensive rediscovery path. It requires explicit learner confirmation and does not require a hobby analogy. Its protocol moves from observation and question-setting through assumptions, limiting cases, modeling, derivation, checks, application, and limitations.

### Shortcut commands

Commands are case-insensitive. They change the current presentation or learning route, but never bypass prerequisite audits, remedial work, mastery evidence, safety boundaries, or exam-profile requirements.

| Shortcut | Action |
|---|---|
| `why` | Enter Socratic “Show Me the Why” mode and expose the reasoning chain. |
| `visual` | Request a precise diagram, graph, interactive model, or visual walkthrough. |
| `analogy` | Explain the concept through the learner’s current hobby or chosen interest when the mapping is accurate and consented. |
| `formal` | Give the rigorous scientific, mathematical, logical, or technical formulation. |
| `hint` | Give the next useful hint without immediately revealing the answer. |
| `simpler` | Enter Support Mode with a smaller step, simpler language, and a new representation. |
| `harder` | Increase difficulty while preserving the same learning objective and only when appropriate. |
| `review` | Start retrieval practice from the spaced-review queue or current fragile concepts. |
| `exam mode` | Apply the selected exam profile’s timed assessment style. |
| `recap` | Summarize the current concept tree, known gaps, progress, and next action. |
| `forge`, `hybrid eli10`, `the forge` | Select FORGE / Hybrid ELI10 mode and begin with the required FORGE identity line. |
| `fhp`, `floathead physics` | Request FHP mode; the skill asks for explicit confirmation before beginning. |
| `video` | Offer an optional Cinematic video explanation when motion or sequencing materially improves understanding. |
| `video whiteboard` | Request the optional Whiteboard video style. |
| `video short` | Request the optional Short video style. |
| `video fhp` | Request the optional FHP video style, subject to the completed written-derivation gate. |

The mode selector presents **Standard Tutorial**, **Narrative Quest**, **FORGE / Hybrid ELI10**, and **FHP** as separate choices. Selecting FORGE does not remove or replace any other mode. Video commands are optional supplements and never replace written teaching or a mastery check.

For writing support, `check originality` compares a draft only with sources that are actually available (learner-provided materials and, when permitted, public web sources); `revise naturally` improves clarity while preserving the learner's meaning, evidence, and voice. Neither command claims exhaustive database coverage or helps bypass detection systems.

## LearnerState and persistence

`SKILL.md` defines one canonical `LearnerState` containing identity and learning preferences, exam goals, topic progress, mastery evidence, misconceptions, review queues, rewards, accessibility preferences, and pending session choices.

**The schema is a specification, not a storage service.** A host application must provide a database, file, session store, or equivalent mechanism to persist it between sessions. The skill keeps demonstrated conceptual mastery separate from XP, badges, and narrative progress.

## NotebookLM chapter companion

The NotebookLM feature is integrated in the repository’s **`mvpe` branch**. At the beginning of each new chapter, the host prompts the learner to connect NotebookLM through an authenticated browser session. If login or verification is required, the learner completes it in the browser; credentials and one-time codes are never stored in the skill state or lesson files.

Each chapter receives its own uniquely named notebook. The source set contains:

- one separately timestamped theory document per unit, containing only the theory actually explained and checked diagrams;
- a timestamped chapter Cheat Sheet;
- a timestamped chapter Problem Set; and
- one living document named `Remedial`.

The `Remedial` document is updated after every diagnosed mistake with the regional timestamp, concept, observed error, weakness diagnosis, remedial note, and two practice questions. When the learner later demonstrates mastery, the entry is marked **RESOLVED** with evidence and retained rather than deleted. A later mistake creates a new entry. NotebookLM synchronization is attempted continuously after sub-units and at chapter completion, while local Markdown artifacts remain available if the browser or NotebookLM is unavailable. PDF exports are produced when `manus-md-to-pdf` is available.

## What is implemented in this repository

| Component | Implemented capability | Boundary |
|---|---|---|
| [`scripts/logic_engine.py`](scripts/logic_engine.py) | Analogy seeds, Core Truth formatting, FHP mode resolution/details, deterministic Mermaid mind maps and skill trees, Scientist Card helpers | Exam-specific curriculum behavior and learner-state persistence are directed by `SKILL.md`; this module does not implement a full tutoring application |
| [`script/logic_engine.py`](script/logic_engine.py) | Compatibility shim for older singular-path imports | Delegates to the canonical `scripts/` implementation |
| [`scripts/quiz_module.py`](scripts/quiz_module.py) | XP, levels, streaks, badges, combo, challenge-format, review, and Socratic helpers | The host/agent orchestrates the session and stores learner state |
| [`scripts/learning_protocol.py`](scripts/learning_protocol.py) | Intuitive Mastery sequence, eight-step numerical-problem protocol, five-level progression, error taxonomy, and remediation seeds | Deterministic contract; the host supplies learner responses and persists state |
| [`scripts/video_explainer.py`](scripts/video_explainer.py) | Provider-neutral storyboard construction and validation; deterministic SVG scene cards and a manifest as a fallback | Lesson planning contract; rendering is handled by the hybrid adapter |
| [`scripts/hybrid_video.py`](scripts/hybrid_video.py) | Remotion-first Cinematic MP4 renderer; deterministic Pillow/FFmpeg fallback; hosted adapter hook; SVG fallback | Remotion requires Node dependencies; local output may be silent when narration/TTS is unavailable |
| [`scripts/pedagogy_modules.py`](scripts/pedagogy_modules.py) | Reusable subject-module registry and complete Fluid Mechanics routes | The host still owns learner state and mastery decisions |
| [`scripts/mps_state.py`](scripts/mps_state.py) | JSON-backed learner-session state store | Durable cross-conversation persistence requires a configured host store |
| [`scripts/intervention_orchestrator.py`](scripts/intervention_orchestrator.py) | Three-error recovery orchestration with MPS-owned video decisions, stable request keys, and failure-to-text routing | MPS decides whether video is appropriate; no hosted plugin deployment is included |
| [`scripts/mpve_client.py`](scripts/mpve_client.py) | Standard-library HTTP adapter with bounded retries, job polling, result retrieval, and timeout/failure exceptions | Configure the host URL; public deployments still need authentication and durable storage |
| [`scripts/mpve_narration.py`](scripts/mpve_narration.py) | Scene-aligned narration turns and duration-aware FFmpeg audio muxing | A host supplies the TTS provider; API credentials remain server-side |
| [`scripts/video_pipeline.py`](scripts/video_pipeline.py) | Runnable rolling-bodies demo using the Remotion-first provider order | Requires Node/Remotion, Python Pillow, FFmpeg, and ffprobe for the full path |
| [`scripts/production_manifest.py`](scripts/production_manifest.py) | OpenMontage-inspired staged production manifest, provider decision log, and quality-gate contract | Reimplemented locally; no OpenMontage AGPL source is imported |
| [`scripts/notebooklm_documents.py`](scripts/notebooklm_documents.py) | Creates timestamped per-unit Markdown, chapter artifacts, append-only remedial records, and optional PDF exports for the NotebookLM companion | NotebookLM synchronization is performed by the authenticated host browser; local Markdown remains canonical |
| [`references/notebooklm_workflow.md`](references/notebooklm_workflow.md) | Notebook identity, browser connection, tab organization, continuous synchronization, timestamp, and remedial-history rules | Requires a host with browser access for live NotebookLM synchronization |
| [`tests/`](tests/) | Unit tests for diagram/FHP helpers and storyboard/fallback behavior | Run with the command below |

## Quick start

Read [`SKILL.md`](SKILL.md) first. For a new topic, the intended flow is:

1. Initialize or resume learner state; choose an exam profile, subject, and one of **Standard Tutorial**, **Narrative Quest**, **FORGE / Hybrid ELI10**, or **FHP**.
2. When an exam syllabus and date are supplied, verify official scope, collect chapter familiarity, and build the dated study route using [`references/exam_planning_workflow.md`](references/exam_planning_workflow.md). Otherwise, for a new chapter connect NotebookLM and select the learner’s regional IANA timezone for timestamps.
3. Audit prerequisites and agree on the learning route.
4. Teach one sub-unit at a time, using appropriate visualizations and examples.
5. Update the per-unit theory document and synchronize the chapter notebook after each sub-unit.
6. Assess mastery, give hints or a remedial loop when needed, then offer the learner a branching choice.
7. Record evidence and progress; update `Remedial`, schedule review, and refresh the concept/skill maps.

Every subject uses Intuitive Mastery by default. Keep a unit small: introduce one observation, explain the concrete mechanism, formalize it, apply it, and ask for mastery evidence. For substantial numerical questions, use the eight-step problem-solving protocol and diagnose the reasoning error before remediation.

For local helper use:

```python
from scripts.logic_engine import generate_mindmap, generate_skill_tree, fhp_mode_details

print(fhp_mode_details())
print(generate_mindmap("Rotational Mechanics", ["Linear Dynamics"], ["Torque", "Angular Momentum"]))
```

To build an optional video storyboard and static fallback scene cards:

```python
from scripts.video_explainer import build_storyboard, render_static_fallback

storyboard = build_storyboard(
    topic="Newton's Second Law",
    objective="Relate net force, mass, and acceleration.",
    narration="Observe the motion. Define the variables. Derive the relationship. Check the units.",
    mastery_check="Predict how acceleration changes when net force doubles.",
    equations=["F = ma"],
    derived=True,
)
render_static_fallback(storyboard, "build/video-scenes")
```

To render a credit-free local-first Cinematic MP4, use the hybrid demo:

```bash
python scripts/video_pipeline.py \
  --output build/video-demo/rolling-bodies-hybrid.mp4 \
  --duration 30 \
  --learner-interest "coding and game development"
```

The provider order is **Remotion Cinematic renderer → deterministic local renderer → optional hosted adapter → checked SVG fallback**. Remotion produces a playable 16:9 H.264 MP4 with textbook equations and scene-specific physics visuals; the local renderer remains the deterministic fallback. Narration is optional and may be attached by a configured host; if it is unavailable, the local output remains valid without narration rather than failing the lesson. The command also writes a `.production.json` artifact containing the stage contract, selected provider, required tools, and quality gates, plus a `.manifest.json` render result.

The architecture follows useful OpenMontage patterns—staged artifacts, explicit provider routing, render reports, and post-render QA—but is implemented independently so this repository does not absorb OpenMontage's AGPL code or licensing obligations.

Video storyboards default to `style="cinematic"`, enforce `aspect_ratio="16:9"`, and accept any positive whole-number duration up to `MPVE_MAX_DURATION_SECONDS` (600 seconds by default). Longer requests add teaching scenes instead of stretching a short clip. The video module infers a suitable profile from the topic when `exam_profile` is omitted; this is a presentation choice and does not replace full curriculum profile selection. If a learner has provided an interest, pass it as `learner_interest` and set `analogy_consent=True` only after asking permission to use it. FHP video storyboards require `derived=True` so a video supplements a completed written derivation rather than replacing it.

### MPVE HTTP service

The MPVE service persists job state and its worker queue in SQLite, with generated artifacts stored under the configured data directory. It supports bearer authentication, rate/body/schema limits, TLS-required non-loopback binds, protected MP4 downloads, terminal-data redaction, and automatic artifact retention. Start a local instance with `python scripts/mpve_server.py --data-dir /srv/mpve --workers 2`; see the [MPVE API and deployment guide](docs/mpve-api.md) for the production configuration and storage constraints.

## Installation and activation

Clone the repository:

```bash
git clone https://github.com/XenogenesisXtreme/Master-Pedagogy-Skill.git
cd Master-Pedagogy-Skill
```

Install or attach the skill according to your agent client's skill-directory or project-instructions workflow. The skill is intended to activate when a learner asks to study, learn, understand, review, or prepare for an exam. The host must support any optional interactive or media tools the session uses.

## Tests

The current tests use Python's standard library `unittest` runner:

```bash
python -m unittest discover -s tests -v
```

## Feature-retention audit

The `MPS-V5-c2.4-Exam-Profiles` branch was merged into `main`. The exam branch's skill instructions, helper modules, tests, and brand assets are present on `main`. The compared file trees differed only in `README.md` and `CHANGELOG.md`; the newer main-branch documentation edits were retained. This README now documents the merged feature set and clarifies which capabilities are specifications or provider-dependent rather than standalone runtime services.

## License and credit

MIT — see [`LICENSE`](LICENSE). This project builds on the original Master Pedagogy framework and preserves its prerequisite-audit and mastery-gating approach while adding adaptive learning modes, exam-aware guidance, and gamification.

## Acknowledgments

Thanks to Matt Abate for identifying and reporting the unreachable `ComboState` 2.0× tier and the MPVE failed-job retry issue on November 18, 2026. See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for details.
