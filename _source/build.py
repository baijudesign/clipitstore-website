"""
Clipit Store static site builder.

Edit the data below (products, prices, text), then run:
    python3 build.py
It rewrites /mnt/project-files/website (HTML pages, sitemap, robots, js/i18n data).
Photos and fonts live in website/assets and are made once by prepare_assets.py.
"""
import json, os, html
from datetime import date

OUT = os.environ.get("OUT", "/mnt/project-files/website")
SITE = "https://clipitstore.in"
WHATSAPP = "917994016295"
PHONE_DISPLAY = "+91 79940 16295"
EMAIL = "storeclipit@gmail.com"
INSTAGRAM = "clipitstore"
# True: say "Kerala" in the page text (helps local searches). False: footer only.
# Baiju wants only "Kerala" on the site, never the city name.
PLACE_NAMES = True
# Code from Search Console (HTML tag method). Paste only the content="..." value.
GOOGLE_VERIFICATION = ""
# Meta Pixel ("Clipit Store Pixel"). Empty string = no pixel code on the pages.
META_PIXEL_ID = "1166217972785443"

# ---------------------------------------------------------------- products
def tiers(prices, quote_from=None):
    t = [{"v": str(q), "price": p, "label": {"en": f"{q} — ₹{p}", "ml": f"{q} — ₹{p}"}, "qty": {"en": str(q), "ml": str(q)}}
         for q, p in prices]
    if quote_from:
        t.append({"v": f"{quote_from}+", "price": None,
                  "label": {"en": f"{quote_from}+ pieces — Let's talk!", "ml": f"{quote_from}+ എണ്ണം — സംസാരിക്കാം!"},
                  "qty": {"en": f"{quote_from}+", "ml": f"{quote_from}+"}})
    return t

PRODUCTS = [
    {"slug": "custom-photo-fridge-magnet", "photos": 5, "price": 99, "original": 149, "badge": "bestseller",
     "tiers": tiers([(1, 99), (2, 199), (3, 289), (4, 379), (5, 459)]),
     "name": {"en": "Custom Photo Fridge Magnet", "ml": "കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ്"},
     "dims": {"en": "2 x 2 inch (5 x 5 cm)", "ml": "2 x 2 ഇഞ്ച് (5 x 5 cm)"},
     "material": {"en": "Metal", "ml": "മെറ്റൽ"},
     "details": {"en": "Send us your favourite photo and we will turn it into a glossy fridge magnet.",
                 "ml": "നിങ്ങളുടെ ഇഷ്ടഫോട്ടോ അയക്കൂ, ഞങ്ങൾ അത് ഗ്ലോസി ഫ്രിഡ്ജ് മാഗ്നറ്റാക്കി തരാം."}},
    {"slug": "round-button-badge", "photos": 6, "price": 79, "original": 99, "badge": "popular",
     "tiers": tiers([(1, 79), (2, 159), (3, 219), (4, 299)], quote_from=5),
     "name": {"en": "Round Button Badge", "ml": "റൗണ്ട് ബട്ടൺ ബാഡ്ജ്"},
     "dims": {"en": "58mm", "ml": "58mm"},
     "material": {"en": "Metal", "ml": "മെറ്റൽ"},
     "details": {"en": "Custom photo badge with a strong pin back, perfect for bags and jackets.",
                 "ml": "ബാഗിനും ജാക്കറ്റിനും ചേരുന്ന, ഉറപ്പുള്ള പിൻ ഘടിപ്പിച്ച ഫോട്ടോ ബാഡ്ജ്."}},
    {"slug": "round-photo-keychain", "photos": 9, "price": 89, "original": 129, "badge": "gift",
     "tiers": tiers([(1, 89), (2, 179), (3, 259), (4, 319)], quote_from=5),
     "name": {"en": "Round Photo Keychain", "ml": "റൗണ്ട് ഫോട്ടോ കീചെയിൻ"},
     "dims": {"en": "58mm", "ml": "58mm"},
     "material": {"en": "Metal", "ml": "മെറ്റൽ"},
     "details": {"en": "Single side photo keychain, easy to carry and a great gift.",
                 "ml": "സിംഗിൾ സൈഡ് ഫോട്ടോ കീചെയിൻ, കൊണ്ടുനടക്കാൻ എളുപ്പവും സമ്മാനത്തിന് നല്ലതും."}},
    {"slug": "acrylic-polaroid-fridge-magnet", "photos": 4, "price": 179, "original": 249, "badge": "new",
     "name": {"en": "Acrylic Polaroid Fridge Magnet", "ml": "അക്രിലിക് പോളറോയ്ഡ് ഫ്രിഡ്ജ് മാഗ്നറ്റ്"},
     "dims": {"en": "2.5 x 3.5 inch (6.4 x 8.9 cm)", "ml": "2.5 x 3.5 ഇഞ്ച് (6.4 x 8.9 cm)"},
     "material": {"en": "Acrylic", "ml": "അക്രിലിക്"},
     "details": {"en": "A clear acrylic photo magnet that shows your favourite photo beautifully. Sticks easily on the fridge or any metal surface.",
                 "ml": "നിങ്ങളുടെ ഇഷ്ടഫോട്ടോ മനോഹരമായി കാണിക്കുന്ന വ്യക്തമായ അക്രിലിക് ഫോട്ടോ മാഗ്നറ്റ്. ഫ്രിഡ്ജിലോ ഏതെങ്കിലും ലോഹ പ്രതലത്തിലോ എളുപ്പത്തിൽ പതിപ്പിക്കാം."}},
    {"slug": "magnet-photo-frame", "photos": 7, "price": 599, "original": 899, "badge": "new",
     "choice": {"en": "Size", "ml": "സൈസ്"},
     "tiers": [
         {"v": "33x14", "price": 699, "original": 999,
          "label": {"en": "33 x 14 cm — 5 photos", "ml": "33 x 14 cm — 5 ഫോട്ടോ"},
          "dims": {"en": "33 x 14 cm (5 photos)", "ml": "33 x 14 cm (5 ഫോട്ടോ)"}, "qty": {"en": "1", "ml": "1"}},
         {"v": "23x14", "price": 599, "original": 899,
          "label": {"en": "23 x 14 cm — 4 photos", "ml": "23 x 14 cm — 4 ഫോട്ടോ"},
          "dims": {"en": "23 x 14 cm (4 photos)", "ml": "23 x 14 cm (4 ഫോട്ടോ)"}, "qty": {"en": "1", "ml": "1"}}],
     "name": {"en": "Magnet Photo Frame", "ml": "മാഗ്നറ്റ് ഫോട്ടോ ഫ്രെയിം"},
     "dims": {"en": "33 x 14 cm (5 photos)", "ml": "33 x 14 cm (5 ഫോട്ടോ)"},
     "material": {"en": "Wooden", "ml": "മരം"},
     "details": {"en": "A wooden photo frame with a cork board and magnetic photo tiles. Display your favourite memories on your table or shelf.",
                 "ml": "കോർക്ക് ബോർഡും മാഗ്നറ്റിക് ഫോട്ടോ ടൈലുകളും ഉള്ള മര ഫ്രെയിം. നിങ്ങളുടെ ഇഷ്ട ഓർമ്മകൾ മേശയിലോ ഷെൽഫിലോ പ്രദർശിപ്പിക്കൂ."}},
    {"slug": "pearl-beads-keychain", "photos": 5, "price": 129, "original": 199, "badge": "new",
     "name": {"en": "Pearl Beads Keychain", "ml": "പേൾ ബീഡ്സ് കീചെയിൻ"},
     "dims": {"en": "36mm round", "ml": "36mm വൃത്താകൃതി"},
     "details": {"en": "A round acrylic keychain with photos on both sides and a pearl beaded strap.",
                 "ml": "ഇരുവശത്തും ഫോട്ടോ ഉള്ള വൃത്താകൃതിയിലുള്ള അക്രിലിക് കീചെയിൻ. പേൾ ബീഡ്സ് സ്ട്രാപ്പോടെ."}},
    {"slug": "leather-acrylic-keychain", "photos": 4, "price": 129, "original": 199, "badge": "new",
     "name": {"en": "Leather Acrylic Keychain", "ml": "ലെതർ അക്രിലിക് കീചെയിൻ"},
     "dims": {"en": "36mm round", "ml": "36mm വൃത്താകൃതി"},
     "details": {"en": "A round acrylic keychain with photos on both sides and a leather strap.",
                 "ml": "ഇരുവശത്തും ഫോട്ടോ ഉള്ള വൃത്താകൃതിയിലുള്ള അക്രിലിക് കീചെയിൻ. ലെതർ സ്ട്രാപ്പോടെ."}},
]
# lowest offer price shown on cards
for p in PRODUCTS:
    if p.get("tiers"):
        p["from"] = min(t["price"] for t in p["tiers"] if t["price"])
        first = p["tiers"][0]
        p["card_price"], p["card_orig"] = first["price"], first.get("original", p["original"])
    else:
        p["card_price"], p["card_orig"] = p["price"], p["original"]

