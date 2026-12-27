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
PRICE = 389                     # offer price in rupees (Baiju, 2026-12-27)
FULL_PRICE = 999                # shown struck out; 0 = no offer

# Price rounds (Baiju, 2026-12-27). Each entry is (days, price in rupees); after the last one it starts again
# from the first, by itself, at midnight India time. What is charged must match what the page shows that day:
# with WhatsApp the order message carries the day's price; a fixed-price payment link (BUY_URL) would not.
PHASES = [(15, PRICE), (2, 699), (1, FULL_PRICE)]
OFFER_START = "2026-12-27"      # first day of the first round: set to the day sales start

BOOK = {"title": "ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ്"}
N_CH = 14   # chapters in the ebook

# Questions the book answers. Never put the answer here. "|" starts a new line on the card, *stars* mark the bold
# highlighted line. After changing one run heading_shapes.py.
QUESTIONS = [
    "ഇത്|എനിക്ക്|പറ്റിയ|*ബിസിനസ്*|ആണോ?",
    "കയ്യിലുള്ള|*ബജറ്റിൽ*|എങ്ങനെ|തുടങ്ങാം?",
    "മെഷീൻ|വാങ്ങുമ്പോൾ|*പൈസ*|വെറുതെ|പോകാതിരിക്കാൻ|എന്ത് നോക്കണം?",
    "ഒരു മാഗ്നറ്റിന്|എത്ര|*വില*|ഇട്ടാൽ|മുതലാകും?",
    "ആദ്യത്തെ|*കസ്റ്റമറെ*|എവിടെ|കണ്ടെത്തും?",
    "സ്റ്റാളിൽ വന്ന|*കസ്റ്റമർ*|വാങ്ങാതെ|പോകുന്നത്|എന്തുകൊണ്ട്?",
    "കമ്പനികളുടെ|*ബൾക്ക്*|ഓർഡറിന്|എന്ത് റേറ്റ്|പറയണം?",
    "ലൈസൻസും|*GST-യും*|എപ്പോഴാണ്|നോക്കേണ്ടത്?",
    "പണി കുറച്ച്|*വരുമാനം*|കൂട്ടാൻ|എന്ത് ചെയ്യാം?",
    "ആദ്യത്തെ|*30 ദിവസം*|എന്ത്, ഏത്|ക്രമത്തിൽ|ചെയ്യണം?",
]

SAMPLES = [("cost", "ഒരു ഓർഡറിന്റെ കണക്ക്"), ("ways", "വരുമാനം കൂട്ടാനുള്ള വഴികൾ"), ("plan", "30 ദിവസത്തെ പ്ലാൻ")]

FOR = [("വീട്ടമ്മമാർക്ക്", "വീട്ടിൽ ഇരുന്ന് ചെയ്യാവുന്ന ഒരു പണി നോക്കുകയാണെങ്കിൽ."),
       ("സ്റ്റുഡന്റ്സിന്", "പഠനത്തിനൊപ്പം സ്വന്തമായി എന്തെങ്കിലും തുടങ്ങണമെങ്കിൽ."),
       ("ജോലിയുള്ളവർക്ക്", "ശനിയും ഞായറും ഒരു സൈഡ് ബിസിനസ് നോക്കുന്നെങ്കിൽ."),
       ("ഗൾഫിൽ നിന്ന് തിരിച്ചെത്തിയവർക്ക്", "നാട്ടിൽ ചെറുതായി ഒന്ന് തുടങ്ങണമെങ്കിൽ.")]
NOT_FOR = ["ഒന്നും ചെയ്യാതെ പൈസ വരണം എന്നാണെങ്കിൽ. മാഗ്നറ്റ് ഉണ്ടാക്കുന്നതും വിൽക്കുന്നതും പണി തന്നെയാണ്.",
           "ആദ്യ മാസം തന്നെ വലിയ ലാഭം വേണം എന്നാണെങ്കിൽ. ഞാൻ അങ്ങനെ ഒരു ഉറപ്പ് തരുന്നില്ല."]

LIVE = STATUS == "live"
# Rounds only mean something once people can buy. SHOW_OFFER=1 shows them in a preview.
SHOW_OFFER = bool(PHASES and FULL_PRICE and (LIVE or os.environ.get("SHOW_OFFER")))
CTA = f"₹{PRICE}-ന് ബുക്ക് വാങ്ങൂ" if LIVE else "റെഡിയാകുമ്പോൾ അറിയിക്കൂ"
CTA_NOTE = "" if LIVE else "WhatsApp തുറക്കും. മെസ്സേജ് അയച്ചാൽ മതി, ഇപ്പോൾ പൈസ വേണ്ട."
MSG = ("ഹലോ Clipit Store, എനിക്ക് ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ് ഇ-ബുക്ക് വാങ്ങണം. വില: ₹" + str(PRICE) if LIVE else
       "ഹലോ Clipit Store, ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ് ഇ-ബുക്ക് റെഡിയാകുമ്പോൾ എന്നെ അറിയിക്കണേ.")
HREF = (LIVE and BUY_URL) or f"https://wa.me/{WA}?text={urllib.parse.quote(MSG)}"

