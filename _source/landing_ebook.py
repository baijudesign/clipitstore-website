"""
Ebook sales page (Malayalam), for Meta ads later. Writes /ebook/index.html.
Run from the repo root:  python3 _source/landing_ebook.py

When the ebook changes:
  1. Edit N_CH, QUESTIONS and the text below to match the new draft.
     If the ebook source is on this computer, the script checks the chapter count and warns:
       EBOOK_SRC=/path/to/ebook.html python3 _source/landing_ebook.py
  2. Refresh the pictures:  python3 _source/ebook_shots.py <ebook.pdf> <ebook source folder>

This page must not give the book away (Baiju, 2026-12-27): no costs, prices, profit figures, tool lists,
steps or tips. Ask the question here and leave the answer in the book.

STATUS
  "soon": not on sale. Buttons ask to be told on WhatsApp when it is ready, and search engines are kept out.
  "live": on sale. Buttons say buy. They open BUY_URL if it is set, otherwise WhatsApp.
          Before going live, also add the page to sitemap.xml and link it from the home page (build.py).
"""
import html, json, os, re, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://clipitstore.in"
PATH = "/ebook/"
WA = "917994016295"
INSTAGRAM = "clipitstore.in"
PIXEL_ID = "1166217972785443"   # empty = no tracking code

STATUS = "soon"
BUY_URL = ""                    # payment page link, when there is one
PRICE = 299                     # planned price in rupees

BOOK = {"title": "ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ്"}
N_CH = 14   # chapters in the ebook

# Questions the book answers. Never put the answer here.
QUESTIONS = [
    "ഇത് എനിക്ക് പറ്റിയ ബിസിനസ് ആണോ?",
    "കയ്യിലുള്ള ബജറ്റിൽ എങ്ങനെ തുടങ്ങാം?",
    "മെഷീൻ വാങ്ങുമ്പോൾ പൈസ വെറുതെ പോകാതിരിക്കാൻ എന്ത് നോക്കണം?",
    "ഒരു മാഗ്നറ്റിന് എത്ര വില ഇട്ടാൽ മുതലാകും?",
    "ആദ്യത്തെ കസ്റ്റമറെ എവിടെ കണ്ടെത്തും?",
    "സ്റ്റാളിൽ വന്ന കസ്റ്റമർ വാങ്ങാതെ പോകുന്നത് എന്തുകൊണ്ട്?",
    "കമ്പനികളുടെ ബൾക്ക് ഓർഡറിന് എന്ത് റേറ്റ് പറയണം?",
    "ലൈസൻസും GST‑യും എപ്പോഴാണ് നോക്കേണ്ടത്?",
    "പണി കുറച്ച് വരുമാനം കൂട്ടാൻ എന്ത് ചെയ്യാം?",
    "ആദ്യത്തെ 30 ദിവസം എന്ത്, ഏത് ക്രമത്തിൽ ചെയ്യണം?",
]

SAMPLES = [("cost", "ഒരു ഓർഡറിന്റെ കണക്ക്"), ("ways", "വരുമാനം കൂട്ടാനുള്ള വഴികൾ"), ("plan", "30 ദിവസത്തെ പ്ലാൻ")]

FOR = [("വീട്ടമ്മമാർക്ക്", "വീട്ടിൽ ഇരുന്ന് ചെയ്യാവുന്ന ഒരു പണി നോക്കുകയാണെങ്കിൽ."),
       ("സ്റ്റുഡന്റ്സിന്", "പഠനത്തിനൊപ്പം സ്വന്തമായി എന്തെങ്കിലും തുടങ്ങണമെങ്കിൽ."),
       ("ജോലിയുള്ളവർക്ക്", "ശനിയും ഞായറും ഒരു സൈഡ് ബിസിനസ് നോക്കുന്നെങ്കിൽ."),
       ("ഗൾഫിൽ നിന്ന് തിരിച്ചെത്തിയവർക്ക്", "നാട്ടിൽ ചെറുതായി ഒന്ന് തുടങ്ങണമെങ്കിൽ.")]
