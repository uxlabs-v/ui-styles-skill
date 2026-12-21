# Bento Grid

Also called: bento, bento box, tile grid

A tidy grid of rounded tiles in different sizes, each holding one idea, like a bento box.

**Use for:** Feature overviews, landing pages, dashboards, portfolios, product launches.  
**Avoid for:** Long linear content like articles or forms.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#F4F4F6` |
| `--surface` | `#FFFFFF` |
| `--text` | `#1C1C1E` |
| `--muted` | `#5C5C63` |
| `--accent` | `#2457E6` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#FFD84D` |
| `--border` | `#E5E5EA` |
| `--radius` | `28px` |
| Heading font | Inter (Google Fonts) |
| Body font | Inter (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 15.5:1, pass
- text on surface: 17.0:1, pass
- muted text on background: 6.0:1, pass
- button text on accent: 5.9:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #F4F4F6;
  --surface: #FFFFFF;
  --text: #1C1C1E;
  --muted: #5C5C63;
  --accent: #2457E6;
  --on-accent: #FFFFFF;
  --accent-2: #FFD84D;
  --border: #E5E5EA;
  --radius: 28px;
  --font-head: 'Inter', system-ui, sans-serif;
  --font-body: 'Inter', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 800; letter-spacing: -0.03em; }
.ui .card { background: var(--surface); border-radius: var(--radius); box-shadow: 0 1px 2px rgba(0,0,0,.04), 0 8px 24px rgba(0,0,0,.06); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 999px; padding: 12px 22px; font-weight: 600; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: #EDEDF0; color: var(--text); border: 0; border-radius: 999px; padding: 12px 22px; font-weight: 600; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #F4F4F6; border: 1px solid var(--border); border-radius: 14px; padding: 12px 16px; }
.ui .tag { background: var(--accent-2); color: var(--text); border-radius: 999px; padding: 2px 10px; font-weight: 600; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- CSS grid: grid-template-columns: repeat(4, 1fr); gap: 16px; tiles span 1 or 2 columns and rows.
- One idea per tile: a big number, an image, a short line.
- Equal gaps and equal radii everywhere.
- Mix one or two dark or colour tiles for rhythm.

## Imagery and icons

Product shots, big numbers, small charts, icons, short video loops inside tiles.

## Accessibility

- Reading order must follow the source order, not the visual grid; check with a screen reader.
- On mobile, collapse to one column in a sensible order.

## Brand identity

Neutral sans, one accent colour, the grid itself becomes the recognisable layout.

## Image prompt

> Bento grid layout, rounded tiles of different sizes, clean product feature overview, soft neutral background, one blue accent, minimal modern

## Don't

- Don't cram two messages into one tile.
- Don't vary the gap or radius between tiles.
