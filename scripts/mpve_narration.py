#!/usr/bin/env python3
"""Provider-neutral narration timing and audio-mux helpers for MPVE."""
from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from scripts.video_explainer import Storyboard


@dataclass(frozen=True)
class NarrationTurn:
    text: str
    start_seconds: int
    end_seconds: int
    style: str = "clear, educational, measured"


END_HOLD_SECONDS = 0.75


def build_narration_plan(storyboard: Storyboard) -> list[NarrationTurn]:
    turns: list[NarrationTurn] = []
    cursor = 0
    for scene in storyboard.scenes:
        turns.append(NarrationTurn(scene.narration, cursor, cursor + scene.duration))
        cursor += scene.duration
    return turns


def caption_words_from_plan(storyboard: Storyboard, target_duration_seconds: float | None = None) -> list[dict[str, Any]]:
    """Create scene-aligned caption timings, optionally stretched to measured TTS."""
    words: list[dict[str, Any]] = []
    storyboard_duration = sum(scene.duration for scene in storyboard.scenes)
    target_ms = round((target_duration_seconds or storyboard_duration) * 1000)
    scale = target_ms / max(1, storyboard_duration * 1000)
    cursor_ms = 0
    for scene in storyboard.scenes:
        tokens = scene.narration.split()
        scene_start = round(cursor_ms * scale)
        scene_end = round((cursor_ms + scene.duration * 1000) * scale)
        if tokens:
            span = max(1, scene_end - scene_start)
            for index, token in enumerate(tokens):
                start = scene_start + round(span * index / len(tokens))
                end = scene_start + round(span * (index + 1) / len(tokens))
                words.append({"text": token, "start_ms": start, "end_ms": max(start + 80, end)})
        cursor_ms += scene.duration * 1000
    return words


def _probe_duration(path: Path) -> float:
    result = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)], check=True, capture_output=True, text=True)
    return float(result.stdout.strip())


def mix_narration(video_path: str | Path, audio_path: str | Path, output_path: str | Path, duration_seconds: float | None = None) -> Path:
    """Mux narration without clipping it; extend the final video frame if needed."""
    if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None:
        raise RuntimeError("ffmpeg and ffprobe are required to mix narration")
    video, audio, output = Path(video_path).resolve(), Path(audio_path).resolve(), Path(output_path).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    video_duration = duration_seconds if duration_seconds is not None else _probe_duration(video)
    audio_duration = _probe_duration(audio)
    target_duration = max(video_duration, audio_duration + END_HOLD_SECONDS)
    extension = max(0.0, target_duration - video_duration)
    command = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(audio), "-filter_complex", f"[0:v]tpad=stop_mode=clone:stop_duration={extension}[v];[1:a]apad=pad_dur={END_HOLD_SECONDS},asetpts=N/SR/TB[a]", "-map", "[v]", "-map", "[a]", "-t", f"{target_duration:.3f}", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(output)]
    subprocess.run(command, check=True)
    if not output.exists() or output.stat().st_size == 0:
        raise RuntimeError("narration mix completed without producing an MP4")
    return output
