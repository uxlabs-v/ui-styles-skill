# Conceptual Sketch

Also called: sketch, hand drawn, wireframe sketch, doodle

Hand drawn concept: pencil lines, wobbly boxes, highlighter and notes, like a page from a designer's notebook.

**Use for:** Early concept presentations, explainers, education, playful brand moments, low fidelity prototypes.  
**Avoid for:** Final production UI where precision matters, finance and legal.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FAFAF6` |
| `--surface` | `#FFFFFF` |
| `--text` | `#2B2B2B` |
| `--muted` | `#555555` |
| `--accent` | `#2F5E99` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#FFE066` |
| `--border` | `#2B2B2B` |
| `--radius` | `255px 15px 225px 15px / 15px 225px 15px 255px` |
| Heading font | Architects Daughter (Google Fonts) |
| Body font | Patrick Hand (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 13.5:1, pass
- text on surface: 14.2:1, pass
- muted text on background: 7.1:1, pass
- button text on accent: 6.6:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Architects+Daughter&family=Patrick+Hand&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FAFAF6;
  --surface: #FFFFFF;
  --text: #2B2B2B;
  --muted: #555555;
  --accent: #2F5E99;
  --on-accent: #FFFFFF;
  --accent-2: #FFE066;
  --border: #2B2B2B;
  --radius: 255px 15px 225px 15px / 15px 225px 15px 255px;
  --font-head: 'Architects Daughter', system-ui, sans-serif;
  --font-body: 'Patrick Hand', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); background-image: linear-gradient(#E9EEF5 1px, transparent 1px), linear-gradient(90deg, #E9EEF5 1px, transparent 1px); background-size: 20px 20px; font-size: 19px; }
.ui h1 { font-family: var(--font-head); color: var(--text); }
.ui .card { background: var(--surface); border: 2px solid var(--border); border-radius: var(--radius); box-shadow: 3px 4px 0 rgba(0,0,0,.12); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 2px solid var(--border); border-radius: 15px 225px 15px 255px / 255px 15px 225px 15px; padding: 10px 20px; font-family: var(--font-head); }
.ui .btn2 { font-family: inherit; cursor: pointer; background: #fff; color: var(--text); border: 2px dashed var(--border); border-radius: 225px 15px 255px 15px / 15px 255px 15px 225px; padding: 10px 20px; font-family: var(--font-head); }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 2px solid var(--border); border-radius: 225px 10px 205px 10px / 10px 205px 10px 225px; padding: 10px 14px; font-family: var(--font-body); font-size: 19px; }
.ui .tag { background: linear-gradient(transparent 45%, var(--accent-2) 45%); padding: 0 4px; font-family: var(--font-head); }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Wobbly borders with the uneven border radius trick.
- Grid or dot paper background.
- Highlighter marks behind key words, arrows and margin notes.
- Hand drawn icons (or Rough.js for generated shapes).

## Imagery and icons

Pencil and marker sketches, annotated wireframes, sticky notes, arrows.

## Accessibility

- Handwriting fonts at 18px or more, and keep long paragraphs in a plain font if needed.
- Make sure the sketchy look doesn't hide which elements are interactive.

## Brand identity

Hand lettered wordmark, ink black, pencil blue and highlighter yellow.

## Image prompt

> Conceptual hand drawn sketch, pencil and marker on grid paper, annotated wireframe, arrows and notes, yellow highlighter, designer notebook

## Don't

- Don't present final work in it; people read it as unfinished.
- Don't mix sketchy and pixel perfect elements on one screen.
