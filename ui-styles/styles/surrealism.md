# Surrealism

Also called: surreal, dreamlike

Dreamlike and uncanny: impossible objects, floating shapes, arches, odd scale and soft skies.

**Use for:** Brand campaigns, art and culture, music, fashion, storytelling landing pages.  
**Avoid for:** Task heavy apps and forms; it is a mood, not a system.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#F6E7DA` |
| `--surface` | `#FFF8F1` |
| `--text` | `#271B38` |
| `--muted` | `#5E5070` |
| `--accent` | `#B6452C` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#8FB8DE` |
| `--border` | `#E7CDB8` |
| `--radius` | `200px 200px 24px 24px` |
| Heading font | Playfair Display (Google Fonts) |
| Body font | Inter (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 13.4:1, pass
- text on surface: 15.3:1, pass
- muted text on background: 6.1:1, pass
- button text on accent: 5.4:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,600&family=Inter:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #F6E7DA;
  --surface: #FFF8F1;
  --text: #271B38;
  --muted: #5E5070;
  --accent: #B6452C;
  --on-accent: #FFFFFF;
  --accent-2: #8FB8DE;
  --border: #E7CDB8;
  --radius: 200px 200px 24px 24px;
  --font-head: 'Playfair Display', serif;
  --font-body: 'Inter', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background: linear-gradient(180deg, #F9D8C4 0%, #F6E7DA 45%, #DDE9F3 100%); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-style: italic; }
.ui .card { background: var(--surface); border-radius: var(--radius); box-shadow: 0 30px 60px rgba(39,27,56,.15); border: 1px solid var(--border); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 999px; padding: 12px 24px; font-weight: 600; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 1px solid var(--text); border-radius: 999px; padding: 12px 24px; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: rgba(255,255,255,.7); border: 1px solid var(--border); border-radius: 999px; padding: 12px 18px; }
.ui .tag { background: var(--accent-2); color: var(--text); border-radius: 999px; padding: 2px 12px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Arch shaped frames and cards.
- Objects at unexpected scale: a giant moon behind a small button.
- Soft sky gradients and long shadows.
- Italic serif headlines against plain sans body.

## Imagery and icons

Floating stairs, melting or impossible objects, doors in the sky, classical statues in odd places.

## Accessibility

- Keep the dream in imagery and layout, not in navigation: menus and buttons stay conventional.
- Large decorative images need empty alt text; meaningful ones need real descriptions.

## Brand identity

Elegant italic serif, dusk palette (peach, terracotta, sky blue). A recurring surreal object as the brand mark.

## Image prompt

> Surrealist scene, floating arches and stairs in a pastel dusk sky, impossible architecture, soft long shadows, dreamlike, peach and sky blue palette, minimal

## Don't

- Don't make users guess where to click.
- Don't copy famous surrealist paintings; invent your own objects.
