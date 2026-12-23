# youtube-summary

A Claude Code skill that downloads a YouTube video's subtitles, reads the whole transcript, and writes a detailed summary with clickable timestamps.

## What you get

- A short overview of the video's subject, main claim and conclusion
- A section per chapter, or per topic when the video has no chapters
- Key takeaways
- Tools, people and links mentioned in the video

The skill uses human-made subtitles in the spoken language when they exist, and YouTube's auto-generated captions otherwise. If a video has no captions, it says so and stops.

## Install

You need Python 3.9 or newer and [yt-dlp](https://github.com/yt-dlp/yt-dlp/wiki/Installation).

```bash
git clone https://github.com/pbrdebruijn/youtube-summary ~/.claude/skills/youtube-summary
```

To update, run `git pull` in that folder.

## Use

Paste a link and ask for a summary, or run:

```
/youtube-summary https://www.youtube.com/watch?v=aircAruvnKk
```

You can also ask a question about the video, and Claude answers that first.

The script works without Claude too. It prints the path of a timestamped transcript:

```bash
python3 scripts/transcript.py "https://www.youtube.com/watch?v=aircAruvnKk"
```

## Limits

- One video at a time, no playlists.
- It reads subtitles only, so it misses anything shown but not said.
- Auto-generated captions can be garbled, which makes the summary weaker.
- Long videos use many tokens. A 2.5-hour podcast is about 30,000 words.

## Test

```bash
python3 scripts/test_transcript.py
```
