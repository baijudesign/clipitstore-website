"""
Fridge magnet landing page for Meta ads.
Writes /fridge-magnet/index.html (English) and /ml/fridge-magnet/index.html (Malayalam).
Run from the repo root:  python3 _source/landing_fridge.py

To change videos: put MP4 files (9:16, under ~8 MB) in assets/video/ and fill REELS below.
To change reviews: edit REVIEWS. Remove "sample": True only for real customer reviews.
"""
import html, json, os, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://clipitstore.in"
WA = "917994016295"
PIXEL_ID = "1166217972785443"   # Meta Pixel ID, e.g. "123456789012345". Empty = no tracking code.

IMG = "/assets/img/products/"
GALLERY = [("custom-photo-fridge-magnet-1", "Wedding couple photo printed on a square fridge magnet"),
           ("custom-photo-fridge-magnet-2", "Five custom photo magnets on a dark fridge door"),
           ("custom-photo-fridge-magnet-3", "Baby photo fridge magnet held between two fingers"),
           ("custom-photo-fridge-magnet-4", "A stack of square photo magnets"),
           ("custom-photo-fridge-magnet-5", "Photo magnets on a white background")]

# Reel videos (9:16). src empty = shows the poster photo with "Video coming soon".
REELS = [
    {"src": "", "poster": "banner-1"},
    {"src": "", "poster": "custom-photo-fridge-magnet-2"},
    {"src": "", "poster": "custom-photo-fridge-magnet-3"},
    {"src": "", "poster": "custom-photo-fridge-magnet-1"},
]

TIERS = [(1, 99, 149), (2, 199, None), (3, 289, None), (4, 379, None), (5, 459, None)]  # (qty, price, struck-out price)

REVIEWS = [  # SAMPLE reviews: replace with real ones before running ads
    {"name": "Anjali R.", "place": {"en": "Kochi", "ml": "കൊച്ചി"}, "stars": 5, "sample": True,
     "text": {"en": "Ordered 5 magnets of our wedding photos. Print is sharp and colours are bright. My parents loved them.",
              "ml": "കല്യാണ ഫോട്ടോകളുടെ 5 മാഗ്നറ്റ് ഓർഡർ ചെയ്തു. പ്രിന്റ് നല്ല ക്ലിയർ, നിറങ്ങളും നല്ലത്. അച്ഛനും അമ്മയ്ക്കും വളരെ ഇഷ്ടപ്പെട്ടു."}},
    {"name": "Rahul M.", "place": {"en": "Thrissur", "ml": "തൃശ്ശൂർ"}, "stars": 5, "sample": True,
     "text": {"en": "Very easy to order. I just sent the photos on WhatsApp and got the magnets in a few days.",
              "ml": "ഓർഡർ ചെയ്യാൻ വളരെ എളുപ്പം. ഫോട്ടോകൾ വാട്സ്ആപ്പിൽ അയച്ചു, കുറച്ച് ദിവസത്തിനുള്ളിൽ മാഗ്നറ്റ് കിട്ടി."}},
    {"name": "Fathima S.", "place": {"en": "Kozhikode", "ml": "കോഴിക്കോട്"}, "stars": 4, "sample": True,
     "text": {"en": "Gave my baby's photos as a gift to the grandparents. Good quality for the price.",
              "ml": "കുഞ്ഞിന്റെ ഫോട്ടോകൾ മുത്തശ്ശനും മുത്തശ്ശിക്കും സമ്മാനമായി കൊടുത്തു. ഈ വിലയ്ക്ക് നല്ല ക്വാളിറ്റി."}},
    {"name": "Arjun K.", "place": {"en": "Bengaluru", "ml": "ബെംഗളൂരു"}, "stars": 5, "sample": True,
     "text": {"en": "Ordered from outside Kerala and it reached safely. Packing was good.",
              "ml": "കേരളത്തിന് പുറത്തുനിന്നാണ് ഓർഡർ ചെയ്തത്, സുരക്ഷിതമായി എത്തി. പാക്കിംഗും നല്ലതായിരുന്നു."}},
]

