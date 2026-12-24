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

Use Claude Sonnet in Claude Code and GPT-6.2 Sol in Codex.

### Claude Code

Over four test videos, Sonnet was about as accurate as Opus, at 54% of the cost. Factual errors found, and cost per summary:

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

### Codex

I gave the same four videos to nine GPT models, plus Sonnet and Haiku for comparison. GPT-6.3 Astra and Claude Fable 5.2 were the judges again. Rank is the average place out of 11, so lower is better. Time and cost are totals for all four summaries.

| Model | Rank | Major errors found by GPT-6.3 Astra / Fable 5.2 | Time | Cost |
|---|---|---|---|---|
| GPT-6 Astra | 2.2 | 0 / 0 | 251 s | $1.45 |
| **GPT-6.2 Sol** | **2.8** | **1 / 0** | **259 s** | **$0.31** |
| GPT-6.1 Sol | 3.9 | 0 / 0 | 250 s | $0.29 |
| GPT-6.2 Astra | 4.0 | 0 / 0 | 229 s | $1.16 |
| Claude Sonnet 5.6 | 4.8 | 0 / 0 | 114 s | $0.32 |
| GPT-6.1 Terra | 6.1 | 0 / 1 | 174 s | $0.13 |
| GPT-6.3 Astra | 6.5 | 0 / 0 | 491 s | $1.50 |
| GPT-6 Sol | 7.6 | 0 / 0 | 154 s | $0.24 |
| GPT-5.6 Luna | 8.8 | 3 / 0 | 233 s | $0.03 |
| Claude Haiku 5.5 | 8.9 | 7 / 1 | 128 s | $0.02 |
| GPT-6 Luna | 9.5 | 2 / 1 | 159 s | $0.01 |

- **GPT-6.2 Sol** is the best value. Both judges put it first on the 2.5-hour video. It did worse on the garbled Dutch captions, where GPT-6.1 Sol is the safer pick at about the same price.
- **GPT-6 Astra** ranked highest, at almost five times the price.
- **GPT-6.3 Astra** wrote far too much. Its summary of the 2.5-hour video was 9,109 words.

I also ran the installed skill once in Codex with GPT-6.2 Sol, on the 12-minute video and with network access allowed, which the skill needs. It took 41 seconds. The summary had one mistyped GitHub link.

> [!NOTE]
> **How I tested.** One run per model per video, in December 2026, so small differences may be chance. Costs are measured tokens at API list prices.
>
> - In the Claude Code test, the models ran the skill itself, and its wording changed slightly between some runs. Claude Opus counted the errors against the transcripts, including its own, and knew which model wrote which summary.
> - In the Codex test, each model got the transcript and an earlier version of the skill's instructions in one prompt, without tools. Don't compare costs between the two tables, because the Claude Code runs also loaded its instructions and tools. GPT models ran at medium effort and Claude models at their default, up to four at a time.
> - The judges didn't know who wrote what, but both judged models from their own family, and GPT-6.3 Astra also ranked its own summaries.

## Limits

- One video at a time, no playlists.
- It reads subtitles only, so it misses anything shown but not said.
- Auto-generated captions can be garbled, which makes the summary weaker.
- Long videos use many tokens. A 2.5-hour podcast is about 30,000 words.

## Test

```bash
python3 scripts/test_transcript.py
```