FAQ = [
    ("ഇത് പ്രിന്റ് ചെയ്ത ബുക്കാണോ?", "അല്ല, ഇ-ബുക്കാണ് (PDF). ഫോണിലും ലാപ്ടോപ്പിലും വായിക്കാം."),
    ("ബുക്ക് ഏത് ഭാഷയിലാണ്?", "മലയാളത്തിൽ. നമ്മൾ സംസാരിക്കുന്ന സാധാരണ മലയാളത്തിൽ തന്നെ."),
    ("എനിക്ക് ഒരു മുൻപരിചയവും ഇല്ല. പറ്റുമോ?", "ആദ്യമായി തുടങ്ങുന്ന ആളെ മനസ്സിൽ കണ്ടാണ് ഞാൻ ഇത് എഴുതിയത്. ആദ്യം മുതൽ ഓരോന്നായി പറയുന്നുണ്ട്."),
    ("ബുക്ക് വാങ്ങിയാൽ മാത്രം മതിയോ? വേറെ ചെലവുണ്ടോ?", "ഉണ്ട്. ബിസിനസ് തുടങ്ങാൻ മെഷീനും സാധനങ്ങളും വാങ്ങണം. അതിന് വേറെ പൈസ വേണം. എത്ര വേണ്ടിവരും എന്ന കണക്ക് ബുക്കിലുണ്ട്. അത് കണ്ടിട്ട് തുടങ്ങണോ എന്ന് തീരുമാനിക്കാം."),
    ("എനിക്ക് എത്ര ലാഭം കിട്ടും?", "അത് ഞാൻ ഉറപ്പ് പറയില്ല. സ്ഥലവും വിലയും നിങ്ങളുടെ അധ്വാനവും അനുസരിച്ച് മാറും. എന്റെ സ്വന്തം കണക്കുകൾ ബുക്കിൽ തുറന്ന് എഴുതിയിട്ടുണ്ട്."),
    ("ബുക്കിനൊപ്പം മെഷീൻ കിട്ടുമോ?", "ഇല്ല, ഇത് ബുക്ക് മാത്രമാണ്."),
    ("വാങ്ങിയിട്ട് ഇഷ്ടമായില്ലെങ്കിൽ പൈസ തിരികെ കിട്ടുമോ?", "ഇല്ല. ഇത് ഡിജിറ്റൽ ബുക്കാണ്, ഫയൽ കിട്ടിക്കഴിഞ്ഞാൽ റിട്ടേൺ ഇല്ല. അതുകൊണ്ട് ഈ പേജ് മുഴുവൻ വായിച്ച്, സംശയമുണ്ടെങ്കിൽ WhatsApp-ൽ ചോദിച്ചിട്ട് മാത്രം വാങ്ങൂ."),
    ("ഫയൽ തുറക്കാൻ പറ്റിയില്ലെങ്കിലോ?", "WhatsApp-ൽ ഒരു മെസ്സേജ് അയയ്ക്കൂ. ശരിയായ ഫയൽ വീണ്ടും അയച്ചുതരും. എന്നിട്ടും ശരിയായില്ലെങ്കിൽ പൈസ തിരികെ തരും. ഒരേ ബുക്കിന് രണ്ട് തവണ പൈസ പോയാൽ അധികം പോയതും തിരികെ തരും."),
    ("PDF കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കാമോ?", "പാടില്ല. ഒരാൾ വാങ്ങുന്ന ബുക്ക് ആ ആൾക്ക് വായിക്കാൻ മാത്രമുള്ളതാണ്. കൂട്ടുകാർക്ക് വേണമെങ്കിൽ ഈ പേജിന്റെ ലിങ്ക് അയച്ചുകൊടുക്കൂ."),
    ("പ്രിന്റ് എടുത്ത് വായിക്കാമോ?", "എടുക്കാം, സ്വന്തം ആവശ്യത്തിന്. പ്രിന്റ് എടുത്ത് മറ്റുള്ളവർക്ക് കൊടുക്കാനോ വിൽക്കാനോ പാടില്ല."),
    ("ബുക്കിലെ കാര്യങ്ങൾ വച്ച് സ്വന്തം ബിസിനസ് തുടങ്ങാമോ?", "തീർച്ചയായും, അതിനാണ് ഈ ബുക്ക്. നിങ്ങൾ ഉണ്ടാക്കുന്ന മാഗ്നറ്റുകൾ നിങ്ങളുടെ പേരിൽ വിൽക്കാം. ബുക്ക് വിൽക്കാൻ മാത്രമാണ് അനുവാദം ഇല്ലാത്തത്."),
]

# Rules of the sale. Consumer Protection (E-Commerce) Rules 2020, rule 6: a "no return" policy must be shown before the
# sale and cannot cover a faulty or wrongly described product, so keep the last card.
YEAR = 2026
OWNER = "ബൈജു, Clipit Store (clipitstore.in)"
TERMS = [("കോപ്പിറൈറ്റ്", f"© {YEAR} {OWNER}. ബുക്കിലെ എഴുത്തും ചിത്രങ്ങളും അനുവാദമില്ലാതെ കോപ്പി ചെയ്യാൻ പാടില്ല."),
         ("റീസെയിൽ പാടില്ല", "ഈ ബുക്ക് വിൽക്കാനോ, ഷെയർ ചെയ്യാനോ, ഗ്രൂപ്പിലോ വെബ്സൈറ്റിലോ ഇടാനോ പാടില്ല. വാങ്ങിയ ആൾക്ക് വായിക്കാൻ മാത്രം."),
         ("റിട്ടേൺ ഇല്ല", "ഡിജിറ്റൽ ബുക്കായതുകൊണ്ട് വാങ്ങിയ ശേഷം മനസ്സ് മാറിയാൽ പൈസ തിരികെ കിട്ടില്ല."),
         ("ഫയലിന് പ്രശ്നം വന്നാൽ", "ശരിയായ ഫയൽ വീണ്ടും തരും. അത് പറ്റിയില്ലെങ്കിൽ പൈസ തിരികെ തരും.")]