BADGES = {"bestseller": {"en": "Bestseller", "ml": "ഏറ്റവും വിറ്റത്"},
          "popular": {"en": "Popular", "ml": "ജനപ്രിയം"},
          "gift": {"en": "Gift Idea", "ml": "സമ്മാന ആശയം"},
          "new": {"en": "New", "ml": "പുതിയത്"}}

# ---------------------------------------------------------------- page text
T = {
  "navHome": ("Home", "ഹോം"), "navProducts": ("Products", "പ്രോഡക്ട്സ്"), "navAbout": ("About", "ഞങ്ങളെക്കുറിച്ച്"),
  "navContact": ("Contact", "ബന്ധപ്പെടുക"), "navShop": ("Shop Now", "ഇപ്പോൾ വാങ്ങൂ"),
  "pill": ("Custom photo fridge magnets, keychains & badges", "കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ്, കീചെയിൻ, ബാഡ്ജ്"),
  "heroA": ("Everyday fun,", "എല്ലാ ദിവസവും സന്തോഷം,"), "heroB": ("made easy.", "എളുപ്പത്തിൽ."),
  "heroP": ("Turn your favourite photos into fridge magnets, badges and keychains. Pick what you love and order directly on WhatsApp in seconds.",
            "നിങ്ങളുടെ ഇഷ്ട ഫോട്ടോകൾ ഫ്രിഡ്ജ് മാഗ്നറ്റും ബാഡ്ജും കീചെയിനും ആക്കാം. ഇഷ്ടമുള്ളത് തിരഞ്ഞെടുത്ത് വാട്സ്ആപ്പിൽ നേരിട്ട് ഓർഡർ ചെയ്യൂ."),
  "heroBtn1": ("Shop Products", "പ്രോഡക്ട്സ് കാണുക"), "heroBtn2": ("Learn More", "കൂടുതൽ അറിയുക"),
  "stat1": ("Photo gift products", "ഫോട്ടോ ഗിഫ്റ്റ് പ്രോഡക്ട്സ്"), "stat2": ("Quick replies", "വേഗത്തിലുള്ള മറുപടി"),
  "stat3": ("Delivery across India", "ഇന്ത്യയിലെവിടെയും ഡെലിവറി"),
  "prodEyebrow": ("Our Products", "ഞങ്ങളുടെ പ്രോഡക്ട്സ്"), "prodTitle": ("Customised photo gifts", "കസ്റ്റമൈസ്ഡ് ഫോട്ടോ ഗിഫ്റ്റുകൾ"),
  "prodSub": ("Every product is listed with its size and details. Tap Buy Now and your order goes straight to us on WhatsApp.",
              "ഓരോ പ്രോഡക്ടിനും സൈസും വിവരങ്ങളും ഉണ്ട്. ഓർഡർ ബട്ടൺ അമർത്തിയാൽ ഓർഡർ നേരിട്ട് വാട്സ്ആപ്പിൽ ഞങ്ങൾക്ക് കിട്ടും."),
  "howEyebrow": ("How it works", "എങ്ങനെ ഓർഡർ ചെയ്യാം"), "howTitle2": ("Order in 3 easy steps", "3 എളുപ്പ സ്റ്റെപ്പിൽ ഓർഡർ"),
  "h1t": ("Pick a product", "പ്രോഡക്ട് തിരഞ്ഞെടുക്കൂ"), "h1d": ("Choose the item and quantity you want.", "വേണ്ട സാധനവും എണ്ണവും തിരഞ്ഞെടുക്കൂ."),
  "h2t": ("Send photos on WhatsApp", "ഫോട്ടോ വാട്സ്ആപ്പിൽ അയക്കൂ"), "h2d": ("Tap Buy Now. Your order opens in WhatsApp. Send your photos in the same chat.", "ഓർഡർ ബട്ടൺ അമർത്തൂ. വാട്സ്ആപ്പ് തുറക്കും. അതേ ചാറ്റിൽ ഫോട്ടോകൾ അയക്കൂ."),
  "h3t": ("We make and deliver", "ഞങ്ങൾ ഉണ്ടാക്കി എത്തിക്കും"), "h3d": ("We prepare your order and send it to your address.", "ഓർഡർ തയ്യാറാക്കി നിങ്ങളുടെ വിലാസത്തിലേക്ക് അയക്കും."),
  "aboutEyebrow": ("About Us", "ഞങ്ങളെക്കുറിച്ച്"), "aboutTitle": ("Quality you can trust", "വിശ്വാസത്തോടെ വാങ്ങാം"),
  "aboutText": ("Clipit Store is a customised photo gifts shop. We turn your favourite photos into fridge magnets, button badges, keychains and acrylic photo magnets. Send us your photos on WhatsApp, and we will prepare and deliver your order.",
                "Clipit Store ഒരു കസ്റ്റമൈസ്ഡ് ഫോട്ടോ ഗിഫ്റ്റ് ഷോപ്പാണ്. നിങ്ങളുടെ ഇഷ്ട ഫോട്ടോകൾ ഫ്രിഡ്ജ് മാഗ്നറ്റുകൾ, ബട്ടൺ ബാഡ്ജുകൾ, കീചെയിനുകൾ, അക്രിലിക് ഫോട്ടോ മാഗ്നറ്റുകൾ ആക്കി മാറ്റുന്നു. ഫോട്ടോകൾ വാട്സ്ആപ്പിൽ അയക്കൂ, ഞങ്ങൾ ഓർഡർ തയ്യാറാക്കി എത്തിക്കും."),
  "f1t": ("Quality Checked", "ഗുണമേന്മ പരിശോധിച്ചത്"), "f1d": ("Every order is checked before it is sent.", "ഓരോ ഓർഡറും അയക്കുന്നതിന് മുമ്പ് പരിശോധിക്കുന്നു."),
  "f2t": ("Honest Pricing", "ന്യായമായ വില"), "f2d": ("Clear prices with no surprise charges.", "വ്യക്തമായ വില, അധിക ചാർജുകൾ ഇല്ല."),
  "f3t": ("Order on WhatsApp", "വാട്സ്ആപ്പിൽ ഓർഡർ"), "f3d": ("Talk to us directly and confirm your order in one chat.", "നേരിട്ട് സംസാരിച്ച് ഒരു ചാറ്റിൽ ഓർഡർ ഉറപ്പിക്കാം."),
  "faqEyebrow": ("FAQ", "പതിവ് ചോദ്യങ്ങൾ"), "faqTitle": ("Frequently Asked Questions", "പതിവായി ചോദിക്കുന്നവ"),
  "q1": ("How do I order custom photo fridge magnets online?", "കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് എങ്ങനെ ഓർഡർ ചെയ്യാം?"),
  "a1": ("Choose your magnet, tap Buy Now, and send your photos to us on WhatsApp at 7994016295. We will confirm your order there.",
         "പ്രോഡക്റ്റ് തിരഞ്ഞെടുത്ത് ഓർഡർ ബട്ടൺ അമർത്തി ഫോട്ടോകൾ 7994016295 എന്ന വാട്സ്ആപ്പ് നമ്പറിലേക്ക് അയക്കൂ. ഓർഡർ അവിടെ ഉറപ്പിക്കും."),
  "q2": ("What is the price of a custom photo fridge magnet?", "ഒരു കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റിന്റെ വില എത്രയാണ്?"),
  "a2": ("One custom photo fridge magnet costs ₹99. Prices for 2, 3, 4 and 5 pieces are shown on the product page.",
         "ഒരു കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റിന് ₹99 ആണ് വില. 2, 3, 4, 5 എണ്ണത്തിന്റെ വില പ്രോഡക്റ്റ് പേജിൽ കാണാം."),
  "q3": ("What material are photo fridge magnets made of?", "ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ് ഏത് മെറ്റീരിയലിലാണ്?"),
  "a3": ("Photo fridge magnets, button badges and round keychains are made of metal. Acrylic Polaroid magnets are acrylic, and the Magnet Photo Frame is wooden.",
         "ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ്, ബട്ടൺ ബാഡ്ജ്, റൗണ്ട് കീചെയിൻ എന്നിവ മെറ്റലാണ്. അക്രിലിക് പോളറോയ്ഡ് മാഗ്നറ്റ് അക്രിലിക്കും, മാഗ്നറ്റ് ഫോട്ടോ ഫ്രെയിം മരവുമാണ്."),
  "q4": ("Do you deliver custom photo magnets across India?", "ഇന്ത്യയിലെവിടെയും കസ്റ്റം ഫോട്ടോ മാഗ്നറ്റ് ഡെലിവറി ഉണ്ടോ?"),
  "a4": ("Yes, we deliver across India. For delivery charges and timing to your area, message us on WhatsApp.",
         "ഉണ്ട്, ഇന്ത്യയിലെവിടെയും എത്തിക്കും. നിങ്ങളുടെ സ്ഥലത്തേക്കുള്ള ഡെലിവറി ചാർജും സമയവും അറിയാൻ വാട്സ്ആപ്പിൽ മെസ്സേജ് ചെയ്യൂ."),
  "q5": ("Can I order bulk custom photo keychains or button badges?", "കസ്റ്റം ഫോട്ടോ കീചെയിനോ ബട്ടൺ ബാഡ്ജോ ബൾക്ക് ആയി ഓർഡർ ചെയ്യാമോ?"),
  "a5": ("Yes. Orders of 5 or more pieces are quoted separately. Message us on WhatsApp and we will give you a price.",
         "ഉവ്വ്. 5-ഓ അതിലധികമോ എണ്ണത്തിന്റെ ഓർഡറുകൾക്ക് പ്രത്യേക വില പറയും. വാട്സ്ആപ്പിൽ മെസ്സേജ് ചെയ്യൂ, വില അറിയിക്കാം."),
  "contactEyebrow": ("Contact Us", "ബന്ധപ്പെടുക"), "cTitle": ("Have a question?", "സംശയമുണ്ടോ?"),
  "cText": ("Message us on WhatsApp and we will help you choose the right product.", "വാട്സ്ആപ്പിൽ മെസ്സേജ് അയക്കൂ, ശരിയായ പ്രോഡക്ട് തിരഞ്ഞെടുക്കാൻ ഞങ്ങൾ സഹായിക്കാം."),
  "cPhoneLabel": ("Phone / WhatsApp", "ഫോൺ / വാട്സ്ആപ്പ്"), "cEmailLabel": ("Email", "ഇമെയിൽ"), "cInstaLabel": ("Instagram", "ഇൻസ്റ്റാഗ്രാം"),
  "cBtn": ("Chat on WhatsApp", "വാട്സ്ആപ്പിൽ ചാറ്റ് ചെയ്യൂ"),
  "buy": ("Buy Now", "ഇപ്പോൾ ഓർഡർ ചെയ്യൂ"), "view": ("View", "കാണുക"), "from": ("from", "മുതൽ"),
  "back": ("← Back to all products", "← എല്ലാ പ്രോഡക്റ്റുകളിലേക്കും മടങ്ങുക"),
  "size": ("Size:", "സൈസ്:"), "material": ("Material:", "മെറ്റീരിയൽ:"), "qty": ("Quantity", "എണ്ണം"),
  "howTitle": ("How to order", "ഓർഡർ ചെയ്യുന്നത് എങ്ങനെ"),
  "s1": ("Tap Buy Now. WhatsApp opens with your order details.", "ഓർഡർ ബട്ടൺ അമർത്തൂ. ഓർഡർ വിവരങ്ങളോടെ വാട്സ്ആപ്പ് തുറക്കും."),
  "s2": ("Send the message, then send your photos in the same chat.", "മെസ്സേജ് അയച്ച ശേഷം അതേ ചാറ്റിൽ ഫോട്ടോകൾ അയക്കൂ."),
  "s3": ("We confirm the order, make it and deliver it to you.", "ഞങ്ങൾ ഓർഡർ ഉറപ്പിച്ച്, ഉണ്ടാക്കി, നിങ്ങൾക്ക് എത്തിക്കും."),
  "share": ("Share:", "ഷെയർ ചെയ്യൂ:"), "copy": ("Copy link", "ലിങ്ക് കോപ്പി"), "related": ("You may also like", "ഇവയും ഇഷ്ടപ്പെട്ടേക്കാം"),
  "talk": ("Let's talk!", "സംസാരിക്കാം!"),
  "waFloat": ("Chat with us", "ചാറ്റ് ചെയ്യൂ"),
  "nfTitle": ("Page not found", "പേജ് കണ്ടെത്തിയില്ല"), "nfText": ("This page does not exist. See our products instead.", "ഈ പേജ് ഇല്ല. ഞങ്ങളുടെ പ്രോഡക്ട്സ് കാണൂ."),
  "langBtn": ("മലയാളം", "English"),
  # WhatsApp order message pieces
  "mHello": ("Hello Clipit Store, I want to order:", "ഹലോ Clipit Store, എനിക്ക് ഓർഡർ ചെയ്യണം:"),
  "mProduct": ("Product", "പ്രോഡക്ട്"), "mSize": ("Size", "സൈസ്"), "mQty": ("Quantity", "എണ്ണം"),
  "mTotal": ("Total", "ആകെ"), "mQuote": ("please quote", "വില അറിയിക്കൂ"), "mLink": ("Link", "ലിങ്ക്"),
  "mGeneral": ("Hello Clipit Store, I have a question.", "ഹലോ Clipit Store, എനിക്ക് ഒരു സംശയമുണ്ട്."),
}
T.update({
  "homeMetaTitle": ("Custom Photo Fridge Magnets & Keychains in Kerala", "ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ്, കീചെയിൻ, ബാഡ്ജ് കേരളത്തിൽ") if PLACE_NAMES else
                   ("Custom Photo Fridge Magnets, Keychains & Badges", "കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ്, കീചെയിൻ, ബാഡ്ജ്"),
  "homeMetaDesc": ("Custom photo fridge magnets from ₹99, photo keychains, button badges and photo frames. Order on WhatsApp. " + ("Based in Kerala, delivery across India." if PLACE_NAMES else "Delivery across India."),
                   "₹99 മുതൽ കസ്റ്റം ഫോട്ടോ ഫ്രിഡ്ജ് മാഗ്നറ്റ്, ഫോട്ടോ കീചെയിൻ, ബട്ടൺ ബാഡ്ജ്, ഫോട്ടോ ഫ്രെയിം. വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യൂ. " + ("കേരളത്തിലും ഇന്ത്യയിലെവിടെയും ഡെലിവറി." if PLACE_NAMES else "ഇന്ത്യയിലെവിടെയും ഡെലിവറി.")),
  "giftsMetaTitle": ("Photo Gift Ideas for Birthdays, Weddings and Events", "പിറന്നാളിനും കല്യാണത്തിനും ഫോട്ടോ ഗിഫ്റ്റ് ഐഡിയകൾ"),
  "giftsMetaDesc": ("Photo gift ideas from Clipit Store: birthday gifts under ₹500, couple gifts, wedding and baby return gifts, and custom badges for events.",
                    "Clipit Store-ന്റെ ഫോട്ടോ ഗിഫ്റ്റ് ഐഡിയകൾ: ₹500-ൽ താഴെ പിറന്നാൾ സമ്മാനം, കപ്പിൾ ഗിഫ്റ്റ്, കല്യാണ റിട്ടേൺ ഗിഫ്റ്റ്, പരിപാടികൾക്ക് ബാഡ്ജ്."),
  "bannerAlt": ("Custom photo gifts by Clipit Store, picture", "Clipit Store കസ്റ്റം ഫോട്ടോ ഗിഫ്റ്റ്, ചിത്രം"),
  "productFaq": ("Questions about this product", "ഈ പ്രോഡക്ടിനെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾ"),
  "productGuides": ("Gift ideas with this product", "ഈ പ്രോഡക്ട് വെച്ചുള്ള ഗിഫ്റ്റ് ഐഡിയകൾ"),
})
FAQ_RANGE = range(1, 6)
if PLACE_NAMES:
    T["q6"] = ("Where is Clipit Store located?", "Clipit Store എവിടെയാണ്?")
    T["a6"] = ("We are based in Kerala. Order on WhatsApp from anywhere and we deliver across Kerala and the rest of India.",
               "ഞങ്ങൾ കേരളത്തിലാണ്. എവിടെ നിന്നും വാട്സ്ആപ്പിൽ ഓർഡർ ചെയ്യാം, കേരളത്തിലും ഇന്ത്യയിലെവിടെയും എത്തിക്കും.")
    FAQ_RANGE = range(1, 7)
    T["aboutText"] = (T["aboutText"][0].replace("is a customised photo gifts shop.", "is a customised photo gifts shop in Kerala."),
                      T["aboutText"][1].replace("ഒരു കസ്റ്റമൈസ്ഡ്", "കേരളത്തിലുള്ള ഒരു കസ്റ്റമൈസ്ഡ്"))
