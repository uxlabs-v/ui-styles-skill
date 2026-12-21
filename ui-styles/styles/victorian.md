# Victorian

Also called: vintage, ornate, gothic, antique

Ornate 19th century: parchment, deep burgundy and brass, decorative frames, flourishes and old style serifs.

**Use for:** Books, games, theatre, whisky and tea brands, history, fantasy, invitations.  
**Avoid for:** Modern SaaS and fast transactional flows.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#F1E6CF` |
| `--surface` | `#FAF3E3` |
| `--text` | `#2B1B17` |
| `--muted` | `#5A4636` |
| `--accent` | `#7B1E3A` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#B08D57` |
| `--border` | `#7A5C3A` |
| `--radius` | `2px` |
| Heading font | IM Fell English (Google Fonts) |
| Body font | EB Garamond (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 13.3:1, pass
- text on surface: 14.9:1, pass
- muted text on background: 7.2:1, pass
- button text on accent: 10.1:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English&family=EB+Garamond:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #F1E6CF;
  --surface: #FAF3E3;
  --text: #2B1B17;
  --muted: #5A4636;
  --accent: #7B1E3A;
  --on-accent: #FFFFFF;
  --accent-2: #B08D57;
  --border: #7A5C3A;
  --radius: 2px;
  --font-head: 'IM Fell English', serif;
  --font-body: 'EB Garamond', Georgia, serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-size: 2.6rem; line-height: 1.05; }
.ui .card { background: var(--surface); border: 3px double var(--border); outline: 1px solid var(--accent-2); outline-offset: -9px; padding: 28px; }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 2px solid var(--accent-2); padding: 12px 24px; font-family: var(--font-body); font-size: 17px; letter-spacing: .05em; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 1px solid var(--border); padding: 12px 24px; font-family: var(--font-body); font-style: italic; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff8ec; border: 1px solid var(--border); padding: 10px 12px; font-family: var(--font-body); font-size: 17px; }
.ui .tag { color: var(--accent); font-variant: small-caps; letter-spacing: .1em; border-bottom: 1px solid var(--accent-2); }
.ui .card::after { content: '\2766'; display: block; text-align: center; color: var(--accent-2); margin-top: 12px; font-size: 20px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Double borders and inset frames.
- Ornamental dividers and fleurons.
- Old style serif with small caps for labels.
- Parchment or dark wallpaper tones.

## Imagery and icons

Engravings, botanical plates, filigree, sepia photographs, damask patterns.

## Accessibility

- Distressed or very ornate display fonts are for headings only; body in a readable serif at 17px or more.
- Parchment textures behind text must stay light enough for contrast.

## Brand identity

Engraved style wordmark, burgundy and brass, a crest or monogram.

## Image prompt

> Victorian ornate design, engraved illustration, filigree frame, parchment and burgundy, brass details, antique botanical plate, vintage typography

## Don't

- Don't use real heraldry or trademarks.
- Don't decorate every element; frame the key ones.