if not LIVE:
    FAQ.append(("ബുക്ക് എപ്പോൾ കിട്ടും?", "ഞാൻ ഇപ്പോൾ ബുക്ക് എഴുതി തീർക്കുകയാണ്. WhatsApp-ൽ ഒരു മെസ്സേജ് അയച്ചാൽ റെഡിയാകുമ്പോൾ അറിയിക്കാം."))

e = html.escape
IMG = "/assets/img/products/"
EB = "/assets/img/ebook/"
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg>'
ICON = "" if (LIVE and BUY_URL) else WA_ICON

CSS = """
/* Main headings: ML-KV Asif Bold as SVG shapes, see hd(). Small headings and buttons: Anek Medium.
   Paragraphs: Gayathri (SMC, SIL OFL, assets/fonts/gayathri-LICENSE.txt). */
@font-face { font-family: "Gayathri"; font-weight: 100 900; font-display: swap; src: url(/assets/fonts/gayathri-400.woff2) format("woff2"); }
.eb-hd svg { display: inline-block; max-width: none; height: 1.2em; vertical-align: -.35em; fill: currentColor; overflow: visible; }
.eb-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
@font-face { font-family: "Anek ML"; font-weight: 100 900; font-display: swap; src: url(/assets/fonts/anek-ml-500.woff2) format("woff2"); }
html[lang="ml"] body, html[lang="ml"] .eb h3, html[lang="ml"] .eb .btn, html[lang="ml"] .eb .eyebrow { font-family: "Anek ML", "Anek ML Cond", sans-serif; font-weight: 500; }
html[lang="ml"] .eb p, html[lang="ml"] .eb-foot p { font-family: "Gayathri", "Manjari", sans-serif; }
.eb { --ink2: #15123F; --vio: #6A35FF; --pink: #FF5C9E; --cy: #1FC3F0; --org: #FF9A3D; background: #fff; color: var(--ink2); }
.eb-w { max-width: 1140px; margin: 0 auto; padding: 0 20px; }
.eb h2 { font-size: clamp(1.9rem, 4.6vw, 3.1rem); line-height: 1.24 !important; text-wrap: balance; margin-bottom: 12px; }
.eb p { font-size: 1.12rem; color: #2B2850; }
.eb section { padding: 84px 0; position: relative; }
.eb .mid { text-align: center; }
.eb .mid > p { max-width: 40em; margin-inline: auto; }

/* floating nav */
.eb-top { position: fixed; inset: 14px 0 auto; z-index: 50; pointer-events: none; }
.eb-top .in { pointer-events: auto; width: min(1100px, calc(100% - 28px)); margin: 0 auto; display: flex; align-items: center; justify-content: space-between; padding: 4px 8px 4px 16px; border-radius: 999px; background: rgba(255,255,255,.86); -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px); box-shadow: 0 8px 30px rgba(20,10,80,.18), inset 0 0 0 1px rgba(255,255,255,.7); }
.eb-top img { height: 58px; width: auto; }
.eb-top a:last-child { font: 500 1.02rem/1.2 "Anek ML", "Anek ML Cond", sans-serif; padding: 14px 20px; border-radius: 999px; background: var(--ink2); color: #fff; }

/* hero */
.eb .eb-hero { color: #fff; overflow: hidden; padding: 128px 0 150px; background:
  radial-gradient(46% 60% at 88% 12%, rgba(31,195,240,.85), transparent 70%),
  radial-gradient(48% 62% at 70% 96%, rgba(255,92,158,.80), transparent 70%),
  radial-gradient(50% 60% at 40% 40%, rgba(106,53,255,.75), transparent 72%),
  radial-gradient(40% 46% at 4% 100%, rgba(255,154,61,.55), transparent 70%), #0B1268; }
.eb-hero .eb-w { display: grid; grid-template-columns: 1.12fr .88fr; gap: 20px 56px; align-items: center; }
.eb-hero .a, .eb-hero .c { grid-column: 1; } .eb-hero .a { align-self: end; } .eb-hero .c { align-self: start; position: relative; z-index: 2; }
.eb-hero .b { grid-column: 2; grid-row: 1 / span 2; }
.eb .eb-kind { display: inline-block; color: #fff; font: 500 1.02rem/1.4 "Anek ML", "Anek ML Cond", sans-serif !important; padding: 8px 16px; border-radius: 999px; background: rgba(255,255,255,.16); box-shadow: inset 0 0 0 1px rgba(255,255,255,.32); margin-bottom: 18px; }
.eb-hero h1 { font-size: clamp(2.3rem, 5.4vw, 3.9rem); line-height: 1.17 !important; text-wrap: balance; }
.eb-hero h1 em { display: block; font-style: normal; color: var(--yellow); }
.eb-hero .c .js-p { font-family: "Fredoka", sans-serif; font-weight: 600; color: var(--yellow); }
.eb-hero .c .eb-price .js-p { color: #fff; }
.eb-hero .c p { color: #EEEBFF; max-width: 32em; }
.eb-price { display: flex; align-items: baseline; gap: 12px; margin: 20px 0 18px; }
.eb-price b { font: 700 3rem/1 "Fredoka", sans-serif; }
.eb-price s { font: 600 1.6rem/1 "Fredoka", sans-serif; color: #D5CEFF; }
.eb-price .off { align-self: center; padding: 7px 14px; border-radius: 999px; background: #fff; color: #C21F66; font: 500 1.05rem/1.2 "Anek ML", "Anek ML Cond", sans-serif; }
.eb .eb-hero .eb-until { font: 400 1.02rem/1.6 "Gayathri", "Manjari", sans-serif !important; color: #fff; margin: -4px 0 18px; }
.eb-until b { color: var(--yellow); }
.eb-cta { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 62px; padding: 12px 32px; border-radius: 999px; background: linear-gradient(100deg, #FFD83D, #FFB52E 55%, var(--org)); color: var(--ink2); font: 500 1.26rem/1.3 "Anek ML", "Anek ML Cond", sans-serif; text-align: center; box-shadow: 0 14px 34px rgba(255,150,40,.42), inset 0 1px 0 rgba(255,255,255,.7); transition: transform .2s, box-shadow .2s; }
.eb-cta:hover { transform: translateY(-3px); box-shadow: 0 20px 44px rgba(255,150,40,.55), inset 0 1px 0 rgba(255,255,255,.7); }
.eb-cta svg { width: 24px; height: 24px; flex: none; }
.eb .eb-note { font-size: .98rem; margin-top: 14px; }
.eb-book { width: min(350px, 74%); margin: 0 auto; perspective: 1500px; position: relative; }
.eb-book::before { content: ""; position: absolute; inset: -22%; background: radial-gradient(closest-side, rgba(255,255,255,.42), transparent); }
.eb-book .bk { position: relative; transform: rotateY(-22deg) rotateX(4deg) rotateZ(2deg); transform-style: preserve-3d; animation: ebf 7s ease-in-out infinite; }
.eb-book .bk img { width: 100%; height: auto; border-radius: 4px 12px 12px 4px; box-shadow: 0 50px 70px -20px rgba(8,2,50,.75); }
.eb-book .bk::before { content: ""; position: absolute; top: 1%; right: -15px; width: 30px; height: 98%; background: repeating-linear-gradient(90deg, #fff 0 2px, #cfd3e6 2px 3px); transform: rotateY(72deg); }
.eb-book .mg { position: absolute; left: -14%; bottom: 8%; width: 51%; height: auto; aspect-ratio: 1; object-fit: cover; border-radius: 18px; border: 4px solid #fff; box-shadow: 0 20px 40px rgba(8,2,50,.5); transform: rotate(-8deg); }
@keyframes ebf { 50% { transform: rotateY(-16deg) rotateX(2deg) rotateZ(1deg) translateY(-12px); } }

/* stats, overlapping the hero */
.eb .eb-facts { padding: 0; margin-top: -72px; z-index: 3; }
.eb-facts ul { list-style: none; display: grid; grid-template-columns: repeat(3, 1fr); border-radius: 30px; background: rgba(255,255,255,.92); -webkit-backdrop-filter: blur(18px); backdrop-filter: blur(18px); box-shadow: 0 24px 60px rgba(50,20,140,.18); padding: 30px 12px; text-align: center; }
.eb-facts li { padding: 0 12px; } .eb-facts li + li { border-inline-start: 1px solid #E3DFF7; }
.eb-facts b { display: block; font: 700 clamp(1.5rem, 4.4vw, 2.7rem)/1.25 "Fredoka", "Anek ML", "Anek ML Cond", sans-serif; background: linear-gradient(95deg, var(--vio), var(--pink)); -webkit-background-clip: text; background-clip: text; color: transparent; }
.eb-facts span { display: block; font-weight: 500; line-height: 1.35; }

/* bento */
.eb-bento { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: 20px; }
.eb-bento > div { border-radius: 34px; padding: 38px; overflow: hidden; position: relative; }
.eb-bento h2 { font-size: clamp(1.7rem, 3.2vw, 2.4rem); }
.eb-bento p + p { margin-top: 12px; }
.eb-bento .ph { grid-column: span 5; padding: 0; min-height: 380px; }
.eb-bento .ph img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.eb-bento .what { grid-column: span 7; display: flex; flex-direction: column; justify-content: center; background: linear-gradient(135deg, #FFF1B8, #FFD9C2 55%, #FFC6DE); }
.eb-bento .what p { color: #4A2F4C; font-size: 1.16rem; }
.eb-bento .why { grid-column: span 7; background: linear-gradient(140deg, #ECE6FF, #DDF3FF); }
.eb-bento .why .q { font: 500 clamp(1.35rem, 2.6vw, 1.75rem)/1.5 "Anek ML", "Anek ML Cond", sans-serif !important; color: var(--vio); margin: 16px 0; }
.eb-bento .why .sig { font: 500 1.1rem "Anek ML", "Anek ML Cond", sans-serif !important; color: var(--ink2); }
.eb-bento .ma { grid-column: span 5; display: grid; place-items: center; background: radial-gradient(circle at 50% 45%, #fff 0 30%, #E6F6FF 62%, #D9CCFF); }
.eb-bento .ma img { width: auto; max-height: 420px; mix-blend-mode: multiply; }

/* questions */
.eb .eb-ask { background: radial-gradient(50% 40% at 0 10%, #FFE3F0, transparent), radial-gradient(50% 40% at 100% 90%, #DDF4FF, transparent), #F8F6FF; }
.eb-q { list-style: none; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 18px; margin: 38px 0 44px; }
.eb-q li { aspect-ratio: 3 / 4; border-radius: 28px; padding: 18px; display: flex; align-items: flex-end; text-wrap: balance; font: 500 1.36rem/1.4 "Anek ML", "Anek ML Cond", sans-serif; color: #fff; position: relative; overflow: hidden; background: linear-gradient(155deg, var(--p), var(--s)); box-shadow: 0 18px 34px -12px var(--s); transition: transform .25s; }
.eb-q li:hover { transform: translateY(-6px) rotate(-1deg); }
.eb-q li::before { content: "?"; position: absolute; top: -.12em; right: .08em; font: 700 8.4rem/1 "Fredoka", sans-serif; color: rgba(255,255,255,.2); }
.eb-q li { --p: #7C4DFF; --s: #4B1FD6; }
.eb .eb-q li.st { padding: 0; } .eb-q li.st::before { content: none; }
.eb-q .st svg { display: block; width: 100%; height: 100%; fill: currentColor; } .eb-q .st .hi { fill: #FFE066; } .eb-q .st:nth-child(5n+3) .hi { fill: #5B1FE0; }
.eb-q li:nth-child(5n+2) { --p: #FF6FA8; --s: #D42A72; }
.eb-q li:nth-child(5n+3) { --p: #FFD63A; --s: #FF9F38; color: var(--ink2); }
.eb-q li:nth-child(5n+3)::before { color: rgba(255,255,255,.5); }
.eb-q li:nth-child(5n+4) { --p: #1398D6; --s: #0B5FB5; }
.eb-q li:nth-child(5n+5) { --p: #2A35C4; --s: #0B1268; }

/* inside pages */
.eb .eb-peek { overflow: hidden; background: radial-gradient(60% 70% at 15% 100%, rgba(255,92,158,.6), transparent 70%), radial-gradient(55% 70% at 90% 0, rgba(31,195,240,.55), transparent 70%), linear-gradient(120deg, #1B0F66, #43189E); color: #fff; }
.eb-peek p { color: #E9E3FF; }
.eb-pages { display: flex; justify-content: center; margin-top: 46px; }
.eb-pages figure { width: 31%; max-width: 330px; }
.eb-pages img { width: 100%; height: auto; border-radius: 16px; box-shadow: 0 30px 60px rgba(6,0,40,.5); }
.eb-pages figure:nth-child(1) { transform: rotate(-7deg) translate(9%, 26px); }
.eb-pages figure:nth-child(2) { z-index: 1; transform: translateY(-6px) scale(1.06); }
.eb-pages figure:nth-child(3) { transform: rotate(7deg) translate(-9%, 26px); }

/* who */
.eb-for { list-style: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; margin-top: 38px; text-align: start; }
.eb-for li { border-radius: 28px; padding: 26px 24px; background: linear-gradient(#fff, #fff) padding-box, linear-gradient(140deg, var(--vio), var(--pink), var(--org)) border-box; border: 2px solid transparent; }
.eb-for b { display: block; font: 500 1.38rem/1.35 "Anek ML", "Anek ML Cond", sans-serif; margin-bottom: 8px; }
.eb-not { margin-top: 20px; border-radius: 28px; padding: 30px 32px; background: #F3F1FB; display: grid; grid-template-columns: .8fr 1fr 1fr; gap: 28px; text-align: start; align-items: start; }
.eb-not h3 { font-size: 1.55rem; }

.eb .eb-terms { padding-top: 0; } .eb-terms .eb-for p { font-size: 1.04rem; } .eb-note a { color: inherit; text-decoration: underline; }
/* faq */
.eb .eb-faq { padding-top: 0; }
.eb-faq .eb-w { max-width: 820px; }
.eb-faq details { border-radius: 22px; background: #F6F4FF; margin-top: 12px; transition: background .2s; }
.eb-faq details[open] { background: linear-gradient(130deg, #EDE6FF, #E1F4FF); }
.eb-faq summary { cursor: pointer; padding: 20px 24px; font: 500 1.2rem/1.45 "Anek ML", "Anek ML Cond", sans-serif; list-style: none; display: flex; justify-content: space-between; align-items: center; gap: 16px; }
.eb-faq summary::-webkit-details-marker { display: none; }
.eb-faq summary::after { content: "+"; flex: none; width: 34px; height: 34px; border-radius: 50%; display: grid; place-items: center; background: var(--vio); color: #fff; font: 600 1.4rem/1 "Fredoka", sans-serif; }
.eb-faq details[open] summary::after { content: "−"; }
.eb-faq details p { padding: 0 24px 22px; }

/* end */
.eb .eb-end { padding: 0 0 84px; }
.eb-end .pn { border-radius: 40px; padding: 72px 24px; text-align: center; color: #fff; background: radial-gradient(50% 90% at 0 0, rgba(255,154,61,.95), transparent 70%), radial-gradient(60% 100% at 100% 0, rgba(255,92,158,.95), transparent 70%), radial-gradient(60% 90% at 90% 100%, rgba(31,195,240,.8), transparent 70%), #5A24E0; }
.eb-end .pn p { color: #fff; margin-bottom: 26px; }
.eb-foot { border: 0; background: var(--ink2); padding: 40px 0 120px; }
.eb-foot p { color: #C9C4EE; font-size: .95rem; margin-bottom: 14px; }
.eb-foot a { color: #fff; text-decoration: underline; text-underline-offset: 3px; display: inline-block; padding: 8px 18px 8px 0; }
.eb-bar { position: fixed; inset: auto 12px calc(12px + env(safe-area-inset-bottom)); z-index: 60; max-width: 560px; margin: 0 auto; border-radius: 999px; background: rgba(255,255,255,.9); -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px); box-shadow: 0 14px 40px rgba(30,10,100,.3); padding: 8px 8px 8px 22px; display: none; align-items: center; justify-content: space-between; gap: 14px; }
.eb-bar s { display: block; font: 600 .95rem/1.1 "Fredoka", sans-serif; color: #6B688F; }
.eb-bar b { font: 700 1.6rem/1 "Fredoka", sans-serif; }
.eb-bar .eb-cta { min-height: 50px; font-size: clamp(.92rem, 4.4vw, 1.08rem); padding: 8px 12px; gap: 8px; white-space: nowrap; flex: 1; max-width: 380px; box-shadow: none; }
.eb-bar.show { display: flex; }
@media (max-width: 350px) { .eb-bar .eb-cta svg { display: none; } }

@media (max-width: 1060px) {
  .eb-q li { font-size: 1.04rem; padding: 12px; border-radius: 22px; }
  .eb-q li::before { font-size: 4.6rem; }
  .eb-for { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 800px) {
  .eb section { padding: 60px 0; }
  .eb .eb-hero { padding: 108px 0 116px; }
  .eb-hero .eb-w { grid-template-columns: minmax(0, 1fr); gap: 26px; text-align: center; }
  .eb-hero .a, .eb-hero .b, .eb-hero .c { grid-column: 1; grid-row: auto; }
  .eb-price { justify-content: center; }
  .eb-book { width: 218px; }
  .eb-hero .eb-cta, .eb-ask .eb-cta, .eb-end .eb-cta { width: 100%; padding-inline: 14px; }
  .eb-facts ul { padding: 22px 4px; border-radius: 24px; } .eb-facts li { padding: 0 8px; } .eb-facts span { font-size: .93rem; }
  .eb-bento { gap: 14px; }
  .eb-bento > div { grid-column: 1 / -1 !important; padding: 28px 24px; border-radius: 28px; }
  .eb-bento .ph { min-height: 0; aspect-ratio: 1; }
  .eb-bento .ma img { max-height: 320px; }
  .eb-q { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
  .eb-q li { font-size: clamp(1rem, 4.7vw, 1.7rem); }
  .eb-q li::before { font-size: 6.4rem; }
  .eb-pages { margin-inline: -20px; } .eb-pages figure { width: 38%; }
  .eb-pages img { border-radius: 10px; }
  .eb-not { grid-template-columns: 1fr; gap: 14px; padding: 26px 24px; }
  .eb .eb-end { padding: 0 0 60px; } .eb-end .pn { padding: 52px 20px; border-radius: 32px; }
}
@media (max-width: 520px) { .eb-for { grid-template-columns: 1fr; gap: 12px; } .eb-for li { padding: 20px 22px; } }
@media (prefers-reduced-motion: reduce) { .eb-book .bk { animation: none; } .eb * { transition: none !important; } }
.eb-facts span, .eb-facts div, .eb-facts li, .eb-bento .why .sig, .eb footer a, .eb-foot a { font-family: "Gayathri", "Manjari", sans-serif !important; }
.eb-facts b { font-family: "Fredoka", "Anek ML", sans-serif !important; }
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


with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "heading_shapes.json"), encoding="utf-8") as f:
    SHAPES = json.load(f)


def hd(text):
    """A main heading in ML-KV Asif Bold: word shapes to look at, the same words as real text for Google and
    screen readers. After changing a heading run heading_shapes.py; until then it shows in Anek."""
    if any(w not in SHAPES for w in text.split()):
        print("heading has no shapes yet, run heading_shapes.py:", text)
        return e(text)
    svg = " ".join(f'<svg viewBox="0 -850 {SHAPES[w][0]} 1200" style="width:{SHAPES[w][0] / 1000:.3f}em">'
                   f'<path d="{SHAPES[w][1]}"/></svg>' for w in text.split())
    return f'<span class="eb-sr">{e(text)}</span><span class="eb-hd" aria-hidden="true">{svg}</span>'


def question_card(q):
    """A question as a justified stack drawn by heading_shapes.py, with the same words as real text."""
    text = q.replace("|", " ").replace("*", "")
    if q not in SHAPES["stacks"]:
        print("question has no shapes yet, run heading_shapes.py:", text)
        return f"<li>{e(text)}</li>"
    paths = "".join(f'<path{" class=hi" if line[0] == "*" else ""} transform="translate({x} {y}) scale({k})" d="{d}"/>'
                    for line, (x, y, k, d) in zip(q.split("|"), SHAPES["stacks"][q]))
    return f'<li class="st"><span class="eb-sr">{e(text)}</span><svg viewBox="0 0 300 400" aria-hidden="true">{paths}</svg></li>'


def page():
    title = "ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ്: മലയാളം ഇ-ബുക്ക് | Clipit Store"
    desc = "2x2 ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് വീട്ടിൽ ഉണ്ടാക്കി വിൽക്കാൻ അനുഭവത്തിൽ നിന്ന് എഴുതിയ ഒരു മലയാളം ഗൈഡ്."
    questions = "".join(question_card(q) for q in QUESTIONS)
    pages = "".join(
        f'<figure><img src="{EB}page-{k}.webp" alt="ബുക്കിലെ ഒരു പേജ്: {e(c)}" width="600" height="810" loading="lazy"></figure>'
        for k, c in SAMPLES)
    who = "".join(f"<li><b>{e(a)}</b><p>{e(b)}</p></li>" for a, b in FOR)
    terms = "".join(f"<li><b>{e(a)}</b><p>{e(b)}</p></li>" for a, b in TERMS)
    notfor = "".join(f"<p>{e(a)}</p>" for a in NOT_FOR)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    if LIVE:
        ld.append({"@context": "https://schema.org", "@type": "Book", "name": BOOK["title"], "inLanguage": "ml",
                   "bookFormat": "https://schema.org/EBook", "image": f"{SITE}{EB}share.jpg",
                   "author": {"@type": "Person", "name": "ബൈജു"}, "copyrightYear": YEAR,
                   "publisher": {"@type": "Organization", "name": "Clipit Store"}})
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    robots = "" if LIVE else '<meta name="robots" content="noindex">\n'
    note = (f'<p class="eb-note">{e(CTA_NOTE)}</p>' if CTA_NOTE else "") + (
        '<p class="eb-note">ഡിജിറ്റൽ ബുക്ക്, റിട്ടേൺ ഇല്ല. <a href="#terms">നിബന്ധനകൾ</a></p>' if LIVE else "")
    old = f'<s class="js-s" aria-label="യഥാർത്ഥ വില {FULL_PRICE} രൂപ">₹{FULL_PRICE}</s>' if FULL_PRICE else ""
    until = '<p class="eb-until" hidden></p>' if SHOW_OFFER else ""
    offer_js = """
  var START = Date.parse("%sT00:00:00+05:30"), DAY = 864e5, PH = %s, FULL = %d;
  var CYCLE = PH.reduce(function (n, x) { return n + x[0]; }, 0);
  var all = function (q, f) { document.querySelectorAll(q).forEach(f); };
  var dayName = function (n) { return new Intl.DateTimeFormat("ml-IN", { day: "numeric", month: "long", timeZone: "Asia/Kolkata" }).format(new Date(START + n * DAY + DAY / 2)); };
  function showOffer(now) {
    var day = Math.max(0, Math.floor((now - START) / DAY)), d = day %% CYCLE, i = 0, last = day - d - 1;
    while (d >= PH[i][0]) { d -= PH[i][0]; last += PH[i][0]; i++; }
    last += PH[i][0];
    var price = PH[i][1], next = PH[i + 1], cut = price < FULL;
    all(".js-p", function (x) { x.textContent = "₹" + price; });
    all(".js-s", function (x) { x.style.display = cut ? "" : "none"; });
    all(".off", function (x) { x.style.display = cut ? "" : "none"; x.textContent = "ഓഫർ: " + Math.round(100 - price * 100 / FULL) + "%% കുറവ്"; });
    all(".eb-until", function (x) {
      x.hidden = !cut;
      x.innerHTML = "₹" + price + " ഓഫർ <b>" + dayName(last) + "</b> വരെ." + (i === 0 && next ? " അതുകഴിഞ്ഞാൽ ₹" + next[1] + "." : "");
    });
    all(".eb-cta", function (a) {
      var t = a.querySelector("span");
      t.textContent = t.textContent.replace(/₹\\d+/, "₹" + price);
      a.href = a.href.replace(/(%%E2%%82%%B9)\\d+/, "$1" + price);
    });
  }
  showOffer(Date.now());
  document.addEventListener("visibilitychange", function () { if (!document.hidden) showOffer(Date.now()); });%s""" % (
        OFFER_START, json.dumps(PHASES), FULL_PRICE,
        "" if LIVE else "\n  window.ebPreview = function (day) { showOffer(START + day * DAY + 1); };") if SHOW_OFFER else ""
    off = f'<span class="off">ഓഫർ: {round(100 - PRICE * 100 / FULL_PRICE)}% കുറവ്</span>' if FULL_PRICE else ""
    end_h = hd("ആദ്യത്തെ മാഗ്നറ്റ് ഉണ്ടാക്കാൻ റെഡിയാണോ?") if LIVE else hd("ബുക്ക് റെഡിയാക്കുകയാണ്")
    end_p = (f"മലയാളം ഇ-ബുക്ക്, ₹{PRICE}." if LIVE else "ഒരു മെസ്സേജ് അയച്ചിട്ടാൽ മതി. റെഡിയാകുമ്പോൾ ഞാൻ WhatsApp-ൽ അറിയിക്കാം.")
    return f"""<!DOCTYPE html>
