# Generates /get-together/, /walima/ and /both/ from index.html (own meta tags so WhatsApp previews match each link).
import re, os
src = open("index.html").read()
BASE = "https://ibrahimsaleem.github.io/sidra-fahad-wedding/"
pages = {
 "get-together": ("gt", "Get Together · Sidra & Fahad", "Monday, 28 December 2026 · 8:00 PM onwards · Grand Majestic, Bhopal. Tap to open your invitation.", "Get Together invitation: Monday 28 December 2026, Grand Majestic, Bhopal"),
 "walima": ("walima", "Dawat-e-Walima · Sidra & Fahad", "Tuesday, 5 January 2027 · 8:00 PM onwards · Four Seasons Lawn, Bhopal. Tap to open your invitation.", "Dawat-e-Walima invitation: Tuesday 5 January 2027, Four Seasons Lawn, Bhopal"),
 "both": ("both", "Get Together & Walima · Sidra & Fahad", "Get Together: Mon 28 Dec 2026 · Dawat-e-Walima: Tue 5 Jan 2027 · Bhopal. Tap to open your invitation.", "Invitation to the Get Together and Dawat-e-Walima, Bhopal"),
}
img = {"get-together": "preview-gt.jpg", "walima": "preview-walima.jpg", "both": "preview-both.jpg"}
def setmeta(h, key, val, attr="property"):
    val = val.replace("&", "&amp;")
    h, n = re.subn(r'(<meta %s="%s" content=")[^"]*"' % (attr, re.escape(key)), lambda m: m.group(1) + val + '"', h)
    assert n == 1, key
    return h
for slug, (mode, title, desc, alt) in pages.items():
    h = src
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title.replace("&", "&amp;"), h, count=1)
    h = setmeta(h, "description", desc, "name")
    h = setmeta(h, "og:title", title); h = setmeta(h, "og:description", desc)
    h = setmeta(h, "og:image", BASE + img[slug]); h = setmeta(h, "og:image:alt", alt)
    h = setmeta(h, "twitter:title", title, "name"); h = setmeta(h, "twitter:description", desc, "name")
    h = setmeta(h, "twitter:image", BASE + img[slug], "name")
    h = h.replace("<script>\n/* ============ EDIT", '<script>window.MODE="%s"</script>\n<script>\n/* ============ EDIT' % mode, 1)
    assert 'window.MODE="%s"' % mode in h
    os.makedirs(slug, exist_ok=True)
    open(slug + "/index.html", "w").write(h)
print("built", list(pages))
