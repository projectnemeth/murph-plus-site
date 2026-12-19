# murph-plus-site

Marketing site for **Murph+**, the Murph workout tracker for iPhone and Apple Watch.
Plain static HTML and CSS, no build step. Hosted on Cloudflare Pages.

| Path | What it is |
| --- | --- |
| `/` | Landing page |
| `/privacy/` | Privacy policy (App Store "Privacy Policy URL") |
| `/support/` | Support page (App Store "Support URL") |
| `ds/` | Murph+ design system tokens, copied unchanged from the design system project |
| `site.css` | Page layout built only from those tokens |

The privacy and support text mirrors `docs/app-store/privacy-policy.md` and
`docs/app-store/support.md` in the app repo. Change them together.

## Deploy

Cloudflare Pages builds from `main`: no build command, output directory `/`.
Every push to `main` goes live; other branches get preview URLs.

## Local preview

```sh
python3 -m http.server 8000
```