T = {
 "en": {
  "title": "Custom Photo Fridge Magnets from ₹99 | Clipit Store",
  "desc": "Turn your favourite photos into 2 x 2 inch metal fridge magnets. ₹99 for one, ₹459 for 5. Order on WhatsApp, delivery across India.",
  "pill": "Bestseller · 2 x 2 inch metal magnet",
  "h1a": "Your favourite photo,", "h1b": "on your fridge.",
  "lead": "Send us any photo on WhatsApp. We print it on a glossy square fridge magnet and deliver it to your home.",
  "from": "Starting at", "off": "33% off",
  "cta": "Order on WhatsApp", "ctaSel": "Order {q} for ₹{p}",
  "chips": ["2 x 2 inch (5 x 5 cm)", "Metal magnet", "Delivery across India", "Order on WhatsApp"],
  "packsT": "How many do you need?", "packsS": "The more you take, the less each one costs. Pick a pack and order on WhatsApp.",
  "pcs": "{q} magnet", "pcsN": "{q} magnets", "each": "₹{e} each", "popular": "Most popular", "best": "Best value",
  "reelsT": "See them for real", "reelsS": "Short videos of orders we made.", "soon": "Video coming soon",
  "howT": "Here is how to order", "how": [("Pick a pack", "Pick how many magnets you need."),
                                  ("Send photos on WhatsApp", "Tap the order button and send your photos in the same chat."),
                                  ("We take care of the rest", "We confirm your order, print it and send it to your address.")],
  "galT": "Photos", "revT": "What customers say", "sample": "Sample review",
  "useT": "Great for", "uses": ["Birthday gifts", "Wedding memories", "Baby's first photos", "Couple gifts", "Family photos", "Travel memories"],
  "faqT": "Questions", "faq": [
    ("What size is the magnet?", "Each magnet is 2 x 2 inch (5 x 5 cm), square, made of metal with a glossy photo print."),
    ("How do I send my photos?", "Tap Order on WhatsApp. WhatsApp opens with your order details. Send the message, then send your photos in the same chat."),
    ("Can I use photos from my phone?", "Yes. Any clear phone photo works. We will tell you if a photo is too blurry before printing."),
    ("Do you deliver outside Kerala?", "Yes, we deliver across India. Ask us on WhatsApp for delivery charges and time to your place."),
    ("Can I order more than 5?", "Yes. Message us on WhatsApp with the number you need and we will give you a price.")],
  "finT": "Make your fridge smile", "finS": "One photo is ₹99. A set of 5 is ₹459.",
  "lang": "മലയാളം", "back": "See all products",
  "msg": "Hello Clipit Store, I want to order Custom Photo Fridge Magnets.\nQuantity: {q}\nTotal: ₹{p}\n(from the fridge magnet page)",
 },
 "ml": {
  "title": "കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് ₹99 മുതൽ | Clipit Store",
  "desc": "നിങ്ങളുടെ ഇഷ്ട ഫോട്ടോകൾ 2 x 2 ഇഞ്ച് മെറ്റൽ ഫ്രിഡ്ജ് മാഗ്നറ്റാക്കാം. ഒന്നിന് ₹99, 5 എണ്ണത്തിന് ₹459. വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യാം.",
  "pill": "ബെസ്റ്റ് സെല്ലർ · 2 x 2 ഇഞ്ച് മെറ്റൽ മാഗ്നറ്റ്",
  "h1a": "ഇഷ്ടപ്പെട്ട ഫോട്ടോ,", "h1b": "ഇനി ഫ്രിഡ്ജിൽ.",
  "lead": "ഏത് ഫോട്ടോ ആയാലും വാട്സ്ആപ്പിൽ അയച്ചാൽ മതി. ഗ്ലോസി ചതുര ഫ്രിഡ്ജ് മാഗ്നറ്റിൽ പ്രിന്റ് ചെയ്ത് ഞങ്ങൾ വീട്ടിൽ എത്തിക്കും.",
  "from": "വില തുടങ്ങുന്നത്", "off": "33% ഓഫ്",
  "cta": "വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യൂ", "ctaSel": "{q} എണ്ണം ₹{p}-ന് ഓർഡർ ചെയ്യൂ",
  "chips": ["2 x 2 ഇഞ്ച് (5 x 5 cm)", "മെറ്റൽ മാഗ്നറ്റ്", "ഇന്ത്യയിലെവിടെയും ഡെലിവറി", "വാട്സ്ആപ്പിൽ ഓർഡർ"],
  "packsT": "എത്ര എണ്ണം വേണം?", "packsS": "കൂടുതൽ എടുത്താൽ ഒന്നിന് വില കുറയും. പാക്ക് തിരഞ്ഞെടുത്ത് വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യൂ.",
  "pcs": "{q} മാഗ്നറ്റ്", "pcsN": "{q} മാഗ്നറ്റ്", "each": "ഒന്നിന് ₹{e}", "popular": "കൂടുതൽ പേർ എടുക്കുന്നത്", "best": "കൂടുതൽ ലാഭം",
  "reelsT": "റിയൽ ആയി കാണാം", "reelsS": "ഞങ്ങൾ ചെയ്ത ഓർഡറുകളുടെ ചെറിയ വീഡിയോകൾ.", "soon": "വീഡിയോ ഉടൻ",
  "howT": "ഓർഡർ ചെയ്യുന്നത് ഇങ്ങനെ", "how": [("പാക്ക് എടുക്കൂ", "എത്ര മാഗ്നറ്റ് വേണം എന്ന് തിരഞ്ഞെടുക്കൂ."),
                                  ("ഫോട്ടോ വാട്സ്ആപ്പിൽ അയക്കൂ", "ഓർഡർ ബട്ടൺ അമർത്തി, അതേ ചാറ്റിൽ ഫോട്ടോ അയച്ചാൽ മതി."),
                                  ("ബാക്കി ഞങ്ങൾ നോക്കാം", "ഓർഡർ ഉറപ്പിച്ച്, പ്രിന്റ് ചെയ്ത്, നിങ്ങളുടെ അഡ്രസ്സിലേക്ക് അയക്കും.")],
  "galT": "ഫോട്ടോകൾ", "revT": "കസ്റ്റമേഴ്സ് പറയുന്നത്", "sample": "സാമ്പിൾ റിവ്യൂ",
  "useT": "ഇതിനൊക്കെ പറ്റും", "uses": ["പിറന്നാൾ സമ്മാനം", "കല്യാണ ഓർമ്മകൾ", "കുഞ്ഞിന്റെ ഫോട്ടോകൾ", "കപ്പിൾ ഗിഫ്റ്റ്", "കുടുംബ ഫോട്ടോകൾ", "യാത്രാ ഓർമ്മകൾ"],
  "faqT": "സംശയങ്ങൾ", "faq": [
    ("മാഗ്നറ്റിന്റെ സൈസ് എത്ര?", "ഓരോ മാഗ്നറ്റും 2 x 2 ഇഞ്ച് (5 x 5 cm) ചതുരം. മെറ്റലിൽ, ഗ്ലോസി ഫോട്ടോ പ്രിന്റ്."),
    ("ഫോട്ടോ എങ്ങനെ അയക്കും?", "ഓർഡർ ബട്ടൺ അമർത്തിയാൽ ഓർഡർ വിവരങ്ങളുമായി വാട്സ്ആപ്പ് തുറക്കും. ആ മെസ്സേജ് അയച്ചിട്ട് അതേ ചാറ്റിൽ ഫോട്ടോ അയക്കൂ."),
    ("ഫോണിലെ ഫോട്ടോ മതിയോ?", "മതി. ക്ലിയർ ആയ ഏത് ഫോൺ ഫോട്ടോയും മതി. ഫോട്ടോ മങ്ങിയതാണെങ്കിൽ പ്രിന്റ് ചെയ്യുന്നതിന് മുൻപേ ഞങ്ങൾ പറയും."),
    ("കേരളത്തിന് പുറത്ത് ഡെലിവറി ഉണ്ടോ?", "ഉണ്ട്, ഇന്ത്യയിൽ എവിടെയും എത്തിക്കും. ഡെലിവറി ചാർജും എത്ര ദിവസം എടുക്കും എന്നതും വാട്സ്ആപ്പിൽ ചോദിക്കൂ."),
    ("5-ൽ കൂടുതൽ ഓർഡർ ചെയ്യാമോ?", "ചെയ്യാം. എത്ര വേണം എന്ന് വാട്സ്ആപ്പിൽ അയക്കൂ, വില പറയാം.")],
  "finT": "ഫ്രിഡ്ജ് ഒന്ന് ചിരിക്കട്ടെ", "finS": "ഒരു ഫോട്ടോയ്ക്ക് ₹99. 5 എണ്ണത്തിന്റെ സെറ്റിന് ₹459.",
  "lang": "English", "back": "എല്ലാ പ്രോഡക്ട്സും കാണാം",
  "msg": "ഹലോ Clipit Store, എനിക്ക് കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് ഓർഡർ ചെയ്യണം.\nഎണ്ണം: {q}\nആകെ: ₹{p}\n(ഫ്രിഡ്ജ് മാഗ്നറ്റ് പേജിൽ നിന്ന്)",
 },
}

WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg>'

CSS = """
.lp { --r: 18px; }
.lp-top { position: sticky; top: 0; z-index: 50; background: var(--yellow); border-bottom: 3px solid var(--navy); }
.lp-top .in { max-width: 1100px; margin: 0 auto; padding: 6px max(16px, env(safe-area-inset-left)); display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.lp-top img { height: 56px; width: auto; }
.lp-top .r { display: flex; gap: 10px; align-items: center; }
.lp-wrap { max-width: 1100px; margin: 0 auto; padding: 0 16px; }
.lp-hero { background: linear-gradient(160deg, #070C48 0%, var(--navy) 55%, var(--navy-2) 100%); color: #fff; }
.lp-hero .lp-wrap { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; padding-top: 48px; padding-bottom: 56px; }
.lp-hero h1 { font-family: "Fredoka", "Anek ML Cond", sans-serif; font-size: clamp(2.2rem, 5vw, 3.6rem); line-height: 1.08; margin: 14px 0 16px; text-wrap: balance; }
.lp-hero h1 span { color: var(--yellow); }
.lp-hero .lead { color: #D5DAFF; font-size: 1.1rem; max-width: 34em; }
.lp-price { display: flex; align-items: baseline; gap: 12px; margin: 22px 0 18px; flex-wrap: wrap; }
.lp-price small { color: #B9C2FF; font-size: .9rem; }
.lp-price b { font-family: "Fredoka", sans-serif; font-size: 2.6rem; color: var(--yellow); line-height: 1; }
.lp-price s { color: #8F98D8; font-size: 1.2rem; }
.lp-price .off { background: #25D366; color: #fff; font-weight: 800; font-size: .8rem; padding: 4px 10px; border-radius: 999px; }
.lp-chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 22px; padding: 0; list-style: none; }
.lp-chips li { border: 1.5px solid rgba(255,255,255,.35); border-radius: 999px; padding: 5px 12px; font-size: .85rem; font-weight: 600; }
.lp-cta { display: inline-flex; align-items: center; justify-content: center; gap: 10px; background: #25D366; color: #fff; font-weight: 800; font-size: 1.1rem; padding: 15px 26px; border-radius: 14px; border: 2px solid var(--navy); box-shadow: 4px 4px 0 var(--yellow); transition: transform .15s; }
.lp-cta:hover { transform: translate(-2px,-2px); }
.lp-cta svg { width: 24px; height: 24px; }
.lp-shot { position: relative; }
.lp-shot img { width: 100%; height: auto; aspect-ratio: 1/1; object-fit: cover; border-radius: 22px; border: 4px solid #fff; box-shadow: 10px 10px 0 var(--yellow); }
.lp-sec { padding: 64px 0; }
.lp-sec h2 { font-family: "Fredoka", "Anek ML Cond", sans-serif; font-size: clamp(1.7rem, 3.4vw, 2.4rem); line-height: 1.2; margin-bottom: 8px; text-wrap: balance; }
.lp-sec .sub { color: var(--muted); margin-bottom: 28px; max-width: 40em; }
.lp-alt { background: var(--yellow-soft); border-top: 2px solid var(--navy); border-bottom: 2px solid var(--navy); }
.packs { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; }
.pack { position: relative; background: #fff; border: 2px solid var(--navy); border-radius: var(--r); padding: 18px 12px 16px; text-align: center; cursor: pointer; box-shadow: 4px 4px 0 var(--navy); font: inherit; color: var(--navy); transition: transform .15s, box-shadow .15s; }
.pack:hover { transform: translate(-2px,-2px); }
.pack[aria-pressed="true"] { background: var(--yellow); box-shadow: 6px 6px 0 var(--navy); }
.pack .q { font-weight: 800; font-size: 1.05rem; }
.pack .p { font-family: "Fredoka", sans-serif; font-size: 1.8rem; font-weight: 700; line-height: 1.2; margin-top: 4px; }
.pack s { color: #8A90B0; font-size: .9rem; display: block; }
.pack .e { font-size: .82rem; color: var(--muted); margin-top: 2px; }
.pack .tag { position: absolute; top: -12px; left: 50%; transform: translateX(-50%); white-space: nowrap; background: var(--navy); color: var(--yellow); font-size: .7rem; font-weight: 800; padding: 3px 9px; border-radius: 999px; }
.packs-cta { margin-top: 26px; }
.reels { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.reel { position: relative; aspect-ratio: 9/16; border-radius: var(--r); overflow: hidden; border: 2px solid var(--navy); background: var(--navy); box-shadow: 4px 4px 0 var(--yellow); }
.reel video, .reel img { width: 100%; height: 100%; object-fit: cover; display: block; }
.reel .soon { position: absolute; inset: auto 0 0 0; padding: 26px 10px 12px; background: linear-gradient(transparent, rgba(11,18,104,.92)); color: #fff; font-weight: 700; font-size: .85rem; text-align: center; }
.reel .play { position: absolute; top: 50%; left: 50%; width: 54px; height: 54px; margin: -27px 0 0 -27px; border-radius: 50%; background: rgba(255,255,255,.85); display: grid; place-items: center; }
.reel .play::after { content: ""; border-left: 16px solid var(--navy); border-top: 10px solid transparent; border-bottom: 10px solid transparent; margin-left: 4px; }
.how3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; padding: 0; list-style: none; counter-reset: s; }
.how3 li { background: #fff; border: 2px solid var(--navy); border-radius: var(--r); padding: 22px; box-shadow: 4px 4px 0 var(--navy); counter-increment: s; }
.how3 li::before { content: counter(s); display: grid; place-items: center; width: 40px; height: 40px; border-radius: 12px; background: var(--navy); color: var(--yellow); font-family: "Fredoka", sans-serif; font-weight: 700; font-size: 1.2rem; margin-bottom: 12px; }
.how3 h3 { font-size: 1.1rem; margin-bottom: 4px; }
.how3 p { color: var(--muted); font-size: .95rem; }
.gal { display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; }
.gal img { width: 100%; height: auto; aspect-ratio: 1/1; object-fit: cover; border-radius: 14px; border: 2px solid var(--navy); }
.uses { display: flex; flex-wrap: wrap; gap: 10px; padding: 0; list-style: none; }
.uses li { background: #fff; border: 2px solid var(--navy); border-radius: 999px; padding: 8px 16px; font-weight: 700; }
.revs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.rev { background: #fff; border: 2px solid var(--navy); border-radius: var(--r); padding: 18px; box-shadow: 4px 4px 0 var(--yellow); display: flex; flex-direction: column; gap: 8px; }
.rev .st { color: #F5A623; letter-spacing: 2px; }
.rev p { color: var(--ink); font-size: .95rem; flex: 1; }
.rev .who { font-weight: 800; font-size: .9rem; }
.rev .who span { font-weight: 500; color: var(--muted); }
.rev .smp { align-self: flex-start; background: #FFE3E3; color: #9B1C1C; font-size: .72rem; font-weight: 800; padding: 3px 8px; border-radius: 6px; letter-spacing: .03em; }
.lp-faq { max-width: 760px; display: flex; flex-direction: column; gap: 12px; }
.lp-fin { text-align: center; background: var(--yellow); border: 3px solid var(--navy); border-radius: 24px; padding: 40px 20px; box-shadow: 8px 8px 0 var(--navy); }
.lp-fin p { margin: 6px 0 22px; font-weight: 600; }
.lp-foot { text-align: center; padding: 28px 16px 110px; color: var(--muted); font-size: .9rem; }
.lp-foot a { text-decoration: underline; }
.lp-bar { position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; background: #fff; border-top: 2px solid var(--navy); padding: 10px max(16px, env(safe-area-inset-left)) calc(10px + env(safe-area-inset-bottom)); display: flex; align-items: center; justify-content: space-between; gap: 12px; transform: translateY(110%); transition: transform .25s; }
.lp-bar.show { transform: none; }
.lp-bar .bp { font-family: "Fredoka", sans-serif; font-size: 1.4rem; font-weight: 700; line-height: 1.1; }
.lp-bar .bp small { display: block; font-family: "Inter", sans-serif; font-size: .78rem; color: var(--muted); font-weight: 600; }
.lp-bar .lp-cta { padding: 12px 18px; font-size: 1rem; box-shadow: 3px 3px 0 var(--navy); }
html[lang="ml"] .lp-hero h1, html[lang="ml"] .lp-sec h2 { font-family: "Anek ML Cond", sans-serif; font-weight: 800; line-height: 1.25; }
html[lang="ml"] .lp-cta, html[lang="ml"] .pack .q, html[lang="ml"] .uses li, html[lang="ml"] .how3 h3, html[lang="ml"] .rev .who { font-family: "Anek ML Cond", sans-serif; font-weight: 700; }
html[lang="ml"] .lp .lead, html[lang="ml"] .rev p, html[lang="ml"] .how3 p, html[lang="ml"] .lp-sec .sub { font-family: "Manjari", "Anek ML Cond", sans-serif; line-height: 1.85; }
@media (max-width: 860px) {
  .lp-hero .lp-wrap { grid-template-columns: 1fr; padding-top: 22px; gap: 22px; }
  .lp-shot { order: -1; max-width: 280px; margin: 0 auto; }
  .packs { grid-template-columns: repeat(3, 1fr); }
  .reels { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 10px; }
  .reel { flex: 0 0 62%; scroll-snap-align: start; }
  .how3, .revs { grid-template-columns: 1fr 1fr; }
  .gal { grid-template-columns: repeat(3, 1fr); }
  .lp-sec { padding: 48px 0; }
}
@media (max-width: 520px) {
  .packs { grid-template-columns: 1fr 1fr; }
  .how3, .revs { grid-template-columns: 1fr; }
  .lp-top img { height: 46px; }
  .lp-hero .lp-cta { width: 100%; }
}
"""

