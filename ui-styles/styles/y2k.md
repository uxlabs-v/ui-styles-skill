# Y2K Aesthetic

Also called: y2k, 2000s, millennium

Turn of the millennium optimism: chrome, bubbles, iridescent gradients, stars and glossy buttons.

**Use for:** Fashion, beauty, music, Gen Z social, playful launches.  
**Avoid for:** B2B, finance, government, older audiences.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#EEF3FF` |
| `--surface` | `#FFFFFF` |
| `--text` | `#1B1340` |
| `--muted` | `#4E4775` |
| `--accent` | `#C2189B` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#7FE7FF` |
| `--border` | `#C9C3FF` |
| `--radius` | `26px` |
| Heading font | Syne (Google Fonts) |
| Body font | Rubik (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 15.6:1, pass
- text on surface: 17.3:1, pass
- muted text on background: 7.6:1, pass
- button text on accent: 5.4:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Rubik:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #EEF3FF;
  --surface: #FFFFFF;
  --text: #1B1340;
  --muted: #4E4775;
  --accent: #C2189B;
  --on-accent: #FFFFFF;
  --accent-2: #7FE7FF;
  --border: #C9C3FF;
  --radius: 26px;
  --font-head: 'Syne', system-ui, sans-serif;
  --font-body: 'Rubik', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background: radial-gradient(circle at 20% 10%, #FFD6F5 0, transparent 35%), radial-gradient(circle at 85% 30%, #CFF6FF 0, transparent 40%), var(--bg); }
.ui h1 { font-family: var(--font-head); color: var(--text); letter-spacing: -0.02em; }
.ui .card { background: linear-gradient(var(--surface), var(--surface)) padding-box, linear-gradient(135deg, #FF7AD9, #7FE7FF, #C9C3FF, #FFE27A) border-box; border: 3px solid transparent; border-radius: var(--radius); box-shadow: 0 12px 30px rgba(27,19,64,.12); }
.ui .btn { font-family: inherit; cursor: pointer; background: linear-gradient(180deg, #C2189B 0%, #8E0F73 100%); color: var(--on-accent); border: 0; border-radius: 999px; padding: 12px 24px; font-weight: 600; box-shadow: inset 0 2px 0 rgba(255,255,255,.6), 0 6px 14px rgba(194,24,155,.35); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: linear-gradient(180deg, #ffffff, #dfe6f5); color: var(--text); border: 1px solid #b9c2dc; border-radius: 999px; padding: 12px 24px; box-shadow: inset 0 2px 0 #fff; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 2px solid var(--border); border-radius: 999px; padding: 12px 18px; }
.ui .tag { background: var(--accent-2); color: var(--text); border-radius: 999px; padding: 2px 12px; font-weight: 600; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Glossy pill buttons with a top highlight.
- Iridescent gradient borders and chrome text.
- Sparkles, stars, butterflies and bubble shapes as decoration.
- Wide, bold display type.

## Imagery and icons

Chrome and liquid metal objects, holographic foil, blobby 3D shapes, flip phones, butterflies.

## Accessibility

- Light pink and cyan fail as text colours: keep text navy and buttons deep magenta.
- Sparkle animations need prefers-reduced-motion.

## Brand identity

Wide display or chrome wordmark, magenta plus cyan plus holographic. Star or butterfly icon.

## Image prompt

> Y2K aesthetic, chrome liquid metal shapes, iridescent holographic gradient, glossy bubbles, sparkles, pink and cyan palette, early 2000s graphic design

## Don't

- Don't set text in chrome effects.
- Don't use every Y2K motif at once.
