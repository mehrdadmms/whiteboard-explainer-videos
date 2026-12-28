# Whiteboard Explainer Videos

[![Whiteboard video showing how the skill works](media/whiteboard-explainer-demo.gif)](https://github.com/mehrdadmms/whiteboard-explainer-videos/blob/main/media/whiteboard-explainer-demo.mp4)

**[▶ Watch the video with sound (56 seconds)](https://github.com/mehrdadmms/whiteboard-explainer-videos/blob/main/media/whiteboard-explainer-demo.mp4)**. It was made with this skill.

Claude Code skills that turn a topic and some notes into a finished whiteboard explainer
video. One big board is drawn while the voice talks, the camera pans between scenes, and
it zooms out at the end. Works for 16:9 videos and 9:16 shorts.

## How it works

```
topic + notes
  1. whiteboard-explainer-script    writes the script      → you approve it
  2. whiteboard-explainer-visuals   plans every drawing    → you approve it, with the cost
  3. whiteboard-explainer-video     makes icons and voice, checks the layout, renders the MP4
```

`image-prompt-enricher` is a helper that improves image prompts before icons are generated.

## Install (macOS)

You need Claude Code, Python 3, `ffmpeg`, and a Livepeer MCP server connected to Claude Code
for generating icons and narration.

```bash
cp -R skills/* ~/.claude/skills/
cd ~/.claude/skills/whiteboard-explainer-video
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

Then ask Claude Code: "make an explainer video about how DNS works".

## What's inside

| Folder | Contents |
|---|---|
| `skills/whiteboard-explainer-script` | Script method, style guide, analogy guide, shorts format, checklist |
| `skills/whiteboard-explainer-visuals` | Board format, visual rules, prompt recipes, checklist |
| `skills/whiteboard-explainer-video` | Drawing engine, layout checker, icon slicer, clip cutter, 40 reusable icons |
| `skills/image-prompt-enricher` | Image prompt helper |

A small working plan is in `skills/whiteboard-explainer-video/references/board-example.py`.

Fonts default to macOS system fonts. On another system, set `brand.fonts` in `board.json`.