def page(lang):
    L = T[lang]
    other = "ml" if lang == "en" else "en"
    pre = "" if lang == "en" else "/ml"
    path = f"{pre}/fridge-magnet/"
    e = html.escape
    def wa(q, p):
        return f"https://wa.me/{WA}?text=" + urllib.parse.quote(L["msg"].format(q=q, p=p))
    packs = []
    for q, p, o in TIERS:
        tag = L["popular"] if q == 3 else (L["best"] if q == 5 else "")
        packs.append(f'<button type="button" class="pack" data-q="{q}" data-p="{p}" aria-pressed="{"true" if q == 3 else "false"}">'
                     f'{f"<span class=tag>{e(tag)}</span>" if tag else ""}'
                     f'<div class="q">{e((L["pcs"] if q == 1 else L["pcsN"]).format(q=q))}</div>'
                     + (f'<s>₹{o}</s>' if o else '<s>&nbsp;</s>') + f'<div class="p">₹{p}</div><div class="e">{e(L["each"].format(e=round(p / q)))}</div></button>')
    reels = []
    for r in REELS:
        poster = f'{IMG}{r["poster"]}.webp'
        if r["src"]:
            reels.append(f'<div class="reel"><video src="{r["src"]}" poster="{poster}" muted loop playsinline preload="none" controls></video></div>')
        else:
            reels.append(f'<div class="reel"><img src="{poster}" alt="" loading="lazy"><span class="play" aria-hidden="true"></span><span class="soon">{e(L["soon"])}</span></div>')
    revs = "".join(
        f'<figure class="rev">{"<span class=smp>" + e(L["sample"]) + "</span>" if r["sample"] else ""}'
        f'<div class="st" aria-label="{r["stars"]} / 5">{"★" * r["stars"]}{"☆" * (5 - r["stars"])}</div>'
        f'<p>{e(r["text"][lang])}</p><figcaption class="who">{e(r["name"])} <span>· {e(r["place"][lang])}</span></figcaption></figure>'
        for r in REVIEWS)
    gal = "".join(f'<img src="{IMG}{g}.webp" alt="{e(a)}" width="800" height="800" loading="lazy">' for g, a in GALLERY)
    faq = "".join(f'<details class="faq-item"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in L["faq"])
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]}
    prod_ld = {"@context": "https://schema.org", "@type": "Product", "name": "Custom Photo Fridge Magnet",
               "image": [f"{SITE}{IMG}custom-photo-fridge-magnet-1.jpg"], "brand": {"@type": "Brand", "name": "Clipit Store"},
               "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": "99", "highPrice": "459", "offerCount": "5",
                          "availability": "https://schema.org/InStock", "url": SITE + path}}
    pixel = "" if not PIXEL_ID else f"""<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{PIXEL_ID}');fbq('track','PageView');fbq('track','ViewContent',{{content_name:'Custom Photo Fridge Magnet',currency:'INR',value:99}});</script>"""
    data = {"msg": L["msg"], "wa": WA, "ctaSel": L["ctaSel"], "pcs": L["pcs"], "pcsN": L["pcsN"], "tiers": [[q, p] for q, p, _ in TIERS]}
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(L['title'])}</title>
<meta name="description" content="{e(L['desc'])}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}/fridge-magnet/">
<link rel="alternate" hreflang="ml" href="{SITE}/ml/fridge-magnet/">
<meta name="theme-color" content="#FFCC1A">
<meta property="og:type" content="product">
<meta property="og:site_name" content="Clipit Store">
<meta property="og:title" content="{e(L['title'])}">
<meta property="og:description" content="{e(L['desc'])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{IMG}custom-photo-fridge-magnet-1.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/icon-32.png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fredoka:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(prod_ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
{pixel}
</head>
<body class="lp">
<header class="lp-top"><div class="in">
  <a href="{pre}/"><img src="/assets/img/logo.webp" alt="Clipit Store" width="180" height="180"></a>
  <div class="r"><a class="lang-btn" href="{'/ml' if other == 'ml' else ''}/fridge-magnet/" hreflang="{other}">{e(L['lang'])}</a></div>
