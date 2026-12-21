# UI styles skill

22 visual styles for Claude, from Claymorphism to Wabi-Sabi. Name a style and Claude applies it to your UI, builds a concept, or writes a brand direction, using real tokens instead of guesses.

![The same home screen rendered in Claymorphism, Cybercore, Neo-Brutalism, Scrapbook, Surrealism and Y2K styles, each with the style name as its header](docs/gallery-preview.jpg)

## The styles

Claymorphism · Cybercore · Neo-Brutalism · Scrapbook · Surrealism · Y2K Aesthetic · Pixel Art · Synthwave · Glassmorphism · Neumorphism · Bento Grid · Editorial Design · Swiss Design · Minimalism · Maximalism · Luxury Typography · Conceptual Sketch · Ethereal · Bohemian · Victorian · Cyberpunk · Wabi-Sabi

Each style file has:

- **When to use it and when not to**
- **Tokens:** colours with roles, radius, border, fonts (all free on Google Fonts)
- **Ready CSS** for cards, buttons, inputs and tags, scoped under one class
- **Component rules:** what makes the style work
- **Accessibility fixes** for that style's known problems (glass text contrast, neumorphism's invisible buttons, glitch motion)
- **Brand identity notes** and an **image prompt** for moodboards
- **Don'ts:** the clichés that make it look cheap

Every default palette passes WCAG AA for body text (4.5:1 or better). `tools/build.py` checks it on every build.

## What you can ask

- "Restyle my settings page in Neo-Brutalism"
- "Build a landing page concept in Synthwave"
- "Which style fits a meditation app for teenagers?"
- "Moodboard and brand direction for a tea shop, Wabi-Sabi"
- "Bento grid layout with a touch of Glassmorphism"
- "Show me all the styles" (opens the gallery)

It maps the style onto your existing components and Tailwind theme instead of creating new ones, and it says so when a style would hurt the task.

## What's in the repo

| Path | What it is |
|------|------------|
| `ui-styles/SKILL.md` | How Claude picks a style and applies it |
| `ui-styles/styles/*.md` | One reference file per style |
| `ui-styles/preview/gallery.html` | The same home screen in all 22 styles, each titled with its style name. Open it in a browser. |
| `ui-styles/preview/template.html` | Starter home screen for building a concept in one style |
| `tools/styles_data.py` | The source for every style. Edit here to change or add one. |
| `tools/build.py` | Rebuilds the style files and gallery and checks contrast |

## Install

### Claude Code

```bash
git clone https://github.com/uxlab-vishal/ui-styles-skill.git
mkdir -p ~/.claude/skills && cp -R ui-styles-skill/ui-styles ~/.claude/skills/
```

Start a new session. Name a style in your request, or type `/ui-styles`.

### Claude.ai and the Claude desktop app

1. Turn on code execution: **Settings**, then **Capabilities**, then **Code execution and file creation**.
2. Zip the `ui-styles` folder (the zip holds the folder, with `SKILL.md` inside).
3. Upload it from **Plugins**, **Add**, **Upload plugin**, or in the older layout **Customize**, **Skills**, **+**, **Upload a skill**.

## Add or change a style

1. Edit or add an entry in `tools/styles_data.py`.
2. Run `python3 tools/build.py`. It rewrites the style files and the gallery, and fails if any text colour drops below WCAG AA.
3. Open `ui-styles/preview/gallery.html` to check it by eye.

## Licence

Apache 2.0. See [LICENSE](LICENSE). Fonts are from Google Fonts under their own open licences.
