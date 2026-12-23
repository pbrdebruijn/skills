# youtube-summary

An agent skill that downloads a YouTube video's subtitles, reads the whole transcript, and writes a detailed summary with clickable timestamps.

## What you get

- A short overview of the video's subject, main claim and conclusion
- A section per chapter, or per topic when the video has no chapters
- Key takeaways
- Tools, people and links mentioned in the video

The skill uses human-made subtitles in the spoken language when they exist, and YouTube's auto-generated captions otherwise. If a video has no captions, it says so and stops.

## Install

You need Python 3.9 or newer and [yt-dlp](https://github.com/yt-dlp/yt-dlp/wiki/Installation).

```bash
npx skills add pbrdebruijn/skills --skill youtube-summary
```

## Use

Paste a link and ask for a summary, or run:

```
/youtube-summary https://www.youtube.com/watch?v=aircAruvnKk
```

You can also ask a question about the video, and the agent answers that first.

The script also works on its own. It prints the path of a timestamped transcript:

```bash
python3 scripts/transcript.py "https://www.youtube.com/watch?v=aircAruvnKk"
```

## Which model to use

I recommend Claude Sonnet. Over four test videos it was about as accurate as Opus, at 54% of the cost.

Factual errors found, and cost per summary:

| Video | Opus 5.6 | Sonnet 5.6 | Haiku 5.5 |
|---|---|---|---|
| 12 min, human-made captions | 1 small, $0.46 | 1 trivial, $0.22 | Several, $0.015 |
| 21 min, auto-captions, many dates and numbers | None, $0.39 | None, $0.25 | 1 small, $0.017 |
| 2.5 hours, auto-captions | None, $0.67 | 1 small, $0.36 | At least 6, $0.078 |
| 4 min, badly garbled Dutch auto-captions | 1, $0.34 | None, $0.16 | 1 that reversed the meaning, $0.011 |
| **Total cost** | **$1.85** | **$0.99** | **$0.12** |

- **Sonnet** is the default choice, including for long videos and poor captions.
- **Opus** is worth considering for long videos when you want the most detail. Its 2.5-hour summary was the most complete of the three.
- **Haiku** is fine for deciding whether a video is worth watching. Don't rely on its details, especially for long videos. There it mixed up the host and the guest, and added claims nobody made.

Start a new session with the model you want. Most of the cost of a short video is loading about 45,000 tokens of instructions and tools, so a Sonnet subagent inside an Opus session saves little or nothing. Your setup may load less.

Two other models, GPT-6.3 Astra and Claude Fable 5.2, then ranked the three summaries of each video without knowing who wrote them. Haiku came last on all four videos with both judges. Opus and Sonnet each took four of the eight first places.

The Sonnet summary they ranked for the 2.5-hour video had help from Fable 5.2 through Claude Code's advisor tool. The table shows a later run without that help, which the judges did not see. Leaving that video out, Sonnet took four first places and Opus two.

These are single runs from December 2026, so small differences may be chance. For the error counts in the table, Claude Opus checked every summary against its transcript, including its own, and knew which model wrote which. Costs are measured tokens at API list prices. The skill's wording changed slightly between some runs.

## Limits

- One video at a time, no playlists.
- It reads subtitles only, so it misses anything shown but not said.
- Auto-generated captions can be garbled, which makes the summary weaker.
- Long videos use many tokens. A 2.5-hour podcast is about 30,000 words.

## Test

```bash
python3 scripts/test_transcript.py
```
