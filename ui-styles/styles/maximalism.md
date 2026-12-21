# Maximalism

Also called: maximalist, more is more

More is more: clashing colours, patterns, layered type, stickers and energy everywhere.

**Use for:** Festivals, fashion, food and drink, creative studios, youth brands, campaigns.  
**Avoid for:** Complex tools, forms and anything people use for hours.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FFE14D` |
| `--surface` | `#FFFFFF` |
| `--text` | `#120A2A` |
| `--muted` | `#3B2F5C` |
| `--accent` | `#6A00F4` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#FF3D7F` |
| `--border` | `#120A2A` |
| `--radius` | `18px` |
| Heading font | Abril Fatface (Google Fonts) |
| Body font | Work Sans (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 14.6:1, pass
- text on surface: 19.0:1, pass
- muted text on background: 9.2:1, pass
- button text on accent: 7.2:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Work+Sans:wght@400;700&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FFE14D;
  --surface: #FFFFFF;
  --text: #120A2A;
  --muted: #3B2F5C;
  --accent: #6A00F4;
  --on-accent: #FFFFFF;
  --accent-2: #FF3D7F;
  --border: #120A2A;
  --radius: 18px;
  --font-head: 'Abril Fatface', system-ui, sans-serif;
  --font-body: 'Work Sans', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background: var(--bg); border: 14px solid transparent; border-image: repeating-linear-gradient(45deg, #FF3D7F 0 10px, #6A00F4 10px 20px, #00C389 20px 30px) 14; }
.ui h1 { font-family: var(--font-head); color: var(--text); font-size: 3rem; line-height: 1; color: var(--accent); text-shadow: 3px 3px 0 var(--accent-2); }
.ui .card { background: var(--surface); border: 4px solid var(--border); border-radius: var(--radius); box-shadow: 10px 10px 0 var(--accent-2), 20px 20px 0 var(--accent); transform: rotate(-1deg); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 3px solid var(--border); border-radius: 999px; padding: 12px 24px; font-weight: 700; box-shadow: 4px 4px 0 var(--border); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: #00C389; color: var(--text); border: 3px solid var(--border); border-radius: 999px; padding: 12px 24px; font-weight: 700; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 3px solid var(--border); border-radius: 12px; padding: 12px; }
.ui .tag { background: var(--accent-2); color: var(--text); border: 2px solid var(--border); border-radius: 999px; padding: 2px 10px; font-weight: 700; transform: rotate(4deg); display: inline-block; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Layer patterns in frames, borders and backgrounds around content, but keep text on solid colour.
- Mixed fonts: one display serif plus one plain sans.
- Stacked offset shadows and rotations.
- Stickers, badges and cut out photos.

## Imagery and icons

Pattern on pattern, cut out photography, illustration mixed with photos, bold textures.

## Accessibility

- Patterns behind text kill contrast: always put text on a solid panel.
- Keep a clear visual hierarchy; if everything shouts, nothing is heard.
- Animated stickers need reduced motion support.

## Brand identity

A fat display face, three or more loud colours with rules for pairing, lots of brand patterns.

## Image prompt

> Maximalist graphic design, clashing bright patterns, layered collage, bold display serif, yellow purple pink and green, stickers and cut out photos, energetic

## Don't

- Don't put body text on patterns.
- Don't apply it to form heavy flows.
