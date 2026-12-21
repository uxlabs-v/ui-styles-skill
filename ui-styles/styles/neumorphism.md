# Neumorphism

Also called: soft ui, neomorphism

Soft extruded plastic: elements pushed out of, or pressed into, a single coloured surface.

**Use for:** Small control panels, music players, smart home controls, dribbble style concepts.  
**Avoid for:** Whole products, forms, anything where buttons must be obvious. It is famously low contrast.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#E4E8EE` |
| `--surface` | `#E4E8EE` |
| `--text` | `#27303F` |
| `--muted` | `#4F5A6B` |
| `--accent` | `#3D5AFE` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#00B894` |
| `--border` | `#C9CFD9` |
| `--radius` | `22px` |
| Heading font | Manrope (Google Fonts) |
| Body font | Manrope (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 10.8:1, pass
- text on surface: 10.8:1, pass
- muted text on background: 5.7:1, pass
- button text on accent: 5.1:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #E4E8EE;
  --surface: #E4E8EE;
  --text: #27303F;
  --muted: #4F5A6B;
  --accent: #3D5AFE;
  --on-accent: #FFFFFF;
  --accent-2: #00B894;
  --border: #C9CFD9;
  --radius: 22px;
  --font-head: 'Manrope', system-ui, sans-serif;
  --font-body: 'Manrope', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 800; }
.ui .card { background: var(--surface); border-radius: var(--radius); box-shadow: 10px 10px 20px #BEC4CE, -10px -10px 20px #FFFFFF; border: 1px solid rgba(255,255,255,.4); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 16px; padding: 12px 24px; font-weight: 800; box-shadow: 6px 6px 12px #BEC4CE, -6px -6px 12px #FFFFFF; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: var(--surface); color: var(--text); border: 1px solid var(--border); border-radius: 16px; padding: 12px 24px; font-weight: 600; box-shadow: 6px 6px 12px #BEC4CE, -6px -6px 12px #FFFFFF; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 12px 16px; box-shadow: inset 5px 5px 10px #BEC4CE, inset -5px -5px 10px #FFFFFF; }
.ui .tag { background: var(--surface); color: var(--text); border-radius: 999px; padding: 4px 12px; box-shadow: inset 3px 3px 6px #BEC4CE, inset -3px -3px 6px #FFFFFF; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Background and element share one colour; shape comes from a dark shadow bottom right and a light shadow top left.
- Pressed state uses inset shadows.
- This version adds a coloured primary button and thin borders so it stays usable.

## Imagery and icons

Minimal icons, soft gradients. Few photos.

## Accessibility

- Pure neumorphism fails WCAG 1.4.11 (3:1 for UI boundaries): add borders or colour to interactive parts, as this version does.
- Pressed and unpressed states look too similar: add a colour or icon change too.
- Focus must be a clear ring, not a shadow change.

## Brand identity

Rarely a brand style. Use for a product's control surfaces, with a calm sans like Manrope.

## Image prompt

> Neumorphic soft UI, light grey extruded buttons and dials, soft shadows, single colour surface, minimal smart home controller

## Don't

- Don't build a whole app in it.
- Don't rely on shadows to show what is clickable.