</div></header>
<main id="main">
<section class="lp-hero"><div class="lp-wrap">
  <div>
    <span class="pill">{e(L['pill'])}</span>
    <h1>{e(L['h1a'])} <span>{e(L['h1b'])}</span></h1>
    <p class="lead">{e(L['lead'])}</p>
    <div class="lp-price"><small>{e(L['from'])}</small><b>₹99</b><s>₹149</s><span class="off">{e(L['off'])}</span></div>
    <a class="lp-cta wa-order" href="{wa(1, 99)}" target="_blank" rel="noopener" data-q="1" data-p="99">{WA_ICON}<span>{e(L['cta'])}</span></a>
    <ul class="lp-chips">{''.join(f'<li>{e(c)}</li>' for c in L['chips'])}</ul>
  </div>
  <div class="lp-shot"><img src="{IMG}custom-photo-fridge-magnet-1.webp" alt="{e(GALLERY[0][1])}" width="800" height="800" fetchpriority="high"></div>
</div></section>

<section class="lp-sec" id="packs"><div class="lp-wrap">
  <h2>{e(L['packsT'])}</h2><p class="sub">{e(L['packsS'])}</p>
  <div class="packs" role="group">{''.join(packs)}</div>
  <div class="packs-cta"><a class="lp-cta wa-order" id="pack-cta" href="{wa(3, 289)}" target="_blank" rel="noopener">{WA_ICON}<span>{e(L['ctaSel'].format(q=3, p=289))}</span></a></div>
