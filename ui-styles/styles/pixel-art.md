# Pixel Art

Also called: pixel, 8 bit, retro game, 16 bit

Retro game graphics: chunky pixels, limited palette, stepped borders and bitmap fonts.

**Use for:** Games, gamified learning, developer tools, fun side projects, achievements and rewards.  
**Avoid for:** Long reading, professional services, accessibility critical flows set fully in pixel fonts.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#1C1A2E` |
| `--surface` | `#2A2745` |
| `--text` | `#F4F4F4` |
| `--muted` | `#B8B5D6` |
| `--accent` | `#FFCD38` |
| `--on-accent` | `#1C1A2E` |
| `--accent-2` | `#3EC1D3` |
| `--border` | `#000000` |
| `--radius` | `0px` |
| Heading font | Press Start 2P (Google Fonts) |
| Body font | VT323 (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 15.4:1, pass
- text on surface: 12.9:1, pass
- muted text on background: 8.6:1, pass
- button text on accent: 11.4:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #1C1A2E;
  --surface: #2A2745;
  --text: #F4F4F4;
  --muted: #B8B5D6;
  --accent: #FFCD38;
  --on-accent: #1C1A2E;
  --accent-2: #3EC1D3;
  --border: #000000;
  --radius: 0px;
  --font-head: 'Press Start 2P', system-ui, sans-serif;
  --font-body: 'VT323', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); font-size: 20px; }
.ui h1 { font-family: var(--font-head); color: var(--text); font-size: 1.6rem; line-height: 1.4; }
.ui .card { background: var(--surface); box-shadow: 4px 0 0 #000, -4px 0 0 #000, 0 4px 0 #000, 0 -4px 0 #000, 8px 8px 0 rgba(0,0,0,.5); margin: 4px; }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; padding: 12px 18px; font-family: var(--font-head); font-size: 12px; box-shadow: 4px 0 0 #000, -4px 0 0 #000, 0 4px 0 #000, 0 -4px 0 #000, inset -4px -4px 0 #C99A00; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: var(--surface); color: var(--text); border: 0; padding: 12px 18px; font-family: var(--font-head); font-size: 12px; box-shadow: 4px 0 0 #000, -4px 0 0 #000, 0 4px 0 #000, 0 -4px 0 #000; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #000; color: var(--text); border: 0; padding: 10px; font-family: var(--font-body); font-size: 20px; box-shadow: 0 0 0 4px var(--muted); }
.ui .tag { background: var(--accent-2); color: #000; padding: 2px 8px; font-family: var(--font-head); font-size: 10px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Borders built from stepped box shadows, never border radius.
- Press Start 2P for short headings at multiples of 8px; VT323 for body at 20px or more.
- Limited palette (8 to 16 colours).
- image-rendering: pixelated on all sprites.

## Imagery and icons

Sprites, pixel icons, tiled backgrounds, health bars, coins.

## Accessibility

- Pixel fonts are hard to read small: body text in VT323 at 20px or more, or a normal sans.
- Keep labels in real text, not baked into sprites.

## Brand identity

Pixel wordmark on an 8px grid, small limited palette, a sprite mascot.

## Image prompt

> 16 bit pixel art scene, limited palette, crisp pixels, retro video game style, purple night sky, yellow and cyan accents, no anti aliasing

## Don't

- Don't scale pixel art by non whole numbers; it blurs.
- Don't mix smooth vector icons with sprites.