for p in PRODUCTS:
    s = p["slug"]
    T[f"{s}.name"] = (p["name"]["en"], p["name"]["ml"])
    T[f"{s}.dims"] = (p["dims"]["en"], p["dims"]["ml"])
    T[f"{s}.details"] = (p["details"]["en"], p["details"]["ml"])
    if p.get("material"): T[f"{s}.material"] = (p["material"]["en"], p["material"]["ml"])
    if p.get("choice"): T[f"{s}.choice"] = (p["choice"]["en"], p["choice"]["ml"])
for k, v in BADGES.items():
    T[f"badge.{k}"] = (v["en"], v["ml"])

# ---------------------------------------------------------------- gift idea articles
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import ARTICLES
T.update({
  "navGifts": ("Gift Ideas", "ഗിഫ്റ്റ് ഐഡിയകൾ"),
  "giftsEyebrow": ("Gift Ideas", "ഗിഫ്റ്റ് ഐഡിയകൾ"),
  "giftsTitle": ("Photo gift ideas for every occasion", "എല്ലാ ആഘോഷങ്ങൾക്കും ഫോട്ടോ ഗിഫ്റ്റ് ഐഡിയകൾ"),
  "giftsSub": ("Not sure what to order? These guides help you pick the right photo gift for birthdays, weddings and events.",
               "എന്ത് ഓർഡർ ചെയ്യണം എന്ന് സംശയമുണ്ടോ? പിറന്നാളിനും കല്യാണത്തിനും പരിപാടികൾക്കും ചേരുന്ന ഫോട്ടോ ഗിഫ്റ്റ് തിരഞ്ഞെടുക്കാൻ ഇവ സഹായിക്കും."),
  "readMore": ("Read →", "വായിക്കൂ →"),
  "artProducts": ("Products in this guide", "ഈ ലേഖനത്തിലെ പ്രോഡക്ട്സ്"),
  "artCtaTitle": ("Have an idea? Tell us on WhatsApp", "ഐഡിയ ഉണ്ടോ? വാട്സ്ആപ്പിൽ പറയൂ"),
  "artCtaText": ("Send your photos and what you need. We will help you choose and give you the price.",
                 "ഫോട്ടോകളും എന്താണ് വേണ്ടതെന്നും അയക്കൂ. തിരഞ്ഞെടുക്കാനും വില അറിയാനും ഞങ്ങൾ സഹായിക്കാം."),
  "moreGuides": ("More gift ideas", "കൂടുതൽ ഗിഫ്റ്റ് ഐഡിയകൾ"),
  "allGuides": ("← All gift ideas", "← എല്ലാ ഗിഫ്റ്റ് ഐഡിയകളും"),
})
for a in ARTICLES:
    s = "a." + a["slug"]
    T[s + ".title"], T[s + ".desc"], T[s + ".intro"] = a["title"], a["desc"], a["intro"]
    for n, (h, para) in enumerate(a["sections"]):
        T[f"{s}.h{n}"], T[f"{s}.p{n}"] = h, para

