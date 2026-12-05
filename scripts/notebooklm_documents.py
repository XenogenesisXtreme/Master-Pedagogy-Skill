#!/usr/bin/env python3
"""Create and maintain chapter artifacts for the NotebookLM companion workflow.

The script is deliberately local-first: Markdown is the canonical source, JSON is
used for the append-only remedial ledger, and PDF export is attempted through the
Manus utility when it is available. NotebookLM synchronization remains a browser
operation owned by the host skill.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def now(tz_name: str) -> datetime:
    try:
        return datetime.now(ZoneInfo(tz_name))
    except ZoneInfoNotFoundError as exc:
        raise SystemExit(f"Unknown IANA timezone: {tz_name}") from exc


def stamp(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def slug(value: str) -> str:
    return "-".join("".join(c.lower() if c.isalnum() else " " for c in value).split()) or "untitled"


def paths(root: Path) -> dict[str, Path]:
    return {"units": root / "units", "pdf": root / "pdf", "ledger": root / "remedial_ledger.json"}


def export_pdf(md: Path, out: Path) -> bool:
    tool = shutil.which("manus-md-to-pdf")
    if not tool:
        return False
    out.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([tool, str(md), str(out)], capture_output=True, text=True)
    return result.returncode == 0 and out.exists()


def init_chapter(args: argparse.Namespace) -> None:
    root = Path(args.root)
    p = paths(root)
    p["units"].mkdir(parents=True, exist_ok=True)
    p["pdf"].mkdir(parents=True, exist_ok=True)
    if not p["ledger"].exists():
        p["ledger"].write_text("[]\n", encoding="utf-8")
    ts = now(args.timezone)
    manifest = {
        "chapter": args.chapter,
        "chapter_slug": slug(args.chapter),
        "timezone": args.timezone,
        "created_at": stamp(ts),
        "updated_at": stamp(ts),
        "notebook_name": f"MPS — {args.chapter} — {ts.strftime('%Y-%m-%d')}",
        "document_policy": "one timestamped theory document per unit plus timestamped cheat sheet, problem set, and Remedial ledger",
    }
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(root)


def read_manifest(root: Path) -> dict:
    path = root / "manifest.json"
    if not path.exists():
        raise SystemExit(f"Missing manifest: initialize the chapter first ({path})")
    return json.loads(path.read_text(encoding="utf-8"))


def touch_manifest(root: Path, ts: str) -> None:
    manifest = read_manifest(root)
    manifest["updated_at"] = ts
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def write_unit(args: argparse.Namespace) -> None:
    root = Path(args.root)
    manifest = read_manifest(root)
    ts = now(manifest["timezone"])
    content = Path(args.content_file).read_text(encoding="utf-8")
    title = args.title
    body = f"# {title}\n\n**Chapter:** {manifest['chapter']}  \n**Unit ID:** {args.unit_id}  \n**Last updated:** {stamp(ts)} ({manifest['timezone']})\n\n{content.rstrip()}\n"
    md = paths(root)["units"] / f"{args.unit_id}-{slug(title)}-{ts.strftime('%Y-%m-%d')}.md"
    md.parent.mkdir(parents=True, exist_ok=True)
    md.write_text(body, encoding="utf-8")
    pdf = paths(root)["pdf"] / (md.stem + ".pdf")
    pdf_ok = export_pdf(md, pdf)
    print(json.dumps({"markdown": str(md), "pdf": str(pdf) if pdf_ok else None, "updated_at": stamp(ts)}))
    touch_manifest(root, stamp(ts))


def render_remedial(root: Path, entries: list[dict], manifest: dict) -> Path:
    lines = [
        f"# Remedial — {manifest['chapter']}",
        "",
        f"**Last updated:** {manifest['updated_at']} ({manifest['timezone']})",
        "",
        "This document preserves every diagnosed weakness and its resolution history. Resolved entries remain visible.",
        "",
    ]
    for i, entry in enumerate(entries, 1):
        lines += [
            f"## {i}. {entry['concept']} — {entry['status'].upper()}",
            f"**Entry ID:** {entry['id']}  ",
            f"**Recorded:** {entry['recorded_at']} ({manifest['timezone']})  ",
            f"**Error category:** {entry['error_category']}",
            "",
            f"**Learner response / observed mistake:** {entry['wrong_attempt']}",
            "",
            f"**Weakness diagnosis:** {entry['weakness']}",
            "",
            f"**Remedial note:** {entry['remedial_note']}",
            "",
            "### Practice questions",
        ]
        lines += [f"{n}. {q}" for n, q in enumerate(entry["practice_questions"], 1)]
        if entry["status"] == "resolved":
            lines += ["", f"**Resolved:** {entry['resolved_at']} ({manifest['timezone']}) — {entry['resolution_evidence']}"]
        lines += ["", "---", ""]
    md = root / "Remedial.md"
    md.write_text("\n".join(lines), encoding="utf-8")
    export_pdf(md, paths(root)["pdf"] / "Remedial.pdf")
    return md


def add_remedial(args: argparse.Namespace) -> None:
    root = Path(args.root)
    manifest = read_manifest(root)
    ts = now(manifest["timezone"])
    ledger_path = paths(root)["ledger"]
    entries = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.exists() else []
    entry = {
        "id": f"{ts.strftime('%Y%m%dT%H%M%S')}-{len(entries)+1:03d}",
        "concept": args.concept,
        "recorded_at": stamp(ts),
        "status": "open",
        "error_category": args.error_category,
        "wrong_attempt": args.wrong_attempt,
        "weakness": args.weakness,
        "remedial_note": args.remedial_note,
        "practice_questions": args.practice,
        "resolved_at": None,
        "resolution_evidence": None,
    }
    entries.append(entry)
    ledger_path.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    touch_manifest(root, stamp(ts))
    manifest = read_manifest(root)
    md = render_remedial(root, entries, manifest)
    pdf_path = paths(root)["pdf"] / "Remedial.pdf"
    print(json.dumps({"entry_id": entry["id"], "markdown": str(md), "pdf": str(pdf_path) if pdf_path.exists() else None}))


def resolve_remedial(args: argparse.Namespace) -> None:
    root = Path(args.root)
    manifest = read_manifest(root)
    ts = now(manifest["timezone"])
    ledger_path = paths(root)["ledger"]
    entries = json.loads(ledger_path.read_text(encoding="utf-8"))
    for entry in entries:
        if entry["id"] == args.entry_id:
            entry["status"] = "resolved"
            entry["resolved_at"] = stamp(ts)
            entry["resolution_evidence"] = args.evidence
            break
    else:
        raise SystemExit(f"Unknown remedial entry: {args.entry_id}")
    ledger_path.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    touch_manifest(root, stamp(ts))
    manifest = read_manifest(root)
    md = render_remedial(root, entries, manifest)
    pdf_path = paths(root)["pdf"] / "Remedial.pdf"
    print(json.dumps({"entry_id": args.entry_id, "markdown": str(md), "pdf": str(pdf_path) if pdf_path.exists() else None}))


def add_static(args: argparse.Namespace, kind: str) -> None:
    root = Path(args.root)
    manifest = read_manifest(root)
    ts = now(manifest["timezone"])
    content = Path(args.content_file).read_text(encoding="utf-8")
    title = args.title
    md = root / f"{slug(title)}-{kind}-{ts.strftime('%Y-%m-%d')}.md"
    md.write_text(f"# {title}\n\n**Chapter:** {manifest['chapter']}  \n**Last updated:** {stamp(ts)} ({manifest['timezone']})\n\n{content.rstrip()}\n", encoding="utf-8")
    pdf = paths(root)["pdf"] / (md.stem + ".pdf")
    touch_manifest(root, stamp(ts))
    pdf_ok = export_pdf(md, pdf)
    print(json.dumps({"markdown": str(md), "pdf": str(pdf) if pdf_ok else None}))


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    i = sub.add_parser("init"); i.add_argument("--root", required=True); i.add_argument("--chapter", required=True); i.add_argument("--timezone", required=True); i.set_defaults(func=init_chapter)
    u = sub.add_parser("unit"); u.add_argument("--root", required=True); u.add_argument("--unit-id", required=True); u.add_argument("--title", required=True); u.add_argument("--content-file", required=True); u.set_defaults(func=write_unit)
    r = sub.add_parser("remedial"); r.add_argument("--root", required=True); r.add_argument("--concept", required=True); r.add_argument("--error-category", required=True); r.add_argument("--wrong-attempt", required=True); r.add_argument("--weakness", required=True); r.add_argument("--remedial-note", required=True); r.add_argument("--practice", nargs=2, required=True); r.set_defaults(func=add_remedial)
    x = sub.add_parser("resolve"); x.add_argument("--root", required=True); x.add_argument("--entry-id", required=True); x.add_argument("--evidence", required=True); x.set_defaults(func=resolve_remedial)
    for kind in ("cheat-sheet", "problem-set"):
        s = sub.add_parser(kind); s.add_argument("--root", required=True); s.add_argument("--title", required=True); s.add_argument("--content-file", required=True); s.set_defaults(func=lambda a, k=kind: add_static(a, k))
    return p


if __name__ == "__main__":
    args = parser().parse_args()
    args.func(args)
