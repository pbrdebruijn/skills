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

I recommend Claude Sonnet for detailed summaries. In a small test it matched Opus at about half the cost.

Results for a 12-minute video with clean, human-made captions:

| Model | Result | Cost |
|---|---|---|
| Opus 5.6 | No factual errors found, good coverage | About $0.44 (estimate) |
| Sonnet 5.6 | One trivial error, most complete | $0.22 |
| Haiku 5.5 | Several factual errors, some details missing | $0.015 |

Haiku is fine for deciding whether a video is worth watching, but don't rely on its details.

I also ran Sonnet on a 2.5-hour interview with auto-generated captions, about 24,600 words. It cost $0.39 and took just over 2 minutes. The check found one small overstatement and no other factual errors. Sonnet also corrected most names the captions had misspelled.

Start a new session with the model you want. In my test, a Sonnet subagent inside an Opus session cost slightly more than letting Opus write the summary there, because the subagent first had to load about 45,000 tokens of instructions and tools. Your setup may load less.

These are single runs from December 2026. Claude Opus checked the summaries against the transcripts, including its own. Costs use API list prices, and the Opus figure assumes the same token use as Sonnet. Only Sonnet was tested on the long video, and no model was tested on badly garbled captions.

## Limits

- One video at a time, no playlists.
- It reads subtitles only, so it misses anything shown but not said.
- Auto-generated captions can be garbled, which makes the summary weaker.
- Long videos use many tokens. A 2.5-hour podcast is about 30,000 words.

## Test

```bash
python3 scripts/test_transcript.py
```