from seo_content import PRODUCT_SEO

# ---------------------------------------------------------------- language
# Every page is written twice: English at /..., Malayalam at /ml/... Google indexes each on its own URL.
LANG = "en"
def L(x):
    """Pick the current language from a {"en","ml"} dict or an (English, Malayalam) pair."""
    return x[LANG] if isinstance(x, dict) else x[0 if LANG == "en" else 1]
def base(): return "/" if LANG == "en" else "/ml/"
def lurl(path): return SITE + ("" if LANG == "en" else "/ml") + path

def t(key, tag="span", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra}>{html.escape(L(T[key]))}</{tag}>'
def e(key): return html.escape(L(T[key]))

# ---------------------------------------------------------------- icons
ICON = {
  "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></svg>',
  "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8h3V4h-3c-2.2 0-4 1.8-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/></svg>',
  "x": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.8 3h3.1l-6.8 7.8 8 10.2h-6.3l-4.9-6.4L5.3 21H2.2l7.3-8.3L1.8 3h6.4l4.4 5.9L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z"/></svg>',
  "tg": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 11l18-7-3 16-6-4-3 3v-5l9-8-11 7z"/></svg>',
  "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
  "copy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>',
  "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
}

# ---------------------------------------------------------------- layout
# PageView on every page; Lead when someone taps a WhatsApp order/chat link to our number.
PIXEL_SNIPPET = """<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','PIXELID');fbq('track','PageView');
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href*="wa.me/WANUM"]');if(a&&window.fbq)fbq('track','Lead',{content_name:document.title});},true);
</script>
<noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id=PIXELID&ev=PageView&noscript=1"></noscript>
""".replace("WANUM", WHATSAPP)