NOT_FOR = ["ഒന്നും ചെയ്യാതെ പൈസ വരണം എന്നാണെങ്കിൽ. മാഗ്നറ്റ് ഉണ്ടാക്കുന്നതും വിൽക്കുന്നതും പണി തന്നെയാണ്.",
           "ആദ്യ മാസം തന്നെ വലിയ ലാഭം വേണം എന്നാണെങ്കിൽ. ഞാൻ അങ്ങനെ ഒരു ഉറപ്പ് തരുന്നില്ല."]

LIVE = STATUS == "live"
CTA = f"₹{PRICE}-ന് ബുക്ക് വാങ്ങൂ" if LIVE else "റെഡിയാകുമ്പോൾ അറിയിക്കൂ"
CTA_NOTE = "" if LIVE else "WhatsApp തുറക്കും. മെസ്സേജ് അയച്ചാൽ മതി, ഇപ്പോൾ പൈസ വേണ്ട."
MSG = ("ഹലോ Clipit Store, എനിക്ക് ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ് ഇ-ബുക്ക് വാങ്ങണം." if LIVE else
       "ഹലോ Clipit Store, ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ് ഇ-ബുക്ക് റെഡിയാകുമ്പോൾ എന്നെ അറിയിക്കണേ.")
HREF = (LIVE and BUY_URL) or f"https://wa.me/{WA}?text={urllib.parse.quote(MSG)}"

FAQ = [
    ("ഇത് പ്രിന്റ് ചെയ്ത ബുക്കാണോ?", "അല്ല, ഇ-ബുക്കാണ് (PDF). ഫോണിലും ലാപ്ടോപ്പിലും വായിക്കാം."),
    ("ബുക്ക് ഏത് ഭാഷയിലാണ്?", "മലയാളത്തിൽ. നമ്മൾ സംസാരിക്കുന്ന സാധാരണ മലയാളത്തിൽ തന്നെ."),
    ("എനിക്ക് ഒരു മുൻപരിചയവും ഇല്ല. പറ്റുമോ?", "ആദ്യമായി തുടങ്ങുന്ന ആളെ മനസ്സിൽ കണ്ടാണ് ഞാൻ ഇത് എഴുതിയത്. ആദ്യം മുതൽ ഓരോന്നായി പറയുന്നുണ്ട്."),
    ("ബുക്ക് വാങ്ങിയാൽ മാത്രം മതിയോ? വേറെ ചെലവുണ്ടോ?", "ഉണ്ട്. ബിസിനസ് തുടങ്ങാൻ മെഷീനും സാധനങ്ങളും വാങ്ങണം. അതിന് വേറെ പൈസ വേണം. എത്ര വേണ്ടിവരും എന്ന കണക്ക് ബുക്കിലുണ്ട്. അത് കണ്ടിട്ട് തുടങ്ങണോ എന്ന് തീരുമാനിക്കാം."),
    ("എനിക്ക് എത്ര ലാഭം കിട്ടും?", "അത് ഞാൻ ഉറപ്പ് പറയില്ല. സ്ഥലവും വിലയും നിങ്ങളുടെ അധ്വാനവും അനുസരിച്ച് മാറും. എന്റെ സ്വന്തം കണക്കുകൾ ബുക്കിൽ തുറന്ന് എഴുതിയിട്ടുണ്ട്."),
    ("ബുക്കിനൊപ്പം മെഷീൻ കിട്ടുമോ?", "ഇല്ല, ഇത് ബുക്ക് മാത്രമാണ്."),
]
if not LIVE:
    FAQ.append(("ബുക്ക് എപ്പോൾ കിട്ടും?", "ഞാൻ ഇപ്പോൾ ബുക്ക് എഴുതി തീർക്കുകയാണ്. WhatsApp-ൽ ഒരു മെസ്സേജ് അയച്ചാൽ റെഡിയാകുമ്പോൾ അറിയിക്കാം."))

e = html.escape
IMG = "/assets/img/products/"
EB = "/assets/img/ebook/"
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg>'
ICON = "" if (LIVE and BUY_URL) else WA_ICON

