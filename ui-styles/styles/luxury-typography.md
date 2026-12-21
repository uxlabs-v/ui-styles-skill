# Luxury Typography

Also called: luxury, premium, high end

Quiet expensive: high contrast serif, wide tracking, black and cream, a touch of gold.

**Use for:** Fashion, jewellery, hotels, restaurants, wine, premium real estate, personal brands.  
**Avoid for:** Mass market, budget, playful or highly technical products.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#0E0E0E` |
| `--surface` | `#151413` |
| `--text` | `#F2EDE4` |
| `--muted` | `#B8AFA2` |
| `--accent` | `#C9A96E` |
| `--on-accent` | `#0E0E0E` |
| `--accent-2` | `#2A2723` |
| `--border` | `#C9A96E` |
| `--radius` | `0px` |
| Heading font | Cormorant Garamond (Google Fonts) |
| Body font | Montserrat (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 16.6:1, pass
- text on surface: 15.8:1, pass
- muted text on background: 8.9:1, pass
- button text on accent: 8.6:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;700&family=Montserrat:wght@400;500&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #0E0E0E;
  --surface: #151413;
  --text: #F2EDE4;
  --muted: #B8AFA2;
  --accent: #C9A96E;
  --on-accent: #0E0E0E;
  --accent-2: #2A2723;
  --border: #C9A96E;
  --radius: 0px;
  --font-head: 'Cormorant Garamond', serif;
  --font-body: 'Montserrat', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 500; font-size: 3rem; letter-spacing: .02em; line-height: 1.05; }
.ui .card { background: var(--surface); border: 1px solid rgba(201,169,110,.5); padding: 32px; }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; padding: 14px 30px; font-family: var(--font-body); font-size: 12px; letter-spacing: .25em; text-transform: uppercase; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 1px solid var(--border); padding: 14px 30px; font-size: 12px; letter-spacing: .25em; text-transform: uppercase; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: transparent; color: var(--text); border: 0; border-bottom: 1px solid var(--border); padding: 12px 0; letter-spacing: .05em; }
.ui .tag { color: var(--accent); letter-spacing: .3em; text-transform: uppercase; font-size: 11px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Display serif with strong thick and thin contrast for headlines.
- Small uppercase sans with wide tracking (0.2 to 0.3em) for labels and buttons.
- Hairline gold rules, lots of empty space, centred hero compositions allowed.
- Slow, subtle motion only.

## Imagery and icons

Moody, low key product photography, close up textures (marble, leather, fabric).

## Accessibility

- Gold on black passes for text at #C9A96E, but thin serif weights at small sizes do not read well: 18px or more.
- Wide tracked uppercase is slow to read; keep it to short labels.

## Brand identity

A high contrast serif wordmark (Cormorant, Didot style), black, cream and muted gold. Monogram logo.

## Image prompt

> Luxury brand aesthetic, black and cream, elegant high contrast serif typography, muted gold accents, moody low key product photography, marble texture, minimal

## Don't

- Don't use bright gold gradients; they look cheap.
- Don't crowd the layout.