<html lang="ml">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{SITE}{PATH}">
<meta name="theme-color" content="#0B1268">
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
<link rel="preload" href="/assets/fonts/gayathri-400.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
{lds}{pixel()}</head>
<body class="eb">
<header class="eb-top"><div class="in"><a href="/ml/"><img src="/assets/img/logo.webp" alt="Clipit Store" width="180" height="180"></a><a href="#inside">ബുക്കിൽ എന്തൊക്കെ?</a></div></header>
<main>
<section class="eb-hero"><div class="eb-w">
  <div class="a"><p class="eb-kind">മലയാളം ഇ-ബുക്ക്: {e(BOOK['title'])}</p><h1>{hd('പതിനായിരങ്ങൾ മുടക്കുന്നതിന് മുൻപ്')} <em>{hd('ആദ്യം ഇതൊന്ന് പഠിക്കൂ')}</em></h1></div>
  <div class="b"><div class="eb-book"><div class="bk"><img src="{EB}cover.webp" alt="{e(BOOK['title'])} ഇ-ബുക്കിന്റെ കവർ" width="800" height="1131"></div>
    <img class="mg" src="{IMG}custom-photo-fridge-magnet-3-sm.webp" alt="" width="300" height="300"></div></div>
  <div class="c"><p>ആദ്യമേ 30,000 – 40,000 രൂപ മുടക്കി റിസ്ക് എടുക്കേണ്ട. വെറും <span class="js-p">₹{PRICE}</span>-ന് ഈ ബുക്ക് വായിക്കൂ. ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് ബിസിനസ് നിങ്ങൾക്ക് പറ്റിയതാണോ എന്ന് എന്നിട്ട് തീരുമാനിക്കൂ.</p>
    <div class="eb-price">{old}<b class="js-p">₹{PRICE}</b>{off}</div>{until}
    {cta()}{note}</div>