CSS = """
.eb { background: #fff; }
.eb-w { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
.eb h2 { font-size: clamp(1.75rem, 4vw, 2.5rem); margin-bottom: 12px; text-wrap: balance; }
.eb p { font-size: 1.08rem; color: var(--ink); }
.eb section { padding: 72px 0; }
.eb-top { background: var(--yellow); border-bottom: 3px solid var(--navy); }
.eb-top .eb-w { display: flex; align-items: center; justify-content: space-between; padding-top: 6px; padding-bottom: 6px; }
.eb-top img { height: 76px; width: auto; }
.eb-top a:last-child { font-weight: 700; text-decoration: underline; text-underline-offset: 4px; padding: 10px 0; }
.eb .eb-hero { background: var(--navy); color: #fff; padding: 56px 0 64px; overflow: hidden; }
.eb-hero .eb-w { display: grid; grid-template-columns: 1.15fr .85fr; gap: 24px 64px; align-items: center; }
.eb-hero .a, .eb-hero .c { grid-column: 1; }
.eb-hero .a { align-self: end; } .eb-hero .c { align-self: start; position: relative; z-index: 1; }
.eb-hero .b { grid-column: 2; grid-row: 1 / span 2; }
.eb-kind { color: var(--yellow) !important; font-weight: 700; font-family: "Anek ML Cond", sans-serif !important; margin-bottom: 8px; }
.eb-hero h1 { font-size: clamp(2.5rem, 6.4vw, 4.3rem); line-height: 1.16 !important; text-wrap: balance; }
.eb-hero .c p { color: #DCE1FF; max-width: 34em; }
.eb-price { display: flex; align-items: baseline; gap: 12px; margin: 20px 0 16px; }
.eb-price b { font-family: "Fredoka", sans-serif; font-size: 2.8rem; line-height: 1; color: var(--yellow); }
.eb-price span { color: #DCE1FF; }
.eb-cta { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 58px; padding: 12px 26px; border-radius: 14px; background: var(--yellow); color: var(--navy); font-family: "Anek ML Cond", sans-serif; font-weight: 800; font-size: 1.22rem; line-height: 1.3; text-align: center; transition: transform .15s; }
.eb-cta:hover { transform: translateY(-2px); }
.eb-cta svg { width: 24px; height: 24px; flex: none; }
.eb .eb-note { font-size: .95rem; margin-top: 10px; }
.eb-book { width: min(330px, 78%); margin: 0 auto; perspective: 1400px; position: relative; }
.eb-book .bk { position: relative; transform: rotateY(-20deg) rotateX(3deg); transform-style: preserve-3d; }
.eb-book .bk img { width: 100%; height: auto; border-radius: 3px 8px 8px 3px; box-shadow: 0 34px 50px -12px rgba(0,0,0,.6); }
.eb-book .bk::before { content: ""; position: absolute; top: 1%; right: -15px; width: 30px; height: 98%; background: repeating-linear-gradient(90deg, #fff 0 2px, #cfd3e6 2px 3px); transform: rotateY(72deg); }
.eb-book .mg { position: absolute; width: 46%; height: auto; aspect-ratio: 1; object-fit: cover; border-radius: 10px; box-shadow: 0 12px 24px rgba(0,0,0,.5); }
.eb-book .m1 { left: -10%; bottom: 11%; transform: rotate(-8deg); }
.eb .eb-facts { background: var(--yellow); padding: 26px 0; }
.eb-facts ul { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; list-style: none; }
.eb-facts b { display: block; font-family: "Fredoka", "Anek ML Cond", sans-serif; font-size: clamp(1.5rem, 4vw, 2.3rem); line-height: 1.2; }
.eb-facts span { font-weight: 500; line-height: 1.35; display: block; }
.eb-two { display: grid; grid-template-columns: 1fr 1fr; gap: 56px; align-items: center; }
.eb-two > img { width: 100%; height: auto; aspect-ratio: 1; object-fit: cover; border-radius: 20px; }
.eb-two p + p, .eb-letter p + p { margin-top: 14px; }
.eb .eb-letter { background: var(--yellow-soft); }
.eb-letter .eb-w { grid-template-columns: 1.25fr 1fr; }
.eb-letter .mach { aspect-ratio: auto; border-radius: 0; mix-blend-mode: multiply; }
.eb-letter p { font-size: 1.16rem; }
.eb-letter .q { font-family: "Anek ML Cond", sans-serif; font-weight: 700; font-size: clamp(1.35rem, 3.4vw, 1.75rem); line-height: 1.5; color: var(--navy); margin: 18px 0; }
.eb-letter .sig { font-weight: 700; color: var(--navy); font-family: "Anek ML Cond", sans-serif; }
.eb-q { list-style: none; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 18px; margin: 28px 0 38px; }
.eb-q li { aspect-ratio: 3 / 4; border-radius: 22px; padding: 18px; display: flex; align-items: center; justify-content: center; text-align: center; text-wrap: balance; font-weight: 700; font-size: 1.32rem; line-height: 1.42; background: var(--navy); color: #fff; }
.eb-q li:nth-child(3n+2) { background: var(--yellow); color: var(--navy); }
.eb-q li:nth-child(3n) { background: var(--yellow-soft); color: var(--navy); }
.eb .eb-peek { background: var(--navy); color: #fff; }
.eb-peek p { color: #DCE1FF; }
.eb-pages { display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; margin-top: 30px; }
.eb-pages figcaption { font-weight: 500; font-size: 1.1rem; }
.eb-pages img { width: 100%; height: auto; border-radius: 8px; margin-bottom: 10px; background: #fff; }
.eb .eb-who { background: var(--bg); }
.eb-who .eb-two { align-items: start; }
.eb-who dt { font-weight: 700; font-size: 1.2rem; }
.eb-who dd { color: var(--ink); font-family: "Manjari", sans-serif; line-height: 1.8; margin-bottom: 14px; }
.eb-who ul { padding-inline-start: 1.2em; }
.eb-who li { color: var(--ink); font-family: "Manjari", sans-serif; line-height: 1.8; margin-bottom: 12px; }
.eb-who h2 { font-size: clamp(1.5rem, 3vw, 2rem); }
.eb-faq .eb-w { max-width: 800px; }
.eb-faq details { border-bottom: 1px solid #C9CDE2; }
.eb-faq summary { cursor: pointer; padding: 18px 0; font-weight: 700; font-size: 1.15rem; line-height: 1.45; list-style: none; display: flex; justify-content: space-between; gap: 16px; }
.eb-faq summary::-webkit-details-marker { display: none; }
.eb-faq summary::after { content: "+"; font: 600 1.5rem/1 "Fredoka", sans-serif; }
.eb-faq details[open] summary::after { content: "−"; }
.eb-faq details p { padding-bottom: 20px; }
.eb .eb-end { background: var(--yellow); text-align: center; }
.eb-end .eb-cta { background: var(--navy); color: #fff; margin-top: 22px; }
.eb-end p { color: var(--navy); }
.eb-foot { background: var(--navy); color: #C9D0FF; padding: 34px 0 120px; }
.eb-foot p { color: #C9D0FF; font-size: .95rem; margin-bottom: 14px; }
.eb-foot a { text-decoration: underline; text-underline-offset: 3px; display: inline-block; padding: 8px 14px 8px 0; }
.eb-bar { position: fixed; inset: auto 0 0 0; z-index: 60; background: #fff; box-shadow: 0 -4px 20px rgba(11,18,104,.18); padding: 10px 16px calc(10px + env(safe-area-inset-bottom)); display: none; align-items: center; justify-content: space-between; gap: 14px; }
.eb-bar b { font: 700 1.6rem/1 "Fredoka", sans-serif; }
.eb-bar .eb-cta { min-height: 50px; font-size: 1.08rem; padding: 8px 16px; flex: 1; max-width: 420px; }
.eb-bar.show { display: flex; }
@media (max-width: 1040px) {
  .eb-q li { font-size: 1.12rem; padding: 12px; }
}
@media (max-width: 800px) {
  .eb section { padding: 52px 0; }
  .eb .eb-hero { padding: 30px 0 44px; }
  .eb-hero .eb-w, .eb-two, .eb-letter .eb-w { grid-template-columns: minmax(0, 1fr); }
  .eb-hero .a, .eb-hero .b, .eb-hero .c { grid-column: 1; grid-row: auto; }
  .eb-hero .eb-w { gap: 22px; }
  .eb-q { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
  .eb-q li { padding: 14px; font-size: clamp(1.12rem, 5vw, 1.6rem); }
  .eb-letter .mach { max-width: 300px; margin: 0 auto; }
  .eb-book { width: 212px; }
  .eb-two { gap: 28px; }
  .eb-hero .eb-cta, #inside .eb-cta, .eb-end .eb-cta { width: 100%; }
  .eb-pages { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; margin-inline: -20px; padding: 0 20px 8px; }
  .eb-pages figure { flex: 0 0 64%; scroll-snap-align: center; }
}
@media (max-width: 520px) {
  .eb-facts span { font-size: .92rem; }
}
"""


