# Claymorphism

Also called: clay, clay ui, soft 3d

Soft, puffy, toy like 3D shapes that look squeezed out of clay.

**Use for:** Kids and family products, onboarding, playful fintech, wellness, illustrations and empty states.  
**Avoid for:** Dense data screens, serious enterprise tools, anything where many cards sit side by side.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#F1EBFF` |
| `--surface` | `#FFFFFF` |
| `--text` | `#2B2440` |
| `--muted` | `#5F5675` |
| `--accent` | `#5B3FD9` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#FF9EC7` |
| `--border` | `transparent` |
| `--radius` | `32px` |
| Heading font | Nunito (Google Fonts) |
| Body font | Nunito (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 12.6:1, pass
- text on surface: 14.7:1, pass
- muted text on background: 5.9:1, pass
- button text on accent: 6.7:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;900&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #F1EBFF;
  --surface: #FFFFFF;
  --text: #2B2440;
  --muted: #5F5675;
  --accent: #5B3FD9;
  --on-accent: #FFFFFF;
  --accent-2: #FF9EC7;
  --border: transparent;
  --radius: 32px;
  --font-head: 'Nunito', system-ui, sans-serif;
  --font-body: 'Nunito', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 900; letter-spacing: -0.02em; }
.ui .card { background: var(--surface); border-radius: var(--radius); box-shadow: 14px 18px 36px rgba(91,63,217,.22), inset -8px -8px 16px rgba(91,63,217,.10), inset 8px 8px 16px rgba(255,255,255,.9); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 999px; padding: 14px 26px; font-weight: 900; box-shadow: 0 10px 20px rgba(91,63,217,.35), inset 0 -4px 0 rgba(0,0,0,.18), inset 0 3px 0 rgba(255,255,255,.35); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: var(--surface); color: var(--text); border: 0; border-radius: 999px; padding: 14px 26px; font-weight: 700; box-shadow: 0 8px 16px rgba(43,36,64,.12), inset 0 -3px 0 rgba(0,0,0,.06); }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #F7F3FF; border: 0; border-radius: 20px; padding: 14px 18px; box-shadow: inset 4px 4px 8px rgba(91,63,217,.12), inset -4px -4px 8px #fff; }
.ui .tag { background: var(--accent-2); color: var(--text); border-radius: 999px; padding: 4px 12px; font-weight: 700; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Big radii everywhere (24 to 40px). Nothing sharp.
- Two layer shadows: an outer soft drop plus inner highlight and inner shade.
- Chunky pill buttons that look pressable.
- Pair with 3D clay style illustrations or emoji like icons.

## Imagery and icons

Rounded 3D renders with matte clay texture, pastel lighting, chunky simple forms.

## Accessibility

- Pastel on pastel fails contrast: keep text dark (#2B2440 or darker) and buttons saturated.
- Shadows alone don't show focus: add a visible focus ring.
- Heavy shadows can blur card edges for low vision users; keep a clear size and colour difference between cards and background.

## Brand identity

Friendly rounded sans (Nunito, Baloo, Fredoka). Logo as a soft 3D blob or rounded wordmark. Palette of one saturated primary and two pastels.

## Image prompt

> Soft claymorphism 3D illustration, matte clay texture, rounded inflated shapes, pastel lavender and pink palette, soft studio lighting, gentle shadows, clean background

## Don't

- Don't use it for tables or long text.
- Don't put clay effects on every element; let a few hero elements carry it.
