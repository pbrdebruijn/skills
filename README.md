# Skills

Agent skills I use and share. They follow the `SKILL.md` format, which Claude Code, Codex and other coding agents can read.

| Skill | What it does |
|---|---|
| [youtube-summary](skills/youtube-summary) | Summarizes a YouTube video from its subtitles, with clickable timestamps |

## Install

You need Node.js for the installer. It asks which skills you want and which tools to install them for:

```bash
npx skills add pbrdebruijn/skills
```

To skip the questions, name both:

```bash
npx skills add pbrdebruijn/skills --skill youtube-summary --agent claude-code codex --global
```

Update installed skills with `npx skills update`. Each skill's README lists what else it needs.

The installer is [vercel-labs/skills](https://github.com/vercel-labs/skills), an open source project I'm not affiliated with. It collects telemetry, which `--no-telemetry` turns off.

## License

[MIT](LICENSE)
