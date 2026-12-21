# Wabi-Sabi

Also called: wabi sabi, japandi, imperfect, natural

Beauty in imperfection: muted natural colours, rough textures, asymmetry and calm empty space.

**Use for:** Ceramics, crafts, tea, slow living, architecture, mindful or premium natural brands.  
**Avoid for:** Loud consumer apps, gaming, urgent transactional products.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#EEEAE3` |
| `--surface` | `#F6F3EE` |
| `--text` | `#38332E` |
| `--muted` | `#6B635A` |
| `--accent` | `#7A5A40` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#B7AE9C` |
| `--border` | `#D3CBBE` |
| `--radius` | `3px 8px 4px 10px` |
| Heading font | Shippori Mincho (Google Fonts) |
| Body font | Zen Kaku Gothic New (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 10.4:1, pass
- text on surface: 11.3:1, pass
- muted text on background: 4.9:1, pass
- button text on accent: 6.2:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #EEEAE3;
  --surface: #F6F3EE;
  --text: #38332E;
  --muted: #6B635A;
  --accent: #7A5A40;
  --on-accent: #FFFFFF;
  --accent-2: #B7AE9C;
  --border: #D3CBBE;
  --radius: 3px 8px 4px 10px;
  --font-head: 'Shippori Mincho', serif;
  --font-body: 'Zen Kaku Gothic New', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 500; letter-spacing: .02em; }
.ui .card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: 0 2px 0 rgba(56,51,46,.05); background-image: radial-gradient(rgba(56,51,46,.035) 1px, transparent 1px); background-size: 3px 3px; }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 4px 10px 5px 8px; padding: 12px 24px; letter-spacing: .05em; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 1px solid var(--accent-2); border-radius: 8px 4px 10px 5px; padding: 12px 24px; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: transparent; border: 0; border-bottom: 1px solid var(--accent-2); padding: 10px 2px; }
.ui .tag { color: var(--muted); border: 1px solid var(--border); border-radius: 2px 6px 3px 5px; padding: 2px 10px; font-size: 13px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Slightly uneven radii; nothing perfectly symmetric.
- Subtle paper or clay grain textures.
- Muted earth palette, one deep brown accent.
- Asymmetric layouts with lots of empty space.

## Imagery and icons

Handmade ceramics, linen, stone, dried branches, soft shadows, natural daylight.

## Accessibility

- Muted palettes drift into low contrast: keep body text at #38332E or darker and check muted text (#6B635A passes on the background).
- Textures must stay very faint behind text.

## Brand identity

Mincho style serif or brush mark, stone, clay and linen tones, plenty of space.

## Image prompt

> Wabi sabi still life, handmade ceramic bowl, linen and stone, muted earth tones, soft natural daylight, asymmetric composition, calm empty space, texture

## Don't

- Don't add bright accents.
- Don't fake imperfection with random chaos; keep it subtle and calm.
