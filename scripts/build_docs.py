"""Rebuilds the text of privacy/index.html and support/index.html from content/*.md.

The markdown is copied from the app repo (docs/app-store/). Page headers and
footers stay in the HTML files.
    python3 scripts/build_docs.py .
"""
import re, sys
import markdown
root = sys.argv[1] if len(sys.argv) > 1 else "."
STORE = "https://apps.apple.com/app/murph/id6849665808"
MAIL = "mailto:support@murphplus.com?subject=Murph%2B%20support"

def paths(h):
    # Settings paths ("Settings → A → B") in the site's path style.
    step = r"(?:\[your\s+name\]|Data\s+Access\s+&(?:amp;)?\s+Devices|Privacy\s+&(?:amp;)?\s+Security|Manage\s+Account\s+Storage|Location\s+Services|Report\s+a\s+Problem|Export\s+history|Leave\s+a\s+tip|Live\s+Activities|Delete\s+Data|Health|iCloud|Apps|Murph\+)"
    return re.sub(rf"Settings(?:\s*→\s*{step})+", lambda m: '<span class="path">' + re.sub(r"\s+", " ", m[0]) + "</span>", h)

def render(text):
    return paths(markdown.markdown(text, extensions=["sane_lists"]).replace("https://murphplus.com/privacy", "/privacy/"))

def put(page, body, micro=None):
    f = f"{root}/{page}/index.html"; s = open(f, encoding="utf-8").read()
    a = s.index('<div class="hazard"></div>') + len('<div class="hazard"></div>'); b = s.index("</div>\n</section>\n</main>")
    s = s[:a] + "\n" + body + "\n" + s[b:]
    if micro: s, n = re.subn(r'<span class="micro">Effective [^<]*</span>', f'<span class="micro">{micro}</span>', s); assert n == 1
    open(f, "w", encoding="utf-8").write(s)

src = open(f"{root}/content/privacy-policy.md", encoding="utf-8").read()
date = re.search(r"^\*(Effective [^*]+)\*$", src, re.M)[1]
text = src.split("*\n", 1)[1].strip()
lead, rest = text.split("\n## ", 1)
intro, short = re.split(r"The short version:\s*", lead, maxsplit=1)
body = render(intro.strip()) + '\n<div class="short"><p><strong>The short version:</strong> ' + markdown.markdown(short.strip())[3:] + "</div>\n" + render("## " + rest)
put("privacy", body, date)

src = open(f"{root}/content/support.md", encoding="utf-8").read()
text = re.sub(r"^# .+\n", "", src).strip()
# A bold first line is a question: make it a heading.
text = re.sub(r"^\*\*([^*\n]+[?.])\*\*[ \n]", r"### \1\n\n", text, flags=re.M)
text = re.sub(r"^### (.+)\.$", r"### \1", text, flags=re.M)
lead, rest = text.split("\n## ", 1)
get, rest = ("## " + rest).split("\n## ", 1)
body = (render(lead) + f'\n<p>Murph+ is free on the <a href="{STORE}">App Store</a>. It needs iOS 17 or later; the Apple Watch app needs watchOS 10 or later.</p>\n'
        + render(get).replace("mailto:support@murphplus.com", MAIL)
        + f'\n<p><a class="btn btn-primary" style="color:var(--text-on-accent)" href="{MAIL}">Email support</a></p>\n' + render("## " + rest))
put("support", body)
print("built privacy and support:", date)