def cta():
    return f'<a class="eb-cta" href="{e(HREF)}" target="_blank" rel="noopener">{ICON}<span>{e(CTA)}</span></a>'


def pixel():
    if not PIXEL_ID:
        return ""
    event = "InitiateCheckout" if LIVE else "Lead"
    return f"""<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{PIXEL_ID}');fbq('track','PageView');fbq('track','ViewContent',{{content_name:'Fridge Magnet Business Ebook'}});
document.addEventListener('click',function(ev){{if(ev.target.closest&&ev.target.closest('.eb-cta')&&window.fbq)fbq('track','{event}',{{content_name:'Fridge Magnet Business Ebook'}});}},true);
</script>
"""


def page():
    title = "ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ്: മലയാളം ഇ-ബുക്ക് | Clipit Store"
    desc = "2x2 ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് വീട്ടിൽ ഉണ്ടാക്കി വിൽക്കാൻ അനുഭവത്തിൽ നിന്ന് എഴുതിയ ഒരു മലയാളം ഗൈഡ്."
    questions = "".join(f"<li>{e(q)}</li>" for q in QUESTIONS)
    pages = "".join(
        f'<figure><img src="{EB}page-{k}.webp" alt="ബുക്കിലെ ഒരു പേജ്: {e(c)}" width="600" height="810" loading="lazy"><figcaption>{e(c)}</figcaption></figure>'
        for k, c in SAMPLES)
    who = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in FOR)
    notfor = "".join(f"<li>{e(a)}</li>" for a in NOT_FOR)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    if LIVE:
        ld.append({"@context": "https://schema.org", "@type": "Book", "name": BOOK["title"], "inLanguage": "ml",
                   "bookFormat": "https://schema.org/EBook", "image": f"{SITE}{EB}share.jpg",
                   "publisher": {"@type": "Organization", "name": "Clipit Store"},
                   "offers": {"@type": "Offer", "price": str(PRICE), "priceCurrency": "INR",
                              "availability": "https://schema.org/InStock", "url": SITE + PATH}})
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    robots = "" if LIVE else '<meta name="robots" content="noindex">\n'
    note = f'<p class="eb-note">{e(CTA_NOTE)}</p>' if CTA_NOTE else ""
    price_note = "മലയാളം PDF ഇ-ബുക്ക്" if LIVE else "റെഡിയാകുമ്പോൾ ഉള്ള വില"
    end_h = "ആദ്യത്തെ മാഗ്നറ്റ് ഉണ്ടാക്കാൻ റെഡിയാണോ?" if LIVE else "ബുക്ക് റെഡിയായിക്കൊണ്ടിരിക്കുന്നു"
    end_p = (f"മലയാളം ഇ-ബുക്ക്, ₹{PRICE}." if LIVE else "ഒരു മെസ്സേജ് അയച്ചിട്ടാൽ മതി. റെഡിയാകുമ്പോൾ ഞാൻ WhatsApp-ൽ അറിയിക്കാം.")
    return f"""<!DOCTYPE html>
<html lang="ml">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{SITE}{PATH}">
<meta name="theme-color" content="#FFCC1A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Clipit Store">
<meta property="og:locale" content="ml_IN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{PATH}">
<meta property="og:image" content="{SITE}{EB}share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/icon-32.png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fredoka:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<style>{CSS}</style>
{lds}{pixel()}</head>
<body class="eb">
<header class="eb-top"><div class="eb-w"><a href="/ml/"><img src="/assets/img/logo.webp" alt="Clipit Store" width="180" height="180"></a><a href="#inside">ബുക്കിൽ എന്തൊക്കെ?</a></div></header>
<main>
<section class="eb-hero"><div class="eb-w">
  <div class="a"><p class="eb-kind">മലയാളം ഇ-ബുക്ക്: {e(BOOK['title'])}</p><h1>ഒരു ഫോട്ടോയിൽ നിന്ന് ഒരു ബിസിനസ്</h1></div>
  <div class="b"><div class="eb-book"><div class="bk"><img src="{EB}cover.webp" alt="{e(BOOK['title'])} ഇ-ബുക്കിന്റെ കവർ" width="800" height="1131"></div>
    <img class="mg m1" src="{IMG}custom-photo-fridge-magnet-3-sm.webp" alt="" width="300" height="300"></div></div>
  <div class="c"><p>ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് വീട്ടിൽ ഉണ്ടാക്കി എങ്ങനെ വിൽക്കാം? മെഷീൻ വാങ്ങുന്നത് മുതൽ ആദ്യത്തെ ഓർഡർ വരെ, ഞാൻ ചെയ്തു പഠിച്ചത് ഈ ബുക്കിലുണ്ട്.</p>
    <div class="eb-price"><b>₹{PRICE}</b><span>{e(price_note)}</span></div>
    {cta()}{note}</div>
</div></section>

<section class="eb-facts"><div class="eb-w"><ul>
  <li><b>5000+</b><span>ഞാൻ ഇതുവരെ വിറ്റ മാഗ്നറ്റുകൾ</span></li>
  <li><b>1 വർഷം+</b><span>ഈ ബിസിനസ് ചെയ്തുള്ള അനുഭവം</span></li>
  <li><b>{N_CH}</b><span>അധ്യായങ്ങൾ, മുഴുവൻ മലയാളത്തിൽ</span></li>
</ul></div></section>

<section><div class="eb-w eb-two">
  <img src="{IMG}custom-photo-fridge-magnet-2.webp" alt="ഫോട്ടോകൾ പ്രിന്റ് ചെയ്ത അഞ്ച് ചതുര ഫ്രിഡ്ജ് മാഗ്നറ്റുകൾ" width="800" height="800" loading="lazy">
  <div><h2>ഇതാണ് ആ ചെറിയ സാധനം</h2>
    <p>കസ്റ്റമറുടെ സ്വന്തം ഫോട്ടോ വച്ച ഒരു കുഞ്ഞു ഫ്രിഡ്ജ് മാഗ്നറ്റ്.</p>
    <p>പിറന്നാൾ, കല്യാണം, ട്രിപ്പ്. ആളുകൾ ഇത് വാങ്ങുന്നത് ഒരു സാധനമായിട്ടല്ല, ഒരു ഓർമ്മയായിട്ടാണ്.</p>
    <p>ഇത് വീട്ടിൽ ഇരുന്ന് ഉണ്ടാക്കാം. എങ്ങനെ എന്നതാണ് ഈ ബുക്ക്.</p></div>
</div></section>

<section class="eb-letter"><div class="eb-w eb-two">
  <div>  <h2>എന്തിനാണ് ഞാൻ ഇത് എഴുതിയത്?</h2>
  <p>ഞാൻ തുടങ്ങുമ്പോൾ ചോദിക്കാൻ ആരുമുണ്ടായിരുന്നില്ല.</p>
  <p class="q">ഏത് മെഷീൻ? ഏത് പേപ്പർ? എത്ര രൂപയ്ക്ക് വിൽക്കണം? എവിടെ വിൽക്കണം?</p>
  <p>ഓരോന്നും പലരോടും ചോദിച്ചും, തെറ്റിയും തിരുത്തിയുമാണ് ഞാൻ പഠിച്ചെടുത്തത്. ആ വഴി നിങ്ങൾക്ക് എളുപ്പമാക്കാനാണ് ഈ ബുക്ക്.</p>
  <p>കേട്ടറിഞ്ഞ കാര്യങ്ങളല്ല. ഞാൻ ചെയ്തു നോക്കിയ രീതികളും എന്റെ സ്വന്തം കണക്കുകളുമാണ് ഇതിലുള്ളത്.</p>
  <p class="sig">Clipit Store</p></div>
  <img class="mach" src="{EB}machine.webp" alt="ഫ്രിഡ്ജ് മാഗ്നറ്റ് പ്രസ് ചെയ്യുന്ന മെഷീൻ" width="708" height="883" loading="lazy">
</div></section>

<section id="inside"><div class="eb-w">
  <h2>ഈ ചോദ്യങ്ങൾ നിങ്ങളുടെ മനസ്സിലുണ്ടോ?</h2>
  <p>എല്ലാത്തിനും ഉത്തരം ബുക്കിലുണ്ട്. {N_CH} അധ്യായങ്ങളിലായി.</p>
  <ul class="eb-q">{questions}</ul>
  {cta()}
</div></section>

<section class="eb-peek"><div class="eb-w">
  <h2>ബുക്കിന്റെ ഉള്ളിൽ നിന്ന്</h2>
  <p>ബാക്കി വായിക്കാൻ ബുക്ക് തുറക്കണം.</p>
  <div class="eb-pages">{pages}</div>
</div></section>

<section class="eb-who"><div class="eb-w eb-two">
  <div><h2>ഇത് ആർക്കൊക്കെ പറ്റും?</h2><dl>{who}</dl></div>
  <div><h2>ഇത് ആർക്ക് പറ്റില്ല?</h2><ul>{notfor}</ul></div>
</div></section>

<section class="eb-faq"><div class="eb-w"><h2>സംശയങ്ങൾ</h2>{faq}</div></section>

<section class="eb-end"><div class="eb-w"><h2>{e(end_h)}</h2><p>{e(end_p)}</p>{cta()}</div></section>
</main>
<footer class="eb-foot"><div class="eb-w">
  <p>ഈ പേജിലെയും ബുക്കിലെയും കണക്കുകൾ എഴുതിയ ആളുടെ അനുഭവത്തിൽ നിന്നുള്ളതാണ്. വരുമാനത്തിന് ഗ്യാരന്റി ഇല്ല. ഓരോരുത്തരുടെയും ഫലം വ്യത്യസ്തമായിരിക്കും.</p>
  <a href="/ml/">Clipit Store</a><a href="https://instagram.com/{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
</div></footer>
<div class="eb-bar" id="bar"><b>₹{PRICE}</b>{cta()}</div>
<script>
(function () {{
  var bar = document.getElementById("bar");
  var hero = document.querySelector(".eb-hero"), end = document.querySelector(".eb-end");
  function onScroll() {{
    bar.classList.toggle("show", hero.getBoundingClientRect().bottom < 0 && end.getBoundingClientRect().top > innerHeight);
  }}
  addEventListener("scroll", onScroll, {{ passive: true }}); onScroll();
}})();
</script>
</body>
</html>
"""


def check_against_ebook(src):
    """Warn when the ebook's contents page has a different number of chapters."""
    n = len(re.findall(r"<b>അധ്യായം \d+:</b>", open(src, encoding="utf-8").read()))
    print("chapter count matches the ebook" if n == N_CH else f"CHANGED: the ebook has {n} chapters, the page says {N_CH}")


if __name__ == "__main__":
    if os.environ.get("EBOOK_SRC"):
        check_against_ebook(os.environ["EBOOK_SRC"])
    out = os.path.join(ROOT, "ebook", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page())
    print("wrote", out, "status:", STATUS)
