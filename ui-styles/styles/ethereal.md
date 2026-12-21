# Ethereal

Also called: dreamy, airy, angelic, soft glow

Airy and weightless: pastel gradients, soft glows, light serif type and lots of breathing room.

**Use for:** Wellness, meditation, beauty, spirituality, weddings, fragrance.  
**Avoid for:** Utility apps, dense data, anything needing urgency.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FBF7FF` |
| `--surface` | `rgba(255,255,255,0.75)` |
| `--text` | `#3A3152` |
| `--muted` | `#5E5578` |
| `--accent` | `#5B4B8A` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#F7D9E3` |
| `--border` | `rgba(91,75,138,0.15)` |
| `--radius` | `28px` |
| Heading font | Cormorant Garamond (Google Fonts) |
| Body font | Quicksand (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 11.4:1, pass
- text on surface: translucent: depends on what is behind it
- muted text on background: 6.5:1, pass
- button text on accent: 7.5:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Quicksand:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FBF7FF;
  --surface: rgba(255,255,255,0.75);
  --text: #3A3152;
  --muted: #5E5578;
  --accent: #5B4B8A;
  --on-accent: #FFFFFF;
  --accent-2: #F7D9E3;
  --border: rgba(91,75,138,0.15);
  --radius: 28px;
  --font-head: 'Cormorant Garamond', serif;
  --font-body: 'Quicksand', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background: radial-gradient(circle at 20% 20%, #F7D9E3 0, transparent 45%), radial-gradient(circle at 80% 30%, #DCE6FF 0, transparent 45%), radial-gradient(circle at 50% 90%, #E9DDFF 0, transparent 50%), var(--bg); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 500; font-style: italic; font-size: 2.8rem; }
.ui .card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: 0 0 60px rgba(214,190,255,.45); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 999px; padding: 12px 26px; font-weight: 600; box-shadow: 0 8px 30px rgba(91,75,138,.3); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: rgba(255,255,255,.6); color: var(--text); border: 1px solid var(--border); border-radius: 999px; padding: 12px 26px; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: rgba(255,255,255,.8); border: 1px solid var(--border); border-radius: 999px; padding: 12px 18px; }
.ui .tag { background: var(--accent-2); color: var(--text); border-radius: 999px; padding: 2px 12px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Big soft radial gradients in pastel tints.
- Glows instead of shadows.
- Light italic serif headlines, rounded sans body.
- Slow fades and gentle floating motion.

## Imagery and icons

Clouds, light leaks, sheer fabric, soft focus florals, pearls.

## Accessibility

- Pastels can't carry text: keep text deep violet and buttons saturated (this palette passes).
- Floating motion must stop with prefers-reduced-motion.

## Brand identity

Light italic serif wordmark, lavender, blush and sky, a simple star or moon mark.

## Image prompt

> Ethereal dreamy aesthetic, soft pastel lavender blush and sky gradients, glowing light, sheer fabric and clouds, airy, soft focus, delicate

## Don't

- Don't use thin light grey text.
- Don't add hard shadows or black.