def head(title, desc, path, image, root, extra_ld=None, alternates=True):
    url = lurl(path)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (extra_ld or []))
    verify = f'<meta name="google-site-verification" content="{GOOGLE_VERIFICATION}">\n' if GOOGLE_VERIFICATION else ""
    pixel = PIXEL_SNIPPET.replace("PIXELID", META_PIXEL_ID) if META_PIXEL_ID else ""
    alt = "".join(f'<link rel="alternate" hreflang="{hl}" href="{SITE}{pre}{path}">\n'
                  for hl, pre in (("en", ""), ("ml", "/ml"), ("x-default", ""))) if alternates else ""
    return f"""<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
{alt}{verify}<meta name="theme-color" content="#FFCC1A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Clipit Store">
<meta property="og:locale" content="{"en_IN" if LANG == "en" else "ml_IN"}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{root}assets/img/icon-32.png">
<link rel="apple-touch-icon" href="{root}assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fredoka:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/style.css">
{ld}{pixel}</head>
<body>
"""

def nav(root, home=False, path="/"):
    h = "" if home else base()
    return f"""<a class="skip" href="#main">Skip to content</a>
<nav class="nav">
  <div class="nav-inner">
    <a href="{h or '#home'}" class="logo"><img src="{root}assets/img/logo.webp" alt="Clipit Store" width="180" height="180"></a>
    <div class="nav-right">
      <div class="menu">
        <a href="{h}#home">{e('navHome')}</a>
        <a href="{h}#products">{e('navProducts')}</a>
        <a href="{base()}gift-ideas/">{e('navGifts')}</a>
        <a href="{h}#about">{e('navAbout')}</a>
        <a href="{h}#contact">{e('navContact')}</a>
      </div>
      <a href="{h}#products" class="nav-cta">{e('navShop')}</a>
      <a class="lang-btn" href="{("/ml" if LANG == "en" else "") + path}" hreflang="{"ml" if LANG == "en" else "en"}" lang="{"ml" if LANG == "en" else "en"}">{e('langBtn')}</a>
    </div>
  </div>
</nav>
"""

def footer(root):
    return f"""<footer>
  <nav class="foot-products" aria-label="{e('navProducts')}">{"".join(f'<a href="{base()}products/{p["slug"]}/">{html.escape(L(p["name"]))}</a>' for p in PRODUCTS)}</nav>
  <div class="foot-inner">
    <img src="{root}assets/img/logo.webp" alt="Clipit Store" width="96" height="96" loading="lazy">
    <div class="foot-links">
      <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>
      <a href="https://instagram.com/{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
      <a href="{base()}gift-ideas/">{e('navGifts')}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <div>© {date.today().year} Clipit Store · Kerala · clipitstore.in</div>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" data-wa-general aria-label="WhatsApp">{ICON['wa']}<span>{e('waFloat')}</span></a>
<script src="{root}assets/js/i18n.js"></script>
<script src="{root}assets/js/site.js"></script>
</body>
</html>
"""

def img(slug, n, root, alt, cls="", sm=False, eager=False, size=800):
    suf = "-sm" if sm else ""
    lz = "" if eager else ' loading="lazy"'
    w = 300 if sm else size
    return f'<img src="{root}assets/img/products/{slug}-{n}{suf}.webp" alt="{html.escape(alt)}" width="{w}" height="{w}"{lz} decoding="async"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>'