</div></section>

<section class="eb-facts"><div class="eb-w"><ul>
  <li><b>5000+</b><span>ഞാൻ ഇതുവരെ വിറ്റ മാഗ്നറ്റുകൾ</span></li>
  <li><b>1 വർഷം+</b><span>ഈ ബിസിനസ് ചെയ്തുള്ള അനുഭവം</span></li>
  <li><b>{N_CH}</b><span>അധ്യായങ്ങൾ, മുഴുവൻ മലയാളത്തിൽ</span></li>
</ul></div></section>

<section><div class="eb-w eb-bento">
  <div class="ph"><img src="{IMG}custom-photo-fridge-magnet-2.webp" alt="ഫോട്ടോകൾ പ്രിന്റ് ചെയ്ത അഞ്ച് ചതുര ഫ്രിഡ്ജ് മാഗ്നറ്റുകൾ" width="800" height="800" loading="lazy"></div>
  <div class="what"><h2>{hd('ഒരു ഫോട്ടോയിൽ നിന്ന് ഒരു ബിസിനസ്')}</h2>
    <p>കസ്റ്റമറുടെ സ്വന്തം ഫോട്ടോ വച്ച ഒരു കുഞ്ഞു ഫ്രിഡ്ജ് മാഗ്നറ്റ്.</p>
    <p>പിറന്നാൾ, കല്യാണം, ട്രിപ്പ്. ആളുകൾ ഇത് വാങ്ങുന്നത് ഒരു സാധനമായിട്ടല്ല, ഒരു ഓർമ്മയായിട്ടാണ്.</p>
    <p>ഇത് വീട്ടിൽ ഇരുന്ന് ഉണ്ടാക്കാം. എങ്ങനെ എന്നതാണ് ഈ ബുക്ക്.</p></div>
  <div class="why"><h2>{hd('എന്തിനാണ് ഞാൻ ഇത് എഴുതിയത്?')}</h2>
    <p>ഞാൻ തുടങ്ങുമ്പോൾ ചോദിക്കാൻ ആരുമുണ്ടായിരുന്നില്ല.</p>
    <p class="q">ഏത് മെഷീൻ? ഏത് പേപ്പർ? എത്ര രൂപയ്ക്ക് വിൽക്കണം? എവിടെ വിൽക്കണം?</p>
    <p>ഓരോന്നും പലരോടും ചോദിച്ചും, തെറ്റിയും തിരുത്തിയുമാണ് ഞാൻ പഠിച്ചെടുത്തത്. ആ വഴി നിങ്ങൾക്ക് എളുപ്പമാക്കാനാണ് ഈ ബുക്ക്.</p>
    <p>കേട്ടറിഞ്ഞ കാര്യങ്ങളല്ല. ഞാൻ ചെയ്തു നോക്കിയ രീതികളും എന്റെ സ്വന്തം കണക്കുകളുമാണ് ഇതിലുള്ളത്.</p>
    <p class="sig">Clipit Store</p></div>
  <div class="ma"><img src="{EB}machine.webp" alt="ഫ്രിഡ്ജ് മാഗ്നറ്റ് പ്രസ് ചെയ്യുന്ന മെഷീൻ" width="708" height="883" loading="lazy"></div>
