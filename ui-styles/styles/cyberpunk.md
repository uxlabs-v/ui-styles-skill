# Cyberpunk

Also called: cyber punk, dystopian neon, high tech low life

Dystopian high tech: dark city, warning yellow, cyan and red, clipped corners, HUD lines and glitch.

**Use for:** Games, esports, security and developer tools in dark mode, sci fi brands, events.  
**Avoid for:** Calm, trust first or family products.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#0B0C10` |
| `--surface` | `#14161D` |
| `--text` | `#E6F6FF` |
| `--muted` | `#9AB0C0` |
| `--accent` | `#F5E50A` |
| `--on-accent` | `#0B0C10` |
| `--accent-2` | `#00E1F0` |
| `--border` | `#00E1F0` |
| `--radius` | `0px` |
| Heading font | Rajdhani (Google Fonts) |
| Body font | Share Tech Mono (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 17.7:1, pass
- text on surface: 16.3:1, pass
- muted text on background: 8.7:1, pass
- button text on accent: 15.0:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&family=Share+Tech+Mono&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #0B0C10;
  --surface: #14161D;
  --text: #E6F6FF;
  --muted: #9AB0C0;
  --accent: #F5E50A;
  --on-accent: #0B0C10;
  --accent-2: #00E1F0;
  --border: #00E1F0;
  --radius: 0px;
  --font-head: 'Rajdhani', system-ui, sans-serif;
  --font-body: 'Share Tech Mono', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 700; text-transform: uppercase; letter-spacing: .04em; font-size: 2.8rem; }
.ui .card { background: var(--surface); border: 1px solid rgba(0,225,240,.5); clip-path: polygon(0 0, calc(100% - 22px) 0, 100% 22px, 100% 100%, 22px 100%, 0 calc(100% - 22px)); box-shadow: inset 0 0 30px rgba(0,225,240,.08); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; padding: 12px 26px; font-family: var(--font-head); font-weight: 700; text-transform: uppercase; letter-spacing: .12em; clip-path: polygon(0 0, 100% 0, 100% 70%, 88% 100%, 0 100%); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--accent-2); border: 1px solid var(--accent-2); padding: 12px 26px; font-family: var(--font-head); text-transform: uppercase; letter-spacing: .12em; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #07080B; color: var(--text); border: 0; border-left: 3px solid var(--accent); padding: 12px; font-family: var(--font-body); }
.ui .tag { background: #C8102E; color: #fff; padding: 2px 8px; font-family: var(--font-head); text-transform: uppercase; letter-spacing: .1em; font-weight: 700; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Clipped, angled corners with clip-path.
- HUD details: thin lines, coordinates, small codes in monospace.
- Yellow for primary actions, cyan for info, red for danger.
- Glitch effects on hover only.

## Imagery and icons

Rainy neon cities, holograms, circuitry, kanji style signage (invented, not real brands), HUD overlays.

## Accessibility

- clip-path can cut off focus outlines: use an inner focus ring.
- Glitch and flicker must respect reduced motion and never flash more than 3 times a second.

## Brand identity

Condensed tech sans, yellow, cyan and red on near black. Angular logo mark.

## Image prompt

> Cyberpunk city at night, rain, neon yellow cyan and red signage, holographic HUD overlays, dark moody atmosphere, high tech, cinematic

## Don't

- Don't copy a specific game's logo, UI or yellow branding.
- Don't make text flicker.
