---
name: ui-styles
description: "Applies one of 22 visual styles to a UI concept, an existing interface or a brand identity, with ready tokens, CSS, component rules, accessibility fixes and image prompts. Styles are Claymorphism, Cybercore, Neo-Brutalism, Scrapbook, Surrealism, Y2K, Pixel Art, Synthwave, Glassmorphism, Neumorphism, Bento Grid, Editorial, Swiss, Minimalism, Maximalism, Luxury Typography, Conceptual Sketch, Ethereal, Bohemian, Victorian, Cyberpunk and Wabi-Sabi. Also recommends a style for a product, mixes two styles and builds a preview page. Use when someone names one of these styles, types /ui-styles, asks to restyle a UI, wants a moodboard or brand direction, or asks which visual style fits their product."
---

# UI styles

22 visual styles, each with tokens you can use straight away and the judgement to use them well. Every style file is checked for WCAG AA text contrast.

## The styles

Read only the file you need.

| Style | File | Mood | Good for |
|-------|------|------|----------|
| Claymorphism | `styles/claymorphism.md` | puffy, toy like 3D | kids, onboarding, playful fintech |
| Cybercore | `styles/cybercore.md` | early internet tech chaos | music, drops, Gen Z campaigns |
| Neo-Brutalism | `styles/neo-brutalism.md` | thick outlines, hard shadows | startups, creative tools, portfolios |
| Scrapbook | `styles/scrapbook.md` | paper, tape, handwriting | personal sites, journaling, events |
| Surrealism | `styles/surrealism.md` | dreamlike, impossible objects | campaigns, art, storytelling |
| Y2K Aesthetic | `styles/y2k.md` | chrome, bubbles, iridescence | fashion, beauty, music |
| Pixel Art | `styles/pixel-art.md` | retro game sprites | games, gamified learning |
| Synthwave | `styles/synthwave.md` | 80s neon sunset | music, gaming, nightlife |
| Glassmorphism | `styles/glassmorphism.md` | frosted glass over colour | media players, overlays, heroes |
| Neumorphism | `styles/neumorphism.md` | soft extruded plastic | small control panels only |
| Bento Grid | `styles/bento-grid.md` | tidy tile grid | feature overviews, dashboards |
| Editorial Design | `styles/editorial.md` | magazine layout | blogs, case studies, publishing |
| Swiss Design | `styles/swiss.md` | strict grid, sans, red | design systems, agencies |
| Minimalism | `styles/minimalism.md` | only what is needed | almost anything |
| Maximalism | `styles/maximalism.md` | more is more | festivals, fashion, food |
| Luxury Typography | `styles/luxury-typography.md` | quiet expensive serif | fashion, hotels, jewellery |
| Conceptual Sketch | `styles/conceptual-sketch.md` | hand drawn notebook | early concepts, explainers |
| Ethereal | `styles/ethereal.md` | airy pastel glow | wellness, beauty, weddings |
| Bohemian | `styles/bohemian.md` | earthy, organic, textile | lifestyle, cafes, crafts |
| Victorian | `styles/victorian.md` | ornate, burgundy and brass | books, games, tea and whisky |
| Cyberpunk | `styles/cyberpunk.md` | dystopian neon HUD | games, esports, dark dev tools |
| Wabi-Sabi | `styles/wabi-sabi.md` | imperfect, natural, calm | ceramics, slow living |

Match loosely: "brutalist", "glass UI", "boho", "80s neon", "magazine look" all map to a style. Each style file lists its other names at the top.

## What people ask for, and what to do

### "Make this in [style]" or "restyle my UI"
1. Read the style file.
2. Find the project's existing components (in Claude Code, look at the CSS, Tailwind config or component files). Map the style's tokens onto them: colours to the theme, radius and shadows to the component styles, fonts to the type scale. Do not invent a parallel set of components.
3. For Tailwind, translate tokens into `theme.extend` (colors, borderRadius, boxShadow, fontFamily).
4. Keep layout, content and behaviour. A style change is a visual change.
5. Apply the style's accessibility notes, not just its look.

### "Build a concept in [style]"
Start from `preview/template.html`: paste the style's font link and CSS block, then build the screens the user describes with the same class names. Show the result, or in Claude Code save it and open it in a browser.

### "Which style fits my product?"
Ask nothing if the product is clear. Recommend two or three styles from the table with one line each on why, plus one style to avoid and why. Consider audience, how long people use it each day, and how much data it shows. Dense, daily tools suit Minimalism, Swiss or Bento; campaigns and brands can go louder.

### "Brand identity" or "moodboard in [style]"
From the style file's Brand identity, Imagery and Image prompt sections, give: a palette with hex values and roles, a type pairing, a logo direction, three image prompts tailored to their brand (adapt the template prompt with their product and subject), and three do and don't rules. Do not generate a logo that copies a real brand.

### "Mix [style A] with [style B]"
Pick one as the base (layout, type, colour) and borrow one or two signature details from the other (a shadow, a texture, a shape). Say clearly which is which. Mixing two full styles usually looks like neither.

### "Show me all the styles"
Open `preview/gallery.html`, which shows the same home screen in all 22 styles, each titled with its style name.

## Rules

- **Readable first.** Every style here passes WCAG AA for body text with its default tokens. If you change colours, keep text at 4.5:1 or better and UI boundaries at 3:1. Never put body text on patterns, glows or busy images.
- **Respect motion settings.** Glitch, float, sparkle and glow animations must stop under `prefers-reduced-motion`.
- **Focus stays visible** in every style, including clipped or shadow heavy ones.
- **Style serves the product.** If a style hurts the task (Neumorphism for a long form, Pixel Art for a contract), say so and suggest a lighter use, such as only the hero or the empty states.
- **No copying.** Use the style, not someone's specific brand, game UI, logo or artwork.
- **Free fonts.** All default fonts are on Google Fonts. Mention licensed alternatives only as options.
