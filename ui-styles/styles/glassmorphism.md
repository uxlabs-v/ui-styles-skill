# Glassmorphism

Also called: glass, frosted glass, glass ui

Frosted glass panels floating over a colourful background, with blur and a bright edge.

**Use for:** Dashboards over imagery, music and media players, OS style overlays, hero sections.  
**Avoid for:** Plain white backgrounds (the effect disappears), text heavy screens, low end devices.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#2B1E5C` |
| `--surface` | `rgba(255,255,255,0.16)` |
| `--text` | `#FFFFFF` |
| `--muted` | `#E4DEFF` |
| `--accent` | `#FFFFFF` |
| `--on-accent` | `#2B1E5C` |
| `--accent-2` | `#7EF2D8` |
| `--border` | `rgba(255,255,255,0.38)` |
| `--radius` | `22px` |
| Heading font | Plus Jakarta Sans (Google Fonts) |
| Body font | Plus Jakarta Sans (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 14.6:1, pass
- text on surface: translucent: depends on what is behind it
- muted text on background: 11.2:1, pass
- button text on accent: 14.6:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #2B1E5C;
  --surface: rgba(255,255,255,0.16);
  --text: #FFFFFF;
  --muted: #E4DEFF;
  --accent: #FFFFFF;
  --on-accent: #2B1E5C;
  --accent-2: #7EF2D8;
  --border: rgba(255,255,255,0.38);
  --radius: 22px;
  --font-head: 'Plus Jakarta Sans', system-ui, sans-serif;
  --font-body: 'Plus Jakarta Sans', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background: radial-gradient(circle at 15% 20%, #FF6FB5 0, transparent 40%), radial-gradient(circle at 85% 25%, #4F8BFF 0, transparent 45%), radial-gradient(circle at 50% 100%, #7EF2D8 0, transparent 50%), #2B1E5C; }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 800; }
.ui .card { background: var(--surface); backdrop-filter: blur(18px) saturate(140%); -webkit-backdrop-filter: blur(18px) saturate(140%); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: 0 20px 40px rgba(0,0,0,.25); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 14px; padding: 12px 22px; font-weight: 800; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: rgba(255,255,255,.12); color: var(--text); border: 1px solid var(--border); border-radius: 14px; padding: 12px 22px; backdrop-filter: blur(10px); }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: rgba(0,0,0,.25); color: #fff; border: 1px solid var(--border); border-radius: 14px; padding: 12px 16px; }
.ui .tag { background: rgba(126,242,216,.2); color: #fff; border: 1px solid rgba(126,242,216,.6); border-radius: 999px; padding: 2px 10px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- backdrop-filter blur 12 to 24px with a translucent white fill (10 to 25%).
- A 1px light border makes the glass edge.
- Needs a colourful, blurred background to work.
- Solid white primary button so actions don't get lost.

## Imagery and icons

Soft colour blobs, aurora gradients, blurred photos behind panels.

## Accessibility

- Text on glass changes contrast with whatever is behind it: darken the background or raise panel opacity until white text passes 4.5:1 everywhere.
- Provide a fallback fill where backdrop-filter is not supported.
- Respect prefers-reduced-transparency where available.

## Brand identity

Clean geometric sans, vivid gradient blobs as brand texture, simple line icons.

## Image prompt

> Glassmorphism UI concept, frosted translucent glass panels, soft blur, vivid pink blue and mint gradient blobs background, clean light reflections

## Don't

- Don't stack glass on glass on glass.
- Don't use thin grey text on glass.
