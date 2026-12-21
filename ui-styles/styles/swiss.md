# Swiss Design

Also called: swiss style, international typographic style, swiss

The International Typographic Style: strict grid, sans serif, flush left, asymmetric balance, red, black and white.

**Use for:** Design systems, agencies, architecture, transport and wayfinding, data heavy but clean products.  
**Avoid for:** Playful consumer brands that need warmth.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FFFFFF` |
| `--surface` | `#FFFFFF` |
| `--text` | `#000000` |
| `--muted` | `#4A4A4A` |
| `--accent` | `#D7141A` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#000000` |
| `--border` | `#000000` |
| `--radius` | `0px` |
| Heading font | Inter (Google Fonts) |
| Body font | Inter (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 21.0:1, pass
- text on surface: 21.0:1, pass
- muted text on background: 8.9:1, pass
- button text on accent: 5.2:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FFFFFF;
  --surface: #FFFFFF;
  --text: #000000;
  --muted: #4A4A4A;
  --accent: #D7141A;
  --on-accent: #FFFFFF;
  --accent-2: #000000;
  --border: #000000;
  --radius: 0px;
  --font-head: 'Inter', system-ui, sans-serif;
  --font-body: 'Inter', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 900; font-size: 3rem; line-height: .95; letter-spacing: -0.04em; }
.ui .card { background: var(--surface); border-left: 8px solid var(--accent); padding-left: 20px; }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; padding: 14px 24px; font-weight: 700; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 2px solid var(--border); padding: 12px 22px; font-weight: 700; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 0; border-bottom: 2px solid var(--border); padding: 10px 0; }
.ui .tag { background: var(--text); color: #fff; padding: 2px 8px; font-weight: 700; font-size: 12px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- A visible 12 column grid with large margins; align everything to it.
- One neo grotesk family in two or three weights.
- Flush left, ragged right. No centring.
- Large type as the main graphic element; geometric shapes as accents.

## Imagery and icons

Black and white photography, geometric shapes, objective diagrams.

## Accessibility

- Swiss red on white passes for large text and buttons; check smaller red text.
- Tight negative tracking only on big headings.

## Brand identity

A neo grotesk wordmark (Inter, Helvetica Now, Neue Haas). Red, black, white.

## Image prompt

> Swiss international typographic style poster, strict grid, bold sans serif type, flush left, red black and white, geometric shapes, asymmetric balance

## Don't

- Don't add decoration for its own sake.
- Don't break the grid without a reason.
