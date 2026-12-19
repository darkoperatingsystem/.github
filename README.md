<img src="brand/png/wordmark-on-dark.png" alt="Dark Operating System" width="600">

# darkoperatingsystem/.github

This repository holds the organisation profile and brand kit for [github.com/darkoperatingsystem](https://github.com/darkoperatingsystem).

- `profile/README.md` is the landing page GitHub shows on the organisation page.
- `brand/` holds the logo, icons, avatars and banners.
- `scripts/build_brand.py` generates every file in `brand/` and `profile/assets/` from one set of geometry and one palette. Don't edit the images by hand.

## Rebuilding

```bash
python3 scripts/build_brand.py          # regenerate the kit, then check it
python3 scripts/build_brand.py --check  # check only: sizes, no <text>, no external references
```

Needs Inkscape 1.x, ImageMagick 7 (`magick`) and the IBM Plex Sans and IBM Plex Mono fonts (SIL Open Font License). Text is converted to outlines, so the SVGs render the same without the fonts installed.

## Where each file goes

| Use | File | Size |
|:--|:--|:--|
| GitHub organisation avatar (Settings, Profile, Profile picture) | `brand/png/avatar-500.png` | 500×500 |
| Gravatar for `bil@bilism.org` ([gravatar.com](https://gravatar.com)) | `brand/png/gravatar-2048.png` | 2048×2048 |
| Other avatars (Slack, Discord, Mastodon, package registries) | `brand/png/avatar-1024.png` | 1024×1024 |
| Repository social preview (repo Settings, General, Social preview) | `brand/png/social-preview.png` | 1280×640 |
| Profile and site header, X or LinkedIn banner | `brand/png/banner-dark.png`, `banner-light.png` (`@2x` for retina) | 1500×500 |
| Email signature | `brand/png/email-signature-dark.png` or `-light.png` (`@2x` for retina) | 600×160 |
| Docs and README header | `brand/svg/wordmark-dark.svg` (on dark), `wordmark-light.svg` (on light) | 1200×300 |
| Site favicon | `brand/favicon.svg`, `brand/favicon.ico`, `brand/png/apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | |
| One-colour mark (print, stamps, watermarks) | `brand/svg/mark-white.svg`, `mark-black.svg` | 512×512 |
| Feature icons | `brand/icons/icon-*.svg` | 64×64 |

### Email signature HTML

Host the image at a stable URL (the raw GitHub URL works once this repository is public) and paste this into the mail client's HTML signature:

```html
<a href="https://github.com/darkoperatingsystem">
  <img src="https://raw.githubusercontent.com/darkoperatingsystem/.github/main/brand/png/email-signature-dark@2x.png"
       width="300" height="80" alt="Dark Operating System">
</a>
```

### Favicon tags

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="https://raw.githubusercontent.com/darkoperatingsystem/.github/main/brand/png/social-preview.png">
```

## The mark

A hexagonal shield, the shape of the original DarkOS emblem, holds an eclipsed core: the factory runs dark. One magenta light stays on, because a human keeps the halt switch and the merge button. Three spokes stand for the dependency-aware plan lattice. The `small` variant used for favicons drops the spokes and thickens the strokes so the mark stays legible at 16 px.

| Colour | Hex | Use |
|:--|:--|:--|
| Void | `#05070a` | backgrounds |
| Obsidian | `#0a0e16` | shield fill, icon panels |
| Cyan | `#00f2fe` | primary accent, links on dark |
| Blue | `#4facfe` | gradient middle, glyph strokes |
| Violet | `#7928ca` | gradient end |
| Magenta | `#ff007f` | the indicator light; use sparingly |
| Green | `#00e676` | pass / merged |
| Amber | `#ffb100` | budgets and warnings |
| Ink | `#0b1220` | text on light backgrounds |

## License

The generator script and brand assets are licensed under Apache-2.0 ([LICENSE](LICENSE)).
