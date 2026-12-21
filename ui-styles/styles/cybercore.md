# Cybercore

Also called: cyber core, web core, early internet

Early internet tech chaos: acid green, terminal text, wireframe globes, chrome and glitches.

**Use for:** Music, fashion drops, events, developer culture, campaign pages, Gen Z brands.  
**Avoid for:** Healthcare, banking, older audiences, anything that needs calm trust.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#07090A` |
| `--surface` | `#0E1412` |
| `--text` | `#DFFFE0` |
| `--muted` | `#8FBF92` |
| `--accent` | `#39FF14` |
| `--on-accent` | `#041004` |
| `--accent-2` | `#00E5FF` |
| `--border` | `#39FF14` |
| `--radius` | `0px` |
| Heading font | Space Mono (Google Fonts) |
| Body font | Space Mono (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 18.5:1, pass
- text on surface: 17.3:1, pass
- muted text on background: 9.5:1, pass
- button text on accent: 14.3:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #07090A;
  --surface: #0E1412;
  --text: #DFFFE0;
  --muted: #8FBF92;
  --accent: #39FF14;
  --on-accent: #041004;
  --accent-2: #00E5FF;
  --border: #39FF14;
  --radius: 0px;
  --font-head: 'Space Mono', system-ui, sans-serif;
  --font-body: 'Space Mono', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background-image: linear-gradient(rgba(57,255,20,.06) 1px, transparent 1px), linear-gradient(90deg, rgba(57,255,20,.06) 1px, transparent 1px); background-size: 24px 24px; }
.ui h1 { font-family: var(--font-head); color: var(--text); text-transform: uppercase; text-shadow: 2px 0 var(--accent-2), -2px 0 #FF2BD6; }
.ui .card { background: var(--surface); border: 1px solid var(--border); box-shadow: 0 0 0 1px rgba(57,255,20,.25), 0 0 18px rgba(57,255,20,.25); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; padding: 12px 20px; font-weight: 700; text-transform: uppercase; letter-spacing: .08em; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--accent-2); border: 1px dashed var(--accent-2); padding: 12px 20px; text-transform: uppercase; letter-spacing: .08em; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #000; color: var(--text); border: 1px solid var(--muted); padding: 12px; font-family: var(--font-body); }
.ui .tag { color: var(--accent-2); border: 1px solid var(--accent-2); padding: 2px 8px; text-transform: uppercase; font-size: 12px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Monospace everything, uppercase labels, blinking cursor details.
- Thin neon borders and visible grids.
- Glitch offsets (red and cyan text shadow) on headings only.
- Wireframe 3D shapes, chrome type, low poly objects as decoration.

## Imagery and icons

Wireframe globes, chrome 3D type, CRT scanlines, low poly objects, digital noise.

## Accessibility

- Glitch text shadows hurt readability: use on big headings only.
- Never animate glitches without respecting prefers-reduced-motion.
- Neon green on black passes contrast, but large areas of it cause eye strain; keep body text a softer green white.

## Brand identity

Monospace or pixel wordmark, acid green plus one electric secondary. Logo works as ASCII art.

## Image prompt

> Cybercore aesthetic, wireframe globe, chrome 3D lettering, acid green and cyan on black, CRT scanlines, early 2000s internet graphics, digital noise

## Don't

- Don't glitch body text.
- Don't stack more than two neon colours.
