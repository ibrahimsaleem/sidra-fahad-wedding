# Generates /get-together/, /walima/ and /nikah/ from index.html (own meta tags so WhatsApp previews match each link).
# Root index.html = all four events. Nikah + Reception are in every link.
import re, os, shutil
src = open("index.html").read()
BASE = "https://ibrahimsaleem.github.io/sidra-fahad-wedding/"
pages = {
 "get-together": ("nrg", "preview-nrg.jpg", "Sidra weds Fahad · You are invited",
   "Nikah & Reception, Friday 1 January 2027, plus the Get Together on Monday 28 December 2026 · Bhopal. Tap to open your invitation.",
   "Wedding invitation: Nikah and Reception 1 January 2027, Get Together 28 December 2026, Bhopal"),
 "walima": ("nrw", "preview-nrw.jpg", "Sidra weds Fahad · You are invited",
   "Nikah & Reception, Friday 1 January 2027, plus the Dawat-e-Walima on Tuesday 5 January 2027 · Bhopal. Tap to open your invitation.",
   "Wedding invitation: Nikah and Reception 1 January 2027, Dawat-e-Walima 5 January 2027, Bhopal"),
 "nikah": ("nr", "preview-2.jpg", "Sidra weds Fahad · You are invited",
   "Friday, 1 January 2027 · Nikah & Reception · Bhopal. Tap to open your invitation.",
   "Wedding invitation: Sidra weds Fahad, Friday 1 January 2027, Bhopal"),

 "mehendi": ("m", "preview-me.jpg", "Sidra weds Fahad · You are invited",
   "Mehendi on Thursday 31 December 2026, 1:00 PM onwards · Saleha Manzil, Bhopal. Tap to open your invitation.",
   "Mehendi invitation: Thursday 31 December 2026, Saleha Manzil, Bhopal"),
 "get-together-only": ("g", "preview-g.jpg", "Sidra weds Fahad · You are invited",
   "Get Together on Monday 28 December 2026, 8:00 PM onwards · Grand Majestic, Bhopal. Tap to open your invitation.",
   "Get Together invitation: Monday 28 December 2026, Grand Majestic, Bhopal"),
 "walima-only": ("w", "preview-w.jpg", "Sidra weds Fahad · You are invited",
   "Dawat-e-Walima on Tuesday 5 January 2027, 8:00 PM onwards · Four Seasons Lawn, Bhopal. Tap to open your invitation.",
   "Dawat-e-Walima invitation: Tuesday 5 January 2027, Four Seasons Lawn, Bhopal"),
 "get-together-walima": ("gw", "preview-gw.jpg", "Sidra weds Fahad · You are invited",
   "Get Together on Monday 28 December 2026 and Dawat-e-Walima on Tuesday 5 January 2027 · Bhopal. Tap to open your invitation.",
   "Invitation to the Get Together and Dawat-e-Walima, Bhopal"),
}
def setmeta(h, key, val, attr="property"):
    val = val.replace("&", "&amp;")
    h, n = re.subn(r'(<meta %s="%s" content=")[^"]*"' % (attr, re.escape(key)), lambda m: m.group(1) + val + '"', h)
    assert n == 1, key
    return h
shutil.rmtree("both", ignore_errors=True)
for slug, (mode, image, title, desc, alt) in pages.items():
    h = src
    h = setmeta(h, "description", desc, "name")
    h = setmeta(h, "og:title", title); h = setmeta(h, "og:description", desc)
    h = setmeta(h, "og:image", BASE + image); h = setmeta(h, "og:image:alt", alt)
    h = setmeta(h, "twitter:title", title, "name"); h = setmeta(h, "twitter:description", desc, "name")
    h = setmeta(h, "twitter:image", BASE + image, "name")
    h = h.replace("<script>\n/* ============ EDIT", '<script>window.MODE="%s"</script>\n<script>\n/* ============ EDIT' % mode, 1)
    assert 'window.MODE="%s"' % mode in h
    os.makedirs(slug, exist_ok=True)
    open(slug + "/index.html", "w").write(h)
print("built", list(pages))
