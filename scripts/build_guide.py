"""Builds murph-plus-site/guide/index.html from guide/murph-plus-guide.md.

The markdown file is the single source of truth (it is also copied into the
app repo for Claude Code). Re-run after editing it:
    python3 build_guide.py /path/to/murph-plus-site
"""
import re, sys, html, json
import markdown

root = sys.argv[1]
src = open(f"{root}/guide/murph-plus-guide.md", encoding="utf-8").read()

def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def md(text):
    out = markdown.markdown(text, extensions=["sane_lists"])
    out = re.sub(r"<h3>(.*?)</h3>", lambda m: f'<h3 id="{slug(re.sub("<[^>]+>", "", m[1]))}">{m[1]}</h3>', out)
    # Settings paths written as `code` render in the site's path style.
    return out.replace("<code>", '<span class="path">').replace("</code>", "</span>")

# Split into intro + H2 sections.
parts = re.split(r"^## (.+)$", src, flags=re.M)
intro = parts[0]
intro = re.sub(r"^# .+\n", "", intro).strip()
sections = [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]

toc, body, faq = [], [], []
n = 0
for title, text in sections:
    sid = slug(title)
    if title == "FAQ":
        qs = re.split(r"^### (.+)$", text, flags=re.M)
        items = []
        for j in range(1, len(qs), 2):
            q, a = qs[j].strip(), qs[j + 1].strip()
            faq.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": markdown.markdown(a).replace('href="/', 'href="https://murphplus.com/')}})
            items.append(
                f'<details class="faq-item" id="{slug(q)}"><summary><span>{html.escape(q)}</span>'
                f'<span class="faq-mark" aria-hidden="true"></span></summary><div class="faq-a">{md(a)}</div></details>'
            )
        toc.append(f'<li><a href="#{sid}"><span class="mono">?</span>FAQ</a></li>')
        body.append(
            f'<section class="g-sec" id="{sid}"><div class="g-head"><span class="micro accent">Questions</span>'
            f'<h2 class="d-2">FAQ</h2></div><div class="faq">{"".join(items)}</div></section>'
        )
    else:
        n += 1
        num = f"{n:02d}"
        toc.append(f'<li><a href="#{sid}"><span class="mono">{num}</span>{html.escape(title)}</a></li>')
        body.append(
            f'<section class="g-sec" id="{sid}"><div class="g-head"><span class="micro accent">Step {num}</span>'
            f'<h2 class="d-2">{html.escape(title)}</h2></div><div class="g-body">{md(text)}</div></section>'
        )

ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "url": "https://murphplus.com/guide/", "about": {"@id": "https://murphplus.com/#app"}, "mainEntity": faq}, ensure_ascii=False).replace("</", "<\\/")

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>How to use Murph+: Murph workout tracker guide and FAQ</title>
<meta name="description" content="How to use Murph+ on iPhone and Apple Watch: setting up, timing a workout, history, predictions, templates, and answers to common questions.">
<meta name="theme-color" content="#08080A">
<meta name="apple-itunes-app" content="app-id=6849665808">
<meta property="og:site_name" content="Murph+">
<meta property="og:type" content="website">
<meta property="og:title" content="How to use Murph+: guide and FAQ">
<meta property="og:description" content="Setup, Apple Watch, history, predictions and custom workouts.">
<meta property="og:url" content="https://murphplus.com/guide/">
<meta property="og:image" content="https://murphplus.com/img/share-card.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Murph+: time your Murph. Free for iPhone and Apple Watch.">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://murphplus.com/guide/">
<link rel="icon" type="image/png" href="/ds/assets/app-icon-60.png">
<link rel="apple-touch-icon" href="/ds/assets/app-icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="/ds/styles.css">
<link rel="stylesheet" href="/site.css">
<link rel="alternate" type="text/markdown" href="/guide/murph-plus-guide.md">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="wordmark" href="/" aria-label="Murph+ home">Murph<b>+</b></a>
    <nav class="nav" aria-label="Main">
      <a class="only-wide" href="/#how">How it works</a>
      <a href="/guide/" aria-current="page">Guide</a>
      <a class="only-wide" href="/privacy/">Privacy</a>
      <a href="/support/">Support</a>
    </nav>
  </div>
</header>
<main>
<section class="guide-hero">
  <div class="wrap">
    <span class="micro">Guide</span>
    <h1 class="display d-hero" style="font-size:clamp(48px,8vw,104px)">How to<br>use <span class="accent">Murph+</span></h1>
    <div class="hazard" style="max-width:226px;margin:var(--space-6) 0"></div>
    <div class="lede guide-intro">{md(intro)}</div>
  </div>
</section>
<div class="wrap guide-grid">
  <nav class="guide-toc" aria-label="Guide contents">
    <span class="micro">Contents</span>
    <ol>{"".join(toc)}</ol>
  </nav>
  <div class="guide-main">
    {"".join(body)}
    <div class="card g-end">
      <span class="micro">Still stuck?</span>
      <p class="body">Email <a href="mailto:support@murphplus.com">support@murphplus.com</a> or use Settings → Report a Problem in the app.</p>
      <p style="margin:0"><a class="btn btn-secondary" href="/support/">Support</a></p>
    </div>
  </div>
</div>
</main>
<footer class="site-foot">
  <div class="wrap">
    <div style="display:flex;flex-direction:column;gap:var(--space-3);max-width:420px">
      <a class="wordmark" href="/">Murph<b>+</b></a>
      <p class="small">Murph+ is a workout tracker, not a medical device. Heart rate, distance and predicted times are estimates. Talk to a doctor before starting a demanding exercise program.</p>
      <p class="small">© 2026 David Andrew Nemeth</p>
    </div>
    <nav aria-label="Footer">
      <a href="https://apps.apple.com/app/murph/id6849665808">App Store</a>
      <a href="/murph-workout/">Murph workout</a>
      <a href="/guide/">Guide</a>
      <a href="/privacy/">Privacy policy</a>
      <a href="/support/">Support</a>
      <a href="mailto:support@murphplus.com">Contact</a>
    </nav>
  </div>
</footer>
<script>
/* Web fonts load after the browser jumps to a #link, which shifts the page.
   Jump again once they're in, and open a FAQ answer the link points at. */
(function () {{
  if (!location.hash) return;
  var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (!el) return;
  if (el.tagName === "DETAILS") el.open = true;
  function jump() {{ requestAnimationFrame(function () {{ el.scrollIntoView(); }}); }}
  window.addEventListener("load", function () {{ document.fonts.ready.then(jump); }});
  document.fonts.ready.then(jump);
}})();
</script>
</body>
</html>
"""
open(f"{root}/guide/index.html", "w", encoding="utf-8").write(page)
print("sections:", n, "faq items:", src.count("\n### "))
