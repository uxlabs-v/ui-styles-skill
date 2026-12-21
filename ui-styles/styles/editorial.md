# Editorial Design

Also called: editorial, magazine, publication

Magazine layout: big serif headlines, columns, rules, pull quotes and confident white space.

**Use for:** Blogs, case studies, publishing, culture brands, long reads, portfolio write ups.  
**Avoid for:** Dense apps and dashboards.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FBF8F3` |
| `--surface` | `#FBF8F3` |
| `--text` | `#141414` |
| `--muted` | `#555048` |
| `--accent` | `#A8231A` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#E9E1D3` |
| `--border` | `#141414` |
| `--radius` | `0px` |
| Heading font | Playfair Display (Google Fonts) |
| Body font | Source Serif 4 (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 17.4:1, pass
- text on surface: 17.4:1, pass
- muted text on background: 7.5:1, pass
- button text on accent: 7.2:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Source+Serif+4:wght@400;600&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FBF8F3;
  --surface: #FBF8F3;
  --text: #141414;
  --muted: #555048;
  --accent: #A8231A;
  --on-accent: #FFFFFF;
  --accent-2: #E9E1D3;
  --border: #141414;
  --radius: 0px;
  --font-head: 'Playfair Display', serif;
  --font-body: 'Source Serif 4', Georgia, serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 900; font-size: 2.8rem; line-height: 1.02; letter-spacing: -0.02em; }
.ui .card { background: var(--surface); border-top: 3px solid var(--border); border-bottom: 1px solid var(--border); padding-top: 16px; }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--text); color: #fff; border: 0; padding: 12px 22px; font-family: var(--font-body); font-weight: 600; letter-spacing: .05em; text-transform: uppercase; font-size: 13px; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--accent); border: 0; border-bottom: 2px solid var(--accent); padding: 12px 0; font-weight: 600; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: transparent; border: 0; border-bottom: 1px solid var(--border); padding: 10px 0; font-family: var(--font-body); }
.ui .tag { color: var(--accent); text-transform: uppercase; letter-spacing: .15em; font-size: 12px; font-weight: 600; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- A strong typographic scale (at least 3:1 between headline and body).
- Thin and thick rules to separate sections.
- Kicker labels in small caps above headlines; pull quotes and drop caps.
- Multi column text on wide screens, generous margins.

## Imagery and icons

Full bleed photography, black and white portraits, captions in small italic.

## Accessibility

- Keep line length to 60 to 75 characters.
- Thin serif text needs at least 18px body on screen.

## Brand identity

A distinctive serif masthead, black and off white plus one ink red.

## Image prompt

> Editorial magazine layout, large serif headline, black and off white, thin rules, full bleed black and white photograph, elegant whitespace, print design

## Don't

- Don't centre long text.
- Don't use more than two type families.
