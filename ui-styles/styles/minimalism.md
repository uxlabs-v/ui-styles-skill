# Minimalism

Also called: minimal, minimalist, clean

Only what is needed: lots of white space, few elements, one accent, quiet type.

**Use for:** Almost anything: SaaS, portfolios, premium products, content.  
**Avoid for:** Brands that need loud personality; it can feel generic if nothing is distinctive.

## Tokens

| Token | Value |
|-------|-------|
| `--bg` | `#FFFFFF` |
| `--surface` | `#FFFFFF` |
| `--text` | `#111111` |
| `--muted` | `#5F5F5F` |
| `--accent` | `#1F5C4A` |
| `--on-accent` | `#FFFFFF` |
| `--accent-2` | `#F2F2F2` |
| `--border` | `#E6E6E6` |
| `--radius` | `6px` |
| Heading font | DM Sans (Google Fonts) |
| Body font | DM Sans (Google Fonts) |

Contrast (WCAG AA needs 4.5:1 for body text):

- text on background: 18.9:1, pass
- text on surface: 18.9:1, pass
- muted text on background: 6.4:1, pass
- button text on accent: 7.8:1, pass

## CSS

```html
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
```

```css
:root {
  --bg: #FFFFFF;
  --surface: #FFFFFF;
  --text: #111111;
  --muted: #5F5F5F;
  --accent: #1F5C4A;
  --on-accent: #FFFFFF;
  --accent-2: #F2F2F2;
  --border: #E6E6E6;
  --radius: 6px;
  --font-head: 'DM Sans', system-ui, sans-serif;
  --font-body: 'DM Sans', system-ui, sans-serif;
}

.ui { background: var(--bg); color: var(--text); font-family: var(--font-body); }
.ui h1 { font-family: var(--font-head); color: var(--text); font-weight: 500; letter-spacing: -0.02em; }
.ui .card { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); }
.ui .btn { font-family: inherit; cursor: pointer; background: var(--accent); color: var(--on-accent); border: 0; border-radius: var(--radius); padding: 12px 20px; font-weight: 500; }
.ui .btn2 { font-family: inherit; cursor: pointer; background: transparent; color: var(--text); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 20px; font-weight: 500; }
.ui .input { font-family: inherit; color: var(--text); width: 100%; background: #fff; border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 14px; }
.ui .tag { background: var(--accent-2); color: var(--muted); border-radius: var(--radius); padding: 2px 8px; font-size: 13px; }
.ui .muted { color: var(--muted); }
.ui .input::placeholder { color: var(--muted); opacity: 1; }
.ui :focus-visible { outline: 3px solid var(--accent-2); outline-offset: 3px; }
```

The class names (`.ui`, `.card`, `.btn`, `.btn2`, `.input`, `.tag`, `.muted`) match `preview/template.html`. Map them onto the project's own components.

## Components

- Generous spacing on an 8px scale.
- Hairline borders or none; no heavy shadows.
- One accent colour used only for primary actions.
- Make one detail distinctive (a typeface, a colour) so it isn't generic.

## Imagery and icons

Few, high quality images; product shots on plain backgrounds.

## Accessibility

- Light grey text is the classic failure: keep muted text at 4.5:1 or more (#5F5F5F on white passes).
- Don't hide controls until hover; touch users can't hover.

## Brand identity

A refined sans, near black and white plus one accent, restraint as the identity.

## Image prompt

> Minimalist product scene, lots of negative space, single object, soft natural light, white and warm grey, one deep green accent

## Don't

- Don't remove labels or affordances to look cleaner.
- Don't go so plain that nothing is memorable.
