#!/usr/bin/env python3
"""Download a YouTube video's subtitles and write a timestamped transcript."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

BLOCK_SECONDS = 30


def pick_track(info):
    """Return (language key, is_auto, label), or None when there are no captions."""
    manual = [k for k in info.get("subtitles") or {} if k != "live_chat"]
    auto = info.get("automatic_captions") or {}
    # Keys without "-orig" are mostly machine translations of the "-orig" track.
    # Auto-dubbed videos have one "-orig" track per dub, so match the spoken language.
    origs = [k for k in auto if k.endswith("-orig")]
    spoken = info.get("language") or (origs[0] if origs else "").removesuffix("-orig")
    base = spoken.split("-")[0]
    orig = next((k for k in origs if k.split("-")[0] == base), None)

    if base:
        same = [k for k in manual if k.split("-")[0] == base]
        if same:
            key = next((k for k in (spoken, base) if k in same), same[0])
            return key, False, "human-made"
    if orig:
        return orig, True, "auto-generated"
    for key in (spoken, base):
        if key and key in auto:
            return key, True, "auto-generated"
    if manual:
        key = next((k for k in manual if k.split("-")[0] == "en"), manual[0])
        note = f"translated from {spoken}" if spoken else "spoken language unknown"
        return key, False, f"human-made, {note}"
    return None


def clock(seconds):
    minutes, sec = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02}:{sec:02}" if hours else f"{minutes}:{sec:02}"


def stamp(seconds):
    return f"[{clock(seconds)} t={int(seconds)}]"


def render(events, chapters):
    """Join caption events into timestamped blocks, with chapter headings between."""
    pending = list(chapters or [])
    lines, words, start = [], [], 0

    def flush():
        if words:
            lines.append(f"{stamp(start)} {' '.join(words)}")
            words.clear()

    for event in events:
        text = " ".join("".join(s.get("utf8", "") for s in event.get("segs") or []).split())
        if not text:
            continue
        at = event.get("tStartMs", 0) / 1000
        while pending and pending[0]["start_time"] <= at:
            flush()
            chapter = pending.pop(0)
            lines.append(f"\n## {chapter['title']} {stamp(chapter['start_time'])}")
        if words and at - start >= BLOCK_SECONDS:
            flush()
        if not words:
            start = at
        words.append(text)
    flush()
    return "\n".join(lines)


def yt_dlp(*args):
    try:
        result = subprocess.run(
            ["yt-dlp", "--ignore-config", "--skip-download", "--no-playlist", *args],
            capture_output=True, text=True,
        )
    except FileNotFoundError:
        sys.exit("yt-dlp is not installed. See https://github.com/yt-dlp/yt-dlp/wiki/Installation")
    if result.returncode:
        sys.exit(f"yt-dlp failed:\n{result.stderr.strip()}\nIf this is an extraction error, update yt-dlp.")
    return result.stdout


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: transcript.py <youtube-url>")
    info = json.loads(yt_dlp("--dump-single-json", "--", sys.argv[1]))
    if info.get("_type") == "playlist":
        sys.exit("This is a playlist or channel. Pass the URL of one video.")
    track = pick_track(info)
    if not track:
        sys.exit("This video has no subtitles or auto-generated captions.")
    key, is_auto, label = track

    out = Path(tempfile.mkdtemp(prefix="youtube-summary-"))
    (out / "info.json").write_text(json.dumps(info), encoding="utf-8")
    yt_dlp(
        "--load-info-json", str(out / "info.json"),
        "--write-auto-subs" if is_auto else "--write-subs",
        "--sub-langs", key, "--sub-format", "json3", "-o", str(out / "captions"),
    )
    files = list(out.glob("captions*.json3"))
    if not files:
        sys.exit(f"yt-dlp did not deliver the '{key}' captions.")
    body = render(json.loads(files[0].read_text(encoding="utf-8"))["events"], info.get("chapters"))
    if not body:
        sys.exit(f"The '{key}' captions are empty.")

    date = info.get("upload_date") or ""
    header = "\n".join([
        f"Title: {info.get('title')}",
        f"Channel: {info.get('channel') or info.get('uploader')}",
        f"Duration: {clock(info.get('duration') or 0)}",
        f"Uploaded: {date[:4]}-{date[4:6]}-{date[6:]}" if date else "Uploaded: unknown",
        f"URL: https://youtu.be/{info['id']}",
        f"Captions: {key} ({label})",
    ])
    path = out / "transcript.txt"
    text = (
        f"{header}\n\nDESCRIPTION\n{info.get('description') or ''}\n\n"
        f"TRANSCRIPT\n{body}\n\nEND OF TRANSCRIPT\n"
    )
    path.write_text(text, encoding="utf-8")
    print(f"{header}\nWords: {len(body.split())}\nLines: {text.count(chr(10))}\nTranscript: {path}")


if __name__ == "__main__":
    main()