</div></section>

<section class="lp-sec lp-alt"><div class="lp-wrap">
  <h2>{e(L['reelsT'])}</h2><p class="sub">{e(L['reelsS'])}</p>
  <div class="reels">{''.join(reels)}</div>
</div></section>

<section class="lp-sec"><div class="lp-wrap">
  <h2>{e(L['howT'])}</h2>
  <ol class="how3">{''.join(f'<li><h3>{e(h)}</h3><p>{e(d)}</p></li>' for h, d in L['how'])}</ol>
</div></section>

<section class="lp-sec lp-alt"><div class="lp-wrap">
  <h2>{e(L['galT'])}</h2>
  <div class="gal">{gal}</div>
  <h2 style="margin-top:40px">{e(L['useT'])}</h2>
  <ul class="uses">{''.join(f'<li>{e(u)}</li>' for u in L['uses'])}</ul>
</div></section>

<section class="lp-sec"><div class="lp-wrap">
  <h2>{e(L['revT'])}</h2>
  <div class="revs" style="margin-top:22px">{revs}</div>
</div></section>

<section class="lp-sec lp-alt"><div class="lp-wrap">
  <h2>{e(L['faqT'])}</h2>
  <div class="lp-faq" style="margin-top:20px">{faq}</div>
</div></section>

