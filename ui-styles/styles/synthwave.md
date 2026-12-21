# Synthwave

Also called: outrun, retrowave, 80s neon

1980s neon nights: purple dusk, pink and cyan glow, chrome type and a grid running to a sunset.

**Use for:** Music, gaming, events, nightlife, creative tools in dark mode.  
**Avoid for:** Daytime productivity, healthcare, anything needing a light theme.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#1A0B2E` |
| `--surface` | `#261343` |
| `--text` | `#F8E9FF` |
| `--muted` | `#C9A7E8` |
| `--accent` | `#FF2E97` |
| `--on-accent` | `#1A0B2E` |
| `--accent-2` | `#2DE2E6` |
| `--border` | `#FF2E97` |
| `--radius` | `6px` |
| Heading font | Orbitron (Google Fonts) |
| Body font | Inter (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 16.0:1, pass
- text on surface: 14.4:1, pass
- muted text on background: 9.0:1, pass
- button text on accent: 5.4:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Inter:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #1A0B2E;
  --surface: #261343;
  --text: #F8E9FF;
  --muted: #C9A7E8;
  --accent: #FF2E97;
  --on-accent: #1A0B2E;
  --accent-2: #2DE2E6;
  --border: #FF2E97;
  --radius: 6px;
  --font-head: 'Orbitron', system-ui, sans-serif;
  --font-body: 'Inter', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background: linear-gradient(180deg, #1A0B2E 0%, #2C1056 60%, #FF6F61 100%); }
.ui h1 { font-family: var(--font-head); color: var(--text); text-transform: uppercase; background: linear-gradient(180deg, #FFFFFF 0%, #FF9AD5 50%, #FF2E97 100%); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; }
.ui .card { background: rgba(38,19,67,.9); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: 0 0 24px rgba(255,46,151,.35), inset 0 0 12px rgba(45,226,230,.12); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: var(--radius); padding: 12px 22px; font-weight: 700; box-shadow: 0 0 18px rgba(255,46,151,.7); text-transform: uppercase; letter-spacing: .1em; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--accent-2); border: 1px solid var(--accent-2); border-radius: var(--radius); padding: 12px 22px; box-shadow: 0 0 12px rgba(45,226,230,.5); text-transform: uppercase; letter-spacing: .1em; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #12071F; color: var(--text); border: 1px solid var(--muted); border-radius: var(--radius); padding: 12px; }
.ui .tag { color: var(--accent-2); border: 1px solid var(--accent-2); border-radius: 4px; padding: 2px 8px; text-transform: uppercase; font-size: 12px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Neon glow on borders and the primary button only.
- Chrome or gradient display headings.
- Perspective grid and sun as background art.
- Dark surfaces so the glow reads.

## Imagery and icons

Wireframe grid to the horizon, striped sunset, palm silhouettes, chrome cars, VHS noise.

## Accessibility

- Glow lowers edge clarity: keep body text plain, no glow.
- Gradient headings must still pass contrast at their darkest point.

## Brand identity

Chrome or neon wordmark, purple, pink and cyan. A sun stripe icon works well.

## Image prompt

> Synthwave retro 80s scene, neon pink and cyan, wireframe grid to the horizon, striped setting sun, purple night sky, chrome text, VHS glow

## Don't

- Don't glow everything.
- Don't use it in light mode.
