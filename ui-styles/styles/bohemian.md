# Bohemian

Also called: boho, earthy, folk

Warm and free spirited: terracotta, olive and sand, organic shapes, textiles and hand made patterns.

**Use for:** Lifestyle, travel, home decor, cafes, yoga, crafts, small independent shops.  
**Avoid for:** Corporate tech, finance, enterprise.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#F4EBDD` |
| `--surface` | `#FBF6EE` |
| `--text` | `#3E2C23` |
| `--muted` | `#6E5646` |
| `--accent` | `#A84E2C` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#5E6B33` |
| `--border` | `#D9C4A8` |
| `--radius` | `40% 60% 55% 45% / 45% 40% 60% 55%` |
| Heading font | Fraunces (Google Fonts) |
| Body font | Nunito Sans (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 11.2:1, pass
- text on surface: 12.3:1, pass
- muted text on background: 5.8:1, pass
- button text on accent: 5.5:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Nunito+Sans:wght@400;700&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #F4EBDD;
  --surface: #FBF6EE;
  --text: #3E2C23;
  --muted: #6E5646;
  --accent: #A84E2C;
  --on-accent: #FFFFFF;
  --accent-2: #5E6B33;
  --border: #D9C4A8;
  --radius: 40% 60% 55% 45% / 45% 40% 60% 55%;
  --font-head: 'Fraunces', serif;
  --font-body: 'Nunito Sans', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 600; }
.ui .card { background: var(--surface); border-radius: 28px 60px 28px 60px; border: 2px solid var(--border); box-shadow: 0 10px 30px rgba(62,44,35,.08); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 999px; padding: 12px 24px; font-weight: 700; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 2px solid var(--accent-2); border-radius: 999px; padding: 12px 24px; font-weight: 700; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 2px solid var(--border); border-radius: 999px; padding: 12px 18px; }
.ui .tag { background: var(--accent-2); color: #fff; border-radius: 999px; padding: 2px 12px; font-weight: 700; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Organic blob shapes and arches.
- Warm earth palette with one green.
- Soft serif with character for headings.
- Pattern borders (zig zag, dots) as dividers.

## Imagery and icons

Woven textiles, dried flowers, pottery, sun and moon motifs, natural light photos.

## Accessibility

- Terracotta on sand fails for small text: keep text dark brown and use terracotta for buttons with white text (this palette passes).
- Olive tags need white text at bold weight.

## Brand identity

Characterful serif (Fraunces), terracotta and olive, a hand drawn sun or leaf mark.

## Image prompt

> Bohemian interior, terracotta olive and sand palette, woven textiles, dried pampas grass, arches, warm natural sunlight, organic shapes

## Don't

- Don't use cold blues or neon.
- Don't over pattern the UI itself; keep patterns as accents.
