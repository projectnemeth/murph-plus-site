# murph-plus-site

Marketing site for **Murph+**, the Murph workout tracker for iPhone and Apple Watch.
Plain static HTML and CSS, no build step. Hosted on Cloudflare Pages at https://murphplus.com (www redirects to the bare domain).

| Path | What it is |
| --- | --- |
| `/` | Landing page |
| `/privacy/` | Privacy policy (App Store "Privacy Policy URL") |
| `/support/` | Support page (App Store "Support URL") |
| `/guide/` | Walkthrough and FAQ, built from `guide/murph-plus-guide.md` |
| `ds/` | Murph+ design system tokens, copied unchanged from the design system project |
| `site.css` | Page layout built only from those tokens |

The privacy and support text mirrors `docs/app-store/privacy-policy.md` and
`docs/app-store/support.md` in the app repo. Change them together.

## Guide

`guide/murph-plus-guide.md` is the source of truth for the walkthrough and FAQ. A copy lives in the app repo at `docs/user-guide.md` for Claude Code. After editing it, rebuild the page:

```sh
pip install markdown
python3 scripts/build_guide.py .
```

## Deploy

Cloudflare Pages builds from `main`: no build command, output directory `/`.
Every push to `main` goes live; other branches get preview URLs.

## Email

`support@murphplus.com` is a Cloudflare Email Routing forward to the owner's Gmail, which sends replies as that address.

## Local preview

```sh
python3 -m http.server 8000
```