def price_html(price, orig, cls="price"):
    o = f'<s class="old-price">₹{orig}</s> ' if orig else ""
    return f'<div class="{cls}">{o}<span class="price-val">₹{price}</span></div>'

def card(p, root):
    s = p["slug"]
    link = f"{base()}products/{s}/"
    bcls = "badge bestseller" if p["badge"] == "bestseller" else "badge"
    return f"""<article class="card">
  <a class="card-img" href="{link}"><span class="{bcls}">{L(BADGES[p['badge']])}</span>{img(s, 1, root, PRODUCT_SEO[s]['alts'][0] if LANG == 'en' else L(p['name']), 'art-photo')}</a>
  <div class="card-body">
    <h3><a href="{link}">{html.escape(L(p['name']))}</a></h3>
    <div class="card-foot">
      {price_html(p['card_price'], p['card_orig'])}
      <a class="buy" href="{link}">{e('buy')}</a>
    </div>
  </div>
</article>"""

def gift_card(a, root):
    s = "a." + a["slug"]
    link = f"{base()}gift-ideas/{a['slug']}/"
    cs, cn = a["cover"]
    return f"""<article class="gift-card">
  <a class="gift-img" href="{link}">{img(cs, cn, root, L(a['title']), 'art-photo', sm=True)}</a>
  <div class="gift-body">
    <h3><a href="{link}">{html.escape(L(a['title']))}</a></h3>
    <p>{html.escape(L(a['desc']))}</p>
    <a class="gift-more" href="{link}">{e('readMore')}</a>
  </div>
</article>"""

def gifts_section(root, hid="gifts"):
    return f"""<section id="{hid}" class="gifts">
  <div class="wrap">
    {t('giftsEyebrow', cls='eyebrow')}
    {t('giftsTitle', 'h1' if hid == 'top' else 'h2', 'title')}
    {t('giftsSub', 'p', 'subtitle')}
    <div class="gift-grid">{''.join(gift_card(a, root) for a in ARTICLES)}</div>
  </div>
</section>
"""

def article_page(a):
    root = "/"
    s = "a." + a["slug"]
    path = f"/gift-ideas/{a['slug']}/"
    url = lurl(path)
    cs, cn = a["cover"]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": L(a["title"]), "description": L(a["desc"]),
           "image": f"{SITE}/assets/img/products/{cs}-1.jpg", "inLanguage": "en-IN" if LANG == "en" else "ml-IN",
           "author": {"@type": "Organization", "name": "Clipit Store"},
           "publisher": {"@type": "Organization", "name": "Clipit Store", "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/img/logo.png"}},
           "datePublished": a.get("date", "2026-12-02"), "mainEntityOfPage": url},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
           {"@type": "ListItem", "position": 1, "name": L(T["navHome"]), "item": lurl("/")},
           {"@type": "ListItem", "position": 2, "name": L(T["navGifts"]), "item": lurl("/gift-ideas/")},
           {"@type": "ListItem", "position": 3, "name": L(a["title"]), "item": url}]}]
    out = head(f"{L(a['title'])} | Clipit Store", L(a["desc"]), path, f"assets/img/products/{cs}-1.jpg", root, ld)
    out += nav(root, path=path)
    body = "".join(f'<h2>{html.escape(L(h))}</h2><p>{html.escape(L(pa))}</p>'
                   for n, (h, pa) in enumerate(a["sections"]))
    prods = [next(p for p in PRODUCTS if p["slug"] == ps) for ps in a["products"]]
    others = [x for x in ARTICLES if x is not a]
    out += f"""<main id="main" class="art-wrap">
  <a href="{base()}gift-ideas/" class="pp-back">{e('allGuides')}</a>
  <article class="art">
    <h1 class="pp-title">{html.escape(L(a['title']))}</h1>
    <p class="art-intro">{html.escape(L(a['intro']))}</p>
    <div class="art-cover">{img(cs, cn, root, L(a['title']), 'art-photo', eager=True)}</div>
    {body}
  </article>
  <h2 class="rel-title">{e('artProducts')}</h2>
  <div class="grid art-products">{''.join(card(p, root) for p in prods)}</div>
  <div class="art-cta">
    <h2>{e('artCtaTitle')}</h2>
    <p>{e('artCtaText')}</p>
    <a href="https://wa.me/{WHATSAPP}" data-wa-general class="btn btn-primary contact-wa" target="_blank" rel="noopener">{ICON['wa']}<span>{e('cBtn')}</span></a>
  </div>
  <h2 class="rel-title">{e('moreGuides')}</h2>
  <div class="gift-grid">{''.join(gift_card(x, root) for x in others)}</div>
</main>
"""
    return out + footer(root)

def gifts_index():
    root = "/"
    out = head(L(T["giftsMetaTitle"]) + " | Clipit Store",
               L(T["giftsMetaDesc"]),
               "/gift-ideas/", "assets/img/products/custom-photo-fridge-magnet-1.jpg", root)
    out += nav(root, path="/gift-ideas/")
    out += '<main id="main">' + gifts_section(root, "top") + "</main>\n"
    return out + footer(root)

