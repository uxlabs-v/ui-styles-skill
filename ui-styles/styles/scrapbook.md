# Scrapbook

Also called: collage, zine, paper craft

Handmade collage: paper scraps, tape, stickers, handwriting and slightly tilted photos.

**Use for:** Personal portfolios, journaling apps, travel, community, education, events.  
**Avoid for:** Productivity tools, fintech, anything needing precise alignment.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#F3EADB` |
| `--surface` | `#FFFDF7` |
| `--text` | `#33271F` |
| `--muted` | `#6B5A4C` |
| `--accent` | `#C2412D` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#F7D774` |
| `--border` | `#E2D6C2` |
| `--radius` | `2px` |
| Heading font | Caveat (Google Fonts) |
| Body font | Karla (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 12.1:1, pass
- text on surface: 14.2:1, pass
- muted text on background: 5.5:1, pass
- button text on accent: 5.1:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Karla:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #F3EADB;
  --surface: #FFFDF7;
  --text: #33271F;
  --muted: #6B5A4C;
  --accent: #C2412D;
  --on-accent: #FFFFFF;
  --accent-2: #F7D774;
  --border: #E2D6C2;
  --radius: 2px;
  --font-head: 'Caveat', system-ui, sans-serif;
  --font-body: 'Karla', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-size: 3.2rem; line-height: 1; }
.ui .card { background: var(--surface); border-radius: var(--radius); box-shadow: 2px 6px 14px rgba(51,39,31,.18); transform: rotate(-1.2deg); position: relative; background-image: repeating-linear-gradient(transparent 0 27px, #EDE3D2 27px 28px); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: 4px; padding: 12px 20px; font-weight: 600; transform: rotate(1deg); box-shadow: 2px 3px 0 rgba(0,0,0,.2); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 2px dashed var(--muted); border-radius: 4px; padding: 12px 20px; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: transparent; border: 0; border-bottom: 2px solid var(--muted); padding: 10px 4px; font-family: var(--font-body); }
.ui .tag { background: var(--accent-2); padding: 2px 10px; transform: rotate(-3deg); display: inline-block; font-weight: 600; }
.ui .card::after { content: ''; position: absolute; top: -12px; left: 40%; width: 90px; height: 24px; background: rgba(247,215,116,.75); transform: rotate(3deg); }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Small random rotations (1 to 3 degrees), never on text inputs.
- Washi tape, paper clips and stickers as decoration.
- Handwritten font for headings and notes only; clean sans for body.
- Lined or kraft paper textures.

## Imagery and icons

Polaroid style photos, torn paper edges, doodles, stamps, pressed flowers.

## Accessibility

- Handwriting fonts are hard to read in long text: headings and short notes only.
- Keep inputs and buttons straight enough to tap; rotation can misalign hit areas.
- Textures behind text lower contrast; keep text areas on plain paper.

## Brand identity

Handwritten wordmark or stamp logo, kraft plus one ink colour. Real photos over illustrations.

## Image prompt

> Scrapbook collage, torn paper, washi tape, polaroid photos, handwritten notes, kraft paper texture, warm natural light, flat lay

## Don't

- Don't rotate body text blocks.
- Don't use more than one handwriting font.