</div></section>

<section id="inside" class="eb-ask"><div class="eb-w mid">
  <h2>{hd('ഈ ചോദ്യങ്ങൾ നിങ്ങളുടെ മനസ്സിലുണ്ടോ?')}</h2>
  <p>എല്ലാത്തിനും ഉത്തരം ബുക്കിലുണ്ട്. {N_CH} അധ്യായങ്ങളിലായി.</p>
  <ul class="eb-q">{questions}</ul>
  {cta()}
</div></section>

<section class="eb-peek"><div class="eb-w mid">
  <h2>{hd('ബുക്കിന്റെ ഉള്ളിൽ നിന്ന്')}</h2>
  <p>ബാക്കി വായിക്കാൻ ബുക്ക് തുറക്കണം.</p>
  <div class="eb-pages">{pages}</div>
</div></section>

<section class="eb-who"><div class="eb-w mid">
  <h2>{hd('ഇത് ആർക്കൊക്കെ പറ്റും?')}</h2>
  <ul class="eb-for">{who}</ul>
  <div class="eb-not"><h3>ഇത് ആർക്ക് പറ്റില്ല?</h3>{notfor}</div>
</div></section>

<section class="eb-faq"><div class="eb-w"><h2 class="mid">{hd('സംശയങ്ങൾ')}</h2>{faq}</div></section>

<section class="eb-terms" id="terms"><div class="eb-w"><h2 class="mid">{hd('വാങ്ങുന്നതിന് മുൻപ് അറിയാൻ')}</h2>
  <ul class="eb-for">{terms}</ul></div></section>

<section class="eb-end"><div class="eb-w"><div class="pn"><h2>{end_h}</h2><p>{e(end_p)}</p>{cta()}</div></div></section>
</main>
<footer class="eb-foot"><div class="eb-w">
  <p>ഈ പേജിലെയും ബുക്കിലെയും കണക്കുകൾ എഴുതിയ ആളുടെ അനുഭവത്തിൽ നിന്നുള്ളതാണ്. വരുമാനത്തിന് ഗ്യാരന്റി ഇല്ല. ഓരോരുത്തരുടെയും ഫലം വ്യത്യസ്തമായിരിക്കും.</p>
  <p>© {YEAR} {OWNER}. എല്ലാ അവകാശങ്ങളും നിക്ഷിപ്തം.</p>
  <a href="/ml/">Clipit Store</a><a href="https://instagram.com/{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
</div></footer>
<div class="eb-bar" id="bar"><div>{old}<b class="js-p">₹{PRICE}</b></div>{cta()}</div>
<script>
(function () {{
{offer_js}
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