# ---------------------------------------------------------------- pages
def home():
    root = "/"
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": L(T[f"q{i}"]), "acceptedAnswer": {"@type": "Answer", "text": L(T[f"a{i}"])}} for i in FAQ_RANGE]}
    store_ld = {"@context": "https://schema.org", "@type": "Store", "@id": SITE + "/#store", "name": "Clipit Store", "url": SITE + "/",
                "logo": f"{SITE}/assets/img/logo.png", "image": f"{SITE}/assets/img/products/custom-photo-fridge-magnet-1.jpg",
                "telephone": "+917994016295", "email": EMAIL, "priceRange": "₹79 - ₹699",
                "address": {"@type": "PostalAddress", "addressRegion": "Kerala", "addressCountry": "IN"},
                "areaServed": [{"@type": "State", "name": "Kerala"}, {"@type": "Country", "name": "India"}], "sameAs": [f"https://instagram.com/{INSTAGRAM}"]}
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Clipit Store", "alternateName": ["Clipit", "clipitstore.in"], "url": SITE + "/"}
    out = head(L(T["homeMetaTitle"]) + " | Clipit Store",
               L(T["homeMetaDesc"]),
               "/", "assets/img/products/custom-photo-fridge-magnet-1.jpg", root, [site_ld, store_ld, faq_ld])
    out += nav(root, home=True)
    banner = "".join(f'<img src="/assets/img/products/banner-{n}.webp" alt="{html.escape(L(T['bannerAlt']))} {n}" class="stack-card" width="800" height="800"{" fetchpriority=" + chr(34) + "high" + chr(34) if n == 1 else ""}>' for n in (1, 2, 3))
    faqs = "".join(f'<details class="faq-item"><summary>{e(f"q{i}")}</summary><p>{e(f"a{i}")}</p></details>' for i in FAQ_RANGE)
    out += f"""<main id="main">
<header class="hero" id="home">
  <div class="hero-inner">
    <div>
      <h1>{t('pill', cls='pill')} {t('heroA')} {t('heroB', cls='hl')}</h1>
      {t('heroP', 'p')}
      <div class="btn-row">
        <a href="#products" class="btn btn-primary">{e('heroBtn1')}</a>
        <a href="#how" class="btn btn-ghost">{e('heroBtn2')}</a>
      </div>
      <div class="stats">
        <div><strong>{len(PRODUCTS)}</strong>{t('stat1')}</div>
        <div><strong>24h</strong>{t('stat2')}</div>
        <div><strong>🇮🇳</strong>{t('stat3')}</div>
      </div>
    </div>
    <div class="hero-card"><div class="stack" id="stack">{banner}</div></div>
  </div>
</header>

<section id="products">
  <div class="wrap">
    {t('prodEyebrow', cls='eyebrow')}
    {t('prodTitle', 'h2', 'title')}
    {t('prodSub', 'p', 'subtitle')}
    <div class="grid">
{''.join(card(p, root) for p in PRODUCTS)}
    </div>
  </div>
</section>

{gifts_section(root)}
<section id="how" class="how">
  <div class="wrap">
    {t('howEyebrow', cls='eyebrow')}
    {t('howTitle2', 'h2', 'title')}
    <div class="features">
      <div class="feature"><div class="feature-icon">1</div>{t('h1t', 'h3')}{t('h1d', 'p')}</div>
      <div class="feature"><div class="feature-icon">2</div>{t('h2t', 'h3')}{t('h2d', 'p')}</div>
      <div class="feature"><div class="feature-icon">3</div>{t('h3t', 'h3')}{t('h3d', 'p')}</div>
    </div>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    {t('faqEyebrow', cls='eyebrow')}
    {t('faqTitle', 'h2', 'title')}
    <div class="faq-list">{faqs}</div>
  </div>
</section>

<section id="about" class="about">
  <div class="wrap">
    {t('aboutEyebrow', cls='eyebrow')}
    {t('aboutTitle', 'h2', 'title')}
    {t('aboutText', 'p', 'subtitle')}
    <div class="features">
      <div class="feature"><div class="feature-icon">✓</div>{t('f1t', 'h3')}{t('f1d', 'p')}</div>
      <div class="feature"><div class="feature-icon">₹</div>{t('f2t', 'h3')}{t('f2d', 'p')}</div>
      <div class="feature"><div class="feature-icon">{ICON['wa']}</div>{t('f3t', 'h3')}{t('f3d', 'p')}</div>
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    {t('contactEyebrow', cls='eyebrow')}
    {t('cTitle', 'h2', 'title')}
    {t('cText', 'p', 'subtitle')}
    <div class="contact-grid">
      <div class="contact-item"><div class="ci-label">{e('cPhoneLabel')}</div><a href="tel:+{WHATSAPP}" class="ci-value">{PHONE_DISPLAY}</a></div>
      <div class="contact-item"><div class="ci-label">{e('cEmailLabel')}</div><a href="mailto:{EMAIL}" class="ci-value">{EMAIL}</a></div>
      <div class="contact-item"><div class="ci-label">{e('cInstaLabel')}</div><a href="https://instagram.com/{INSTAGRAM}" target="_blank" rel="noopener" class="ci-value">@{INSTAGRAM}</a></div>
    </div>
    <a href="https://wa.me/{WHATSAPP}" data-wa-general class="btn btn-primary contact-wa" target="_blank" rel="noopener">{ICON['wa']}<span>{e('cBtn')}</span></a>
  </div>
</section>
</main>
"""
    out += footer(root)
    return out