<section class="lp-sec"><div class="lp-wrap">
  <div class="lp-fin"><h2>{e(L['finT'])}</h2><p>{e(L['finS'])}</p>
  <a class="lp-cta wa-order" href="{wa(1, 99)}" target="_blank" rel="noopener" data-q="1" data-p="99">{WA_ICON}<span>{e(L['cta'])}</span></a></div>
</div></section>
</main>
<footer class="lp-foot">© Clipit Store · Kerala · <a href="{pre}/">{e(L['back'])}</a></footer>
<div class="lp-bar" id="lp-bar"><div class="bp" id="bar-p">₹289<small id="bar-q"></small></div>
  <a class="lp-cta wa-order" id="bar-cta" href="{wa(3, 289)}" target="_blank" rel="noopener">{WA_ICON}<span>{e(L['cta'])}</span></a></div>
<script>
(function () {{
  var D = {json.dumps(data, ensure_ascii=False)};
  var link = function (q, p) {{ return "https://wa.me/" + D.wa + "?text=" + encodeURIComponent(D.msg.replace("{{q}}", q).replace("{{p}}", p)); }};
  var packCta = document.getElementById("pack-cta"), barCta = document.getElementById("bar-cta"), barP = document.getElementById("bar-p"), bar = document.getElementById("lp-bar");
  var pick = function (q, p) {{
    document.querySelectorAll(".pack").forEach(function (b) {{ b.setAttribute("aria-pressed", b.dataset.q == q ? "true" : "false"); }});
    packCta.href = barCta.href = link(q, p);
    packCta.querySelector("span").textContent = D.ctaSel.replace("{{q}}", q).replace("{{p}}", p);
    barP.firstChild.nodeValue = "₹" + p;
    document.getElementById("bar-q").textContent = (q == 1 ? D.pcs : D.pcsN).replace("{{q}}", q);
  }};
  document.querySelectorAll(".pack").forEach(function (b) {{ b.addEventListener("click", function () {{ pick(b.dataset.q, b.dataset.p); }}); }});
  pick(3, 289);
  var hero = document.querySelector(".lp-hero"), fin = document.querySelector(".lp-fin");
  var onScroll = function () {{
    var past = hero.getBoundingClientRect().bottom < 0, atEnd = fin.getBoundingClientRect().top < window.innerHeight;
    bar.classList.toggle("show", past && !atEnd);
  }};
  window.addEventListener("scroll", onScroll, {{ passive: true }}); onScroll();
  document.querySelectorAll(".wa-order").forEach(function (a) {{
    a.addEventListener("click", function () {{ if (window.fbq) fbq("track", "Lead"); }});
  }});
  document.querySelectorAll(".reel video").forEach(function (v) {{
    if (!("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (es) {{ es[0].isIntersecting ? v.play().catch(function () {{}}) : v.pause(); }}, {{ threshold: .6 }}).observe(v);
  }});
}})();
</script>
</body>
</html>
"""

for lang, rel in (("en", "fridge-magnet/index.html"), ("ml", "ml/fridge-magnet/index.html")):
    out = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page(lang))
print("wrote fridge-magnet landing pages")
