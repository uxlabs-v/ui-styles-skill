# Neo-Brutalism

Also called: neobrutalism, neubrutalism, brutalist

Bold, raw and loud: thick black outlines, hard offset shadows, flat bright colour.

**Use for:** Startups, creative tools, portfolios, landing pages, indie products that want personality.  
**Avoid for:** Luxury, healthcare, very dense enterprise UIs.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FFF4E0` |
| `--surface` | `#FFFFFF` |
| `--text` | `#111111` |
| `--muted` | `#3D3D3D` |
| `--accent` | `#FFB800` |
| `--on-accent` | `#111111` |
| `--accent-2` | `#7DF9C6` |
| `--border` | `#111111` |
| `--radius` | `10px` |
| Heading font | Archivo Black (Google Fonts) |
| Body font | Space Grotesk (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 17.3:1, pass
- text on surface: 18.9:1, pass
- muted text on background: 10.0:1, pass
- button text on accent: 10.9:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Space+Grotesk:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FFF4E0;
  --surface: #FFFFFF;
  --text: #111111;
  --muted: #3D3D3D;
  --accent: #FFB800;
  --on-accent: #111111;
  --accent-2: #7DF9C6;
  --border: #111111;
  --radius: 10px;
  --font-head: 'Archivo Black', system-ui, sans-serif;
  --font-body: 'Space Grotesk', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); }
.ui .card { background: var(--surface); border: 3px solid var(--border); border-radius: var(--radius); box-shadow: 6px 6px 0 var(--border); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 3px solid var(--border); border-radius: var(--radius); padding: 12px 22px; font-weight: 700; box-shadow: 4px 4px 0 var(--border); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: var(--surface); color: var(--text); border: 3px solid var(--border); border-radius: var(--radius); padding: 12px 22px; font-weight: 700; box-shadow: 4px 4px 0 var(--border); }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 3px solid var(--border); border-radius: var(--radius); padding: 12px; }
.ui .tag { background: var(--accent-2); border: 2px solid var(--border); border-radius: 999px; padding: 2px 10px; font-weight: 600; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- 2 to 4px solid black borders on everything interactive.
- Hard offset shadows with no blur; on press, move the element into the shadow (translate 4px).
- Flat saturated fills, no gradients.
- Big grotesk headings, slightly awkward on purpose.

## Imagery and icons

Flat illustrations with black outlines, sticker shapes, raw screenshots in thick frames.

## Accessibility

- Bright yellow and mint fills need black text, never white.
- Keep focus visible with an extra outline, not only the shadow.

## Brand identity

Heavy grotesk wordmark, black plus two loud flats. Stickers and badges make good brand assets.

## Image prompt

> Neo brutalist graphic design, thick black outlines, hard offset drop shadows, flat bright yellow and mint colours, bold grotesk typography, sticker shapes

## Don't

- Don't add blur or gradients; it stops being brutalist.
- Don't use thin borders on some elements and thick on others.