def product_page(i, p):
    root = "/"
    s = p["slug"]
    path = f"/products/{s}/"
    url = lurl(path)
    name = L(p["name"])
    seo = PRODUCT_SEO[s]
    alts = seo["alts"] if LANG == "en" else [f"{name} – ചിത്രം {n}" for n in range(1, p["photos"] + 1)]
    desc = L(seo["desc"])
    # Google shop listings need one price per product: the price for 1 piece. The frame has 2 sizes, so it gets a price range.
    offers = {"@type": "Offer", "priceCurrency": "INR", "price": str(p["card_price"]), "availability": "https://schema.org/InStock",
              "itemCondition": "https://schema.org/NewCondition", "url": url, "seller": {"@id": SITE + "/#store"}}
    if p.get("choice"):
        prices = [x["price"] for x in p["tiers"] if x["price"]]
        offers = {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": str(min(prices)), "highPrice": str(max(prices)),
                  "offerCount": str(len(prices)), "availability": "https://schema.org/InStock", "url": url}
    prod_ld = {"@context": "https://schema.org", "@type": "Product", "name": name, "description": L(p["details"]),
               "image": [f"{SITE}/assets/img/products/{s}-{n}.webp" for n in range(1, p["photos"] + 1)],
               "sku": s, "category": "Photo gifts", "brand": {"@type": "Brand", "name": "Clipit Store"}, "offers": offers}
    if p.get("material"): prod_ld["material"] = L(p["material"])
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": L(T["navHome"]), "item": lurl("/")},
        {"@type": "ListItem", "position": 2, "name": name, "item": url}]}
    out = head(f"{L(seo['title'])} | Clipit Store", desc, path, f"assets/img/products/{s}-1.jpg", root, [prod_ld, crumbs])
    out += nav(root, path=path)
    thumbs = "".join(f'<button type="button" class="pp-thumb{" active" if n == 1 else ""}" data-src="{root}assets/img/products/{s}-{n}.webp" aria-label="Photo {n}">{img(s, n, root, alts[n - 1], sm=True)}</button>'
                     for n in range(1, p["photos"] + 1))
    hast = bool(p.get("tiers"))
    if hast:
        lbl = f"{s}.choice" if p.get("choice") else "qty"
        opts = "".join(f'<option value="{x["v"]}">{html.escape(L(x["label"]))}</option>' for x in p["tiers"])
        qty = f'<div class="qty"><label for="qty-sel">{e(lbl)}</label><select id="qty-sel" class="qty-sel">{opts}</select></div>'
    else:
        qty = ""
    mat = f'<div class="dims"><span>{e("material")}</span> <span>{L(p["material"])}</span></div>' if p.get("material") else ""
    bcls = "badge pp-badge bestseller" if p["badge"] == "bestseller" else "badge pp-badge"
    data = {"name": name, "dims": L(p["dims"]), "url": url, "price": p["price"], "original": p["original"], "tiers": p.get("tiers")}
    enc = lambda x: __import__("urllib.parse", fromlist=["quote"]).quote(x, safe="")
    shares = [("wa", "#25D366", "#fff", "WhatsApp", f"https://wa.me/?text={enc(name + ' ' + url)}"),
              ("fb", "#1877F2", "#fff", "Facebook", f"https://www.facebook.com/sharer/sharer.php?u={enc(url)}"),
              ("x", "#111", "#fff", "X", f"https://twitter.com/intent/tweet?text={enc(name)}&url={enc(url)}"),
              ("tg", "#229ED9", "#fff", "Telegram", f"https://t.me/share/url?url={enc(url)}&text={enc(name)}"),
              ("mail", "#FFCC1A", "#0B1268", "Email", f"mailto:?subject={enc(name)}&body={enc(name + ' ' + url)}")]
    share_html = "".join(f'<a class="share-link" style="background:{c};color:{tc}" href="{h}" target="_blank" rel="noopener" aria-label="{l}">{ICON[k]}</a>' for k, c, tc, l, h in shares)
    related = [q for q in PRODUCTS if q is not p][:4] if False else [PRODUCTS[(i + k) % len(PRODUCTS)] for k in range(1, 5)]
    rel = "".join(f'<a class="rel-card" href="{base()}products/{q["slug"]}/"><div class="rel-img">{img(q["slug"], 1, root, L(q["name"]), sm=True)}</div><div class="rel-name" >{html.escape(L(q["name"]))}</div><div class="rel-price">₹{q["card_price"]}</div></a>' for q in related)
    more = "".join(f"<h2>{html.escape(L(h))}</h2><p>{html.escape(L(b))}</p>" for h, b in seo["sections"])
    faqs = "".join(f'<details class="faq-item"><summary>{html.escape(L(q))}</summary><p>{html.escape(L(a))}</p></details>' for q, a in seo["faq"])
    guides = "".join(gift_card(a, root) for a in [a for a in ARTICLES if s in a["products"]][:3])
    out += f"""<main id="main" class="pp-wrap">
  <a href="{base()}#products" class="pp-back">{e('back')}</a>
  <div class="pp-grid">
    <div class="pp-img">
      {img(s, 1, root, alts[0], 'pp-photo', eager=True).replace('<img ', '<img id="pp-main-img" fetchpriority="high" ', 1)}
      <div class="pp-thumbs">{thumbs}</div>
    </div>
    <div class="pp-info">
      <span class="{bcls}">{L(BADGES[p['badge']])}</span>
      <h1 class="pp-title">{html.escape(name)}</h1>
      <div class="dims"><span>{e('size')}</span> <span id="pp-dims">{html.escape(L(p['dims']))}</span></div>
      {mat}
      <p class="pp-desc">{html.escape(L(p['details']))}</p>
      {qty}
      {price_html(p['card_price'], p['card_orig'], 'pp-price')}
      <a class="btn btn-primary pp-buy" id="pp-buy" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ICON['wa']}<span>{e('buy')}</span></a>
      <h2 class="pp-h">{e('howTitle')}</h2>
      <ol class="steps"><li>{e('s1')}</li><li>{e('s2')}</li><li>{e('s3')}</li></ol>
      <div class="share-row"><span class="share-label">{e('share')}</span>{share_html}<button type="button" class="share-btn" id="copy-btn" aria-label="{e('copy')}">{ICON['copy']}</button></div>
    </div>
  </div>
  <section class="pp-more">
    {more}
    <h2>{e('productFaq')}</h2>
    <div class="faq-list">{faqs}</div>
  </section>
  <h2 class="rel-title">{e('productGuides')}</h2>
  <div class="gift-grid">{guides}</div>
  <h2 class="rel-title">{e('related')}</h2>
  <div class="rel-grid">{rel}</div>
</main>
<script>window.PRODUCT = {json.dumps(data, ensure_ascii=False)};</script>
"""
    out += footer(root)
    return out

def not_found():
    # 404 is served at any depth, so use absolute paths here
    out = head("Page not found | Clipit Store", "This page does not exist.", "/404.html", "assets/img/products/custom-photo-fridge-magnet-1.jpg", "/", alternates=False)
    out = out.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')
    out += nav("/")
    out += f"""<main id="main" class="nf"><h1 class="title">{e('nfTitle')}</h1><p class="subtitle">{e('nfText')}</p><a class="btn btn-primary pp-buy" href="/#products">{e('navShop')}</a></main>
"""
    return out + footer("/")

# ---------------------------------------------------------------- write
def w(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

PATHS = ["/"] + [f"/products/{p['slug']}/" for p in PRODUCTS] + ["/gift-ideas/"] + [f"/gift-ideas/{a['slug']}/" for a in ARTICLES]
for LANG in ("ml", "en"):
    pre = "" if LANG == "en" else "ml/"
    w(pre + "index.html", home())
    for i, p in enumerate(PRODUCTS):
        w(f"{pre}products/{p['slug']}/index.html", product_page(i, p))
    w(pre + "gift-ideas/index.html", gifts_index())
    for a in ARTICLES:
        w(f"{pre}gift-ideas/{a['slug']}/index.html", article_page(a))
w("404.html", not_found())  # English, LANG is "en" here
w("CNAME", "clipitstore.in\n")
w(".nojekyll", "")
w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

def sitemap_entry(pre, path):
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{x}{path}"/>' for hl, x in (("en", ""), ("ml", "/ml"), ("x-default", "")))
    pics = "".join(f"<image:image><image:loc>{SITE}/assets/img/products/{p['slug']}-{n}.webp</image:loc></image:image>"
                   for p in PRODUCTS if path == f"/products/{p['slug']}/" for n in range(1, p["photos"] + 1))
    return f"  <url><loc>{SITE}{pre}{path}</loc><lastmod>{LASTMOD}</lastmod>{alts}{pics}</url>\n"
# Change this date only when page content really changes; Google ignores dates that move for no reason.
LASTMOD = "2026-12-25"
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' +
  "".join(sitemap_entry(pre, path) for pre in ("", "/ml") for path in PATHS) + "</urlset>\n")
# Only the texts the browser needs: the WhatsApp order message and "Let's talk!"
JS_KEYS = [k for k in T if k in ("talk", "mHello", "mProduct", "mSize", "mQty", "mTotal", "mQuote", "mLink", "mGeneral")]
i18n = {"en": {k: T[k][0] for k in JS_KEYS}, "ml": {k: T[k][1] for k in JS_KEYS}, "wa": WHATSAPP}
w("assets/js/i18n.js", "// Generated by build.py. Edit the text in build.py, not here.\nwindow.I18N = " + json.dumps(i18n, ensure_ascii=False, indent=0) + ";\n")
print("built", len(PATHS) * 2 + 1, "pages into", OUT)
