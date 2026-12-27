"""Builds the Godawari Enterprises test website into ../docs.
Run: python3 build.py   (then open docs/index.html)
Every page carries a 'Test version' bar and noindex. Forms send nothing."""
import os, html, shutil
from icons import ic
from data import (PHONE_SHOW, GSTIN, ADDRESS, FAMILIES, MATERIALS, USES, ADDON_SETS, PRODUCTS,
                  INDUSTRIES, FAQS, FACTS, SERVICES, SERVICE_INTRO_MR, WHY, GUIDES, GUIDE_LISTS)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "docs")
E = html.escape


def L(en, hi=None, mr=None):
    """Text in three languages; the toggle shows one. Without hi/mr the English shows in all."""
    if isinstance(en, tuple):
        en, hi, mr = en
    if not hi:
        return en
    return f'<span class="lang-en">{en}</span><span class="lang-hi" lang="hi">{hi}</span><span class="lang-mr" lang="mr">{mr}</span>'


def ph(en, hi, mr):
    """Placeholder in three languages (the script swaps it)."""
    return f'placeholder="{E(en)}" data-ph-en="{E(en)}" data-ph-hi="{E(hi)}" data-ph-mr="{E(mr)}"'


def tbc(t="to confirm"):
    return f'<span class="tbc">{t}</span>'


def art(name, alt="", w=480, h=320, lazy=True):
    return f'<img src="img/{name}.svg" alt="{E(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'


P = {p["slug"]: p for p in PRODUCTS}
S = {s["k"]: s for s in SERVICES}
SURL = lambda k: f"service-{k}.html"
F2S = {f: s["k"] for s in SERVICES for f in s["fams"]}
SVC = ("Services", "सेवाएँ", "सेवा")
IND_SVC = {"construction": ["portable-offices", "labour-accommodation", "steel-fabrication", "peb"], "factories": ["peb", "industrial-sheds", "steel-fabrication", "security-utility"],
           "highways": ["security-utility", "portable-offices", "labour-accommodation"], "banks": ["container-structures", "security-utility"],
           "events": ["security-utility", "modular"], "retail": ["container-structures", "industrial-sheds", "modular"]}
PURL = lambda s: f"product-{s}.html"
FAMNAME = lambda k: L(FAMILIES[k][0])

# ---------------------------------------------------------------- shared parts
NAV = [("services.html", ("Services", "सेवाएँ", "सेवा")), ("products.html", ("Products", "प्रोडक्ट", "प्रॉडक्ट")), ("industries.html", ("Industries", "उद्योग", "उद्योग")),
       ("projects.html", ("Projects", "प्रोजेक्ट", "प्रोजेक्ट")), ("about.html", ("About", "हमारे बारे में", "आमच्याबद्दल")),
       ("contact.html", ("Contact", "संपर्क", "संपर्क"))]
TENDERS = ("Tenders", "टेंडर", "टेंडर")
GUIDE_T = ("Buyer guides", "ख़रीदार गाइड", "खरेदीदार मार्गदर्शक")
CART = ("Enquiry list", "पूछताछ सूची", "चौकशी यादी")
ADD = ("Add to enquiry", "सूची में जोड़ें", "यादीत जोडा")
QUOTE = ("Get a quote", "कोटेशन पाएँ", "कोटेशन मिळवा")
WA = ("WhatsApp", "WhatsApp", "WhatsApp")


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Test version of a redesigned website for Godawari Enterprises, a Nagpur maker of portable cabins, toilets, security cabins and container offices. Visitors browse and filter products, pick size, material and add-ons, and send a quote request or WhatsApp message. Teal and orange design with drawn cabin pictures, in English, Hindi and Marathi.">
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0B5563">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="img/mark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800&amp;family=Inter:wght@400;500;600;700&amp;family=Mukta:wght@500;700&amp;display=swap">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800&amp;family=Inter:wght@400;500;600;700&amp;family=Mukta:wght@500;700&amp;display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800&amp;family=Inter:wght@400;500;600;700&amp;family=Mukta:wght@500;700&amp;display=swap" rel="stylesheet"></noscript>
<link rel="stylesheet" href="site.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"LocalBusiness","name":"Godawari Enterprises","description":"Maker of PEB structures, industrial sheds, portable cabins, modular buildings and structural steel works","address":{{"@type":"PostalAddress","streetAddress":"Plot No. 39, Ganga Nagar, Tarodi Road, Kharabi","addressLocality":"Kamptee, Nagpur","postalCode":"441001","addressRegion":"Maharashtra","addressCountry":"IN"}}}}</script>
<script>try{{var n=localStorage.getItem('gw-night');n=n?JSON.parse(n):(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches);if(n)document.documentElement.dataset.night='1'}}catch(e){{}}</script>
</head>
'''


def testbar():
    return f'''<div class="testbar" role="note"><div class="wrap"><span class="tv">{L("Test version", "टेस्ट वर्शन", "टेस्ट व्हर्जन")}</span>
<span class="txs">{L("Draft for review. Forms send nothing.", "समीक्षा के लिए ड्राफ़्ट। फ़ॉर्म कुछ नहीं भेजते।", "पुनरावलोकनासाठी ड्राफ्ट. फॉर्म काहीही पाठवत नाहीत.")}</span><span class="tx">{L("A draft for review, not the live site. Forms send nothing. Orange tags mark facts still to confirm.", "समीक्षा के लिए ड्राफ़्ट, असली साइट नहीं। फ़ॉर्म कुछ नहीं भेजते। नारंगी टैग वाली बातें अभी पक्की होनी हैं।", "पुनरावलोकनासाठी ड्राफ्ट, खरी साइट नाही. फॉर्म काहीही पाठवत नाहीत. नारंगी टॅगच्या गोष्टी अजून नक्की व्हायच्या आहेत.")}</span>
<button type="button" class="facts-btn" data-open="facts-dlg">{L("Facts to confirm", "पक्की बातें", "नक्की गोष्टी")} ({len(FACTS)})</button></div></div>
'''


def header(active):
    sub = "".join(f'<a href="{SURL(s["k"])}"><img src="img/{s["art"]}.svg" alt="" width="72" height="48" loading="lazy"><span>{L(s["name"])}</span></a>' for s in SERVICES)
    nav = ""
    for h, t in NAV:
        cur = (h == active or (h == "services.html" and active.startswith("service-")))
        a = f'<a href="{h}"{" aria-current=page class=on" if cur else ""}>{L(t)}</a>'
        if h == "services.html":
            a = f'<div class="dd">{a}<div class="dd-menu" role="group" aria-label="Services">{sub}<a class="dd-all" href="services.html">{L("All services", "सभी सेवाएँ", "सर्व सेवा")} →</a></div></div>'
        nav += a
    navm = "".join(f'<a href="{h}"{" aria-current=page class=on" if h == active else ""}>{L(t)}</a>' for h, t in NAV)
    subm = "".join(f'<a class="sub" href="{SURL(s["k"])}">{L(s["name"])}</a>' for s in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a>
{testbar()}<div class="util"><div class="wrap">
<span class="hide-s">{ic("pin", ' class="i16"')} Kamptee, Nagpur</span>
<span class="hide-s">{ic("clock", ' class="i16"')} Mon to Sat, 9 am to 7 pm {tbc()}</span>
<span class="sp"></span>
<button type="button" class="night" id="night" aria-pressed="false" aria-label="Night mode">{ic("moon", ' class="i16 mo"')}{ic("sun", ' class="i16 su"')}<span class="nl">{L("Night", "रात", "रात्र")}</span></button>
<div class="langs" role="radiogroup" aria-label="Language / भाषा">
<label class="on"><input class="sr" type="radio" name="lang" value="en" id="lang-en" checked>English</label>
<label lang="hi"><input class="sr" type="radio" name="lang" value="hi" id="lang-hi">हिंदी</label>
<label lang="mr"><input class="sr" type="radio" name="lang" value="mr" id="lang-mr">मराठी</label></div>
</div></div>
<header class="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="Godawari Enterprises home"><img src="img/mark.svg" alt="" width="44" height="44"><span><b>Godawari</b><small>{L("Portable cabins and containers", "पोर्टेबल केबिन और कंटेनर", "पोर्टेबल केबिन आणि कंटेनर")}</small></span></a>
<nav class="main" aria-label="Main">{nav}</nav>
<div class="hdr-cta"><button type="button" class="btn btn-wa" data-wa="General enquiry">{ic("wa")}{L(WA)}</button><a class="btn btn-o" href="quote.html">{ic("quote")}{L(QUOTE)}</a></div>
<button type="button" class="cart-btn" data-open-cart aria-label="Enquiry list" aria-controls="cart">{ic("bag")}<span class="cart-n" data-cart-n>0</span><span class="cart-l">{L(CART)}</span></button>
<button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{ic("menu", ' class="i28"')}</button>
</div></header>
<div class="drawer" id="drawer" hidden><div class="drawer-in" role="dialog" aria-modal="true" aria-label="Menu">
<div class="drawer-top"><span class="logo"><img src="img/mark.svg" alt="" width="38" height="38"><b>Godawari</b></span><button type="button" class="x" data-close-drawer aria-label="Close menu">×</button></div>
<nav aria-label="Menu"><a href="index.html">{L("Home", "होम", "होम")}</a>{navm.replace('<a href="products.html"', subm + '<a href="products.html"', 1)}<a href="tenders.html">{L(TENDERS)}</a><a href="guides.html">{L(GUIDE_T)}</a><a href="faq.html">{L("Questions", "सवाल", "प्रश्न")}</a></nav>
<div class="drawer-cta"><a class="btn btn-o" href="quote.html">{ic("quote")}{L(QUOTE)}</a><button type="button" class="btn btn-wa" data-wa="General enquiry">{ic("wa")}{L(WA)}</button><button type="button" class="btn btn-g" data-call>{ic("phone")}{L("Call", "कॉल करें", "कॉल करा")} {PHONE_SHOW}</button></div>
</div></div>
'''


def footer():
    fams = "".join(f'<li><a href="products.html#{k}">{L(v[0])}</a></li>' for k, v in FAMILIES.items())
    facts = "".join(f"<li>{E(f)}</li>" for f in FACTS)
    return f'''<footer><div class="wrap"><div class="cols">
<div class="about"><a class="logo" href="index.html"><img src="img/mark.svg" alt="" width="44" height="44" loading="lazy"><span><b>Godawari Enterprises</b><small>{L("Portable cabins and containers", "पोर्टेबल केबिन और कंटेनर", "पोर्टेबल केबिन आणि कंटेनर")}</small></span></a>
<p>{ADDRESS}</p>
<p>{L("Call and WhatsApp", "कॉल और WhatsApp", "कॉल आणि WhatsApp")}: {PHONE_SHOW} {tbc()}</p><p class="logo-note">{L("Concept logo for review. Godawari's own logo replaces it.", "समीक्षा के लिए कॉन्सेप्ट लोगो। Godawari का असली लोगो इसकी जगह आएगा।", "पुनरावलोकनासाठी कॉन्सेप्ट लोगो. Godawari चा खरा लोगो याच्या जागी येईल.")}</p></div>
<div><h4>{L(SVC)}</h4><ul>{"".join(f'<li><a href="{SURL(s["k"])}">{L(s["name"])}</a></li>' for s in SERVICES)}</ul></div>
<div><h4>{L(NAV[1][1])}</h4><ul>{fams}</ul></div>
<div><h4>{L("Company", "कंपनी", "कंपनी")}</h4><ul><li><a href="about.html">{L("About and factory", "हमारे बारे में और फ़ैक्ट्री", "आमच्याबद्दल आणि फॅक्टरी")}</a></li><li><a href="industries.html">{L(NAV[2][1])}</a></li><li><a href="projects.html">{L(NAV[3][1])}</a></li><li><a href="tenders.html">{L("Tenders and government", "टेंडर और सरकारी सप्लाई", "टेंडर आणि सरकारी पुरवठा")}</a></li><li><a href="guides.html">{L(GUIDE_T)}</a></li><li><a href="faq.html">{L("Questions", "सवाल", "प्रश्न")}</a></li></ul></div>
<div><h4>{L("Get a price", "कीमत पाएँ", "किंमत मिळवा")}</h4><ul><li><a href="quote.html">{L("Quote form", "कोटेशन फ़ॉर्म", "कोटेशन फॉर्म")}</a></li><li><button type="button" class="linkbtn" data-wa="General enquiry">WhatsApp</button></li><li><a href="quote.html#visit">{L("Visit the factory", "फ़ैक्ट्री देखें", "फॅक्टरी पाहा")}</a></li><li><a href="contact.html">{L(NAV[5][1])}</a></li></ul></div></div>
<div class="legal"><span>© Godawari Enterprises · GSTIN {GSTIN}</span><span>{L("Test version · not indexed by search engines · forms send nothing", "टेस्ट वर्शन · सर्च इंजन में नहीं · फ़ॉर्म कुछ नहीं भेजते", "टेस्ट व्हर्जन · सर्च इंजिनमध्ये नाही · फॉर्म काहीही पाठवत नाहीत")}</span></div>
</div></footer>
<div class="chat" id="chat" hidden role="dialog" aria-labelledby="chat-h"><div class="chat-top"><img src="img/mark.svg" alt="" width="36" height="36"><div><b id="chat-h">Godawari sales</b><span>{L("Usually replies on WhatsApp", "आमतौर पर WhatsApp पर जवाब", "सहसा WhatsApp वर उत्तर")} {tbc("reply time")}</span></div><button type="button" class="x" id="chat-x" aria-label="Close chat">×</button></div>
<div class="chat-body"><p class="bubble">{L("Namaste! What would you like a price for?", "नमस्ते! आपको किसकी कीमत चाहिए?", "नमस्कार! तुम्हाला कशाची किंमत हवी आहे?")}</p>
<div class="chat-opts">{"".join(f'<button type="button" class="chip dark" data-wa="{E(s["name"][0])}">{L(s["name"])}</button>' for s in SERVICES)}<button type="button" class="chip dark" data-wa="Factory visit">{L("Visit the factory", "फ़ैक्ट्री देखें", "फॅक्टरी पाहा")}</button></div></div></div>
<button type="button" class="wa-float" id="chat-open" aria-label="Chat on WhatsApp" aria-controls="chat" aria-expanded="false">{ic("wa")}</button>
<button type="button" class="totop" id="totop" aria-label="Back to top" hidden>↑</button>
<nav class="mbar" aria-label="Quick contact"><button type="button" class="btn btn-g" data-call>{ic("phone")}{L("Call", "कॉल", "कॉल")}</button><button type="button" class="btn btn-wa" data-wa="General enquiry">{ic("wa")}WhatsApp</button><a class="btn btn-o" href="quote.html">{ic("quote")}{L("Quote", "कोटेशन", "कोटेशन")}</a></nav>

<div class="cart" id="cart" hidden><div class="cart-in" role="dialog" aria-modal="true" aria-labelledby="cart-h">
<div class="cart-top"><h2 id="cart-h">{ic("bag")}{L(CART)} <span class="cart-c" data-cart-n>0</span></h2><button type="button" class="x" data-close-cart aria-label="Close enquiry list">×</button></div>
<p class="cart-sub">{L("Collect the cabins you need, then ask for one quote for all of them.", "जो केबिन चाहिए उन्हें जोड़ें, फिर सबके लिए एक कोटेशन माँगें।", "हवे ते केबिन जोडा, मग सगळ्यांसाठी एक कोटेशन मागवा.")}</p>
<ul class="cart-list" id="cart-list"></ul>
<div class="cart-empty" id="cart-empty">{art("security-cabin", "", 240, 160)}<p>{L("Your enquiry list is empty.", "आपकी सूची खाली है।", "तुमची यादी रिकामी आहे.")}</p><a class="btn btn-t" href="products.html">{L("Browse products", "प्रोडक्ट देखें", "प्रॉडक्ट पाहा")}</a></div>
<div class="cart-foot" id="cart-foot"><div class="cart-tot"><span>{L("Price", "कीमत", "किंमत")}</span><span>{L("Sent with the drawing", "ड्रॉइंग के साथ", "ड्रॉइंगसह")} {tbc()}</span></div>
<a class="btn btn-o" href="quote.html" id="cart-quote">{ic("quote")}{L("Get one quote for all", "सबका एक कोटेशन", "सगळ्यांचे एक कोटेशन")}</a><button type="button" class="btn btn-wa" data-wa="Enquiry list" data-from="cart">{ic("wa")}{L("Send list on WhatsApp", "सूची WhatsApp पर भेजें", "यादी WhatsApp वर पाठवा")}</button>
<button type="button" class="linkbtn" id="cart-clear">{L("Empty the list", "सूची खाली करें", "यादी रिकामी करा")}</button></div>
</div></div>
<dialog id="qv" class="wide qv" aria-labelledby="qv-h"><button type="button" class="x qv-x" data-close aria-label="Close">×</button><div class="qv-in"><div class="qv-art"><img id="qv-img" src="img/office-cabin.svg" alt="" width="480" height="320"></div>
<div class="qv-txt"><p class="fam" id="qv-fam"></p><h3 id="qv-h"></h3><p id="qv-blurb"></p><div class="meta" id="qv-meta"></div>
<span class="lab">{L("Size", "साइज़", "साइज")}</span><div class="seg" id="qv-sizes" role="radiogroup" aria-label="Size"></div>
<div class="qv-acts"><button type="button" class="btn btn-o" id="qv-add">{ic("bag")}{L(ADD)}</button><a class="btn btn-t" id="qv-link" href="products.html">{L("Full details", "पूरा विवरण", "संपूर्ण तपशील")}</a></div></div></div></dialog>
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<dialog id="wa-dlg" aria-labelledby="wa-h"><h3 id="wa-h">{L("Your WhatsApp message", "आपका WhatsApp मैसेज", "तुमचा WhatsApp मेसेज")}</h3>
<p class="dlg-p">{L("Test version: nothing is sent. On the live site this button opens WhatsApp to Godawari's sales number with this message already typed.", "टेस्ट वर्शन: कुछ नहीं भेजा जाता। असली साइट पर यह बटन WhatsApp खोलेगा, यह मैसेज पहले से लिखा होगा।", "टेस्ट व्हर्जन: काहीही पाठवले जात नाही. खऱ्या साइटवर हे बटन WhatsApp उघडेल, हा मेसेज आधीच लिहिलेला असेल.")} {tbc("sales WhatsApp number to confirm")}</p>
<pre id="wa-msg"></pre>
<div class="dlg-acts"><button type="button" class="btn btn-t" id="wa-copy">{L("Copy message", "मैसेज कॉपी करें", "मेसेज कॉपी करा")}</button><a class="btn btn-wa" id="wa-open" href="https://wa.me/" target="_blank" rel="noopener">{ic("wa")}{L("Try in WhatsApp", "WhatsApp में आज़माएँ", "WhatsApp मध्ये पाहा")}</a><button type="button" class="btn btn-g" data-close>{L("Close", "बंद करें", "बंद करा")}</button></div>
<p class="dlg-note">{L("'Try in WhatsApp' opens WhatsApp with the text ready and lets you pick any chat yourself, so you can see the hand-off.", "'WhatsApp में आज़माएँ' टेक्स्ट के साथ WhatsApp खोलता है; चैट आप खुद चुनें।", "'WhatsApp मध्ये पाहा' मजकुरासह WhatsApp उघडते; चॅट तुम्ही स्वतः निवडा.")}</p></dialog>

<dialog id="call-dlg" aria-labelledby="call-h"><h3 id="call-h">{L("Call Godawari", "Godawari को कॉल करें", "Godawari ला कॉल करा")}</h3>
<p class="big-num">{PHONE_SHOW}</p><p class="dlg-p">{L("On the live site this button starts the call on a phone. The test version only shows the number, so nobody is called by mistake.", "असली साइट पर यह बटन फ़ोन पर कॉल शुरू करेगा। टेस्ट वर्शन सिर्फ़ नंबर दिखाता है।", "खऱ्या साइटवर हे बटन फोनवर कॉल सुरू करेल. टेस्ट व्हर्जन फक्त नंबर दाखवते.")} {tbc("main number to confirm")}</p>
<div class="dlg-acts"><button type="button" class="btn btn-t" data-close>{L("Close", "बंद करें", "बंद करा")}</button></div></dialog>

<dialog id="facts-dlg" aria-labelledby="facts-h"><h3 id="facts-h">Facts to confirm before launch</h3>
<p class="dlg-p">Every orange tag on the site maps to one of these. Nothing here goes live until Abhi Dada confirms it.</p><ol class="facts">{facts}</ol>
<div class="dlg-acts"><button type="button" class="btn btn-t" data-close>Close</button></div></dialog>
'''


HOT = '''<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>
'''


def page(fname, title, desc, body, key, active="", forms=False, data=""):
    s = head(title, desc) + f'<body data-page="{key}"{data}>\n' + header(active) + '<main id="main">' + body + "</main>\n" + footer()
    s += '<script src="js/products.js"></script>\n<script src="js/site.js"></script>\n' + (HOT if forms else "") + "</body>\n</html>\n"
    open(os.path.join(OUT, fname), "w").write(s)


def phead(crumbs, h1, intro):
    c = " / ".join(f'<a href="{h}">{L(t)}</a>' if h else L(t) for h, t in crumbs)
    return f'<div class="phead"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{L("Home", "होम", "होम")}</a> / {c}</nav><h1>{L(h1)}</h1><p>{L(intro)}</p></div></div>'


def card(p, cmp=False):
    fam = FAMILIES[p["fam"]]
    c = (f'<label class="cmp"><input type="checkbox" class="cmp-in" id="cmp-{p["slug"]}" value="{p["slug"]}"> {L("Compare", "तुलना करें", "तुलना करा")}</label>' if cmp else "")
    size = p["size"] if "confirm" not in p["size"] else tbc("size to confirm")
    return f'''<article class="prod" data-fam="{p["fam"]}" data-mat="{p["mat"]}" data-use="{p["use"]}" data-slug="{p["slug"]}" data-size="{E(p["size"])}" data-top="{1 if p.get("top") else 0}">
<div class="art"><a href="{PURL(p["slug"])}" tabindex="-1" aria-hidden="true">{art(p["art"], "")}</a><span class="badge">{p["mat"]}</span>{'<span class="ribbon">' + L("Featured", "ख़ास", "खास") + '</span>' if p.get("top") else ""}<button type="button" class="qv-btn" data-qv="{p["slug"]}">{ic("eye")}<span>{L("Quick view", "झलक", "झलक")}</span></button></div>
<div class="txt"><h3><a href="{PURL(p["slug"])}">{L(p["name"])}</a></h3><div class="meta"><span class="tag">{FAMNAME(p["fam"])}</span><span class="tag sz">{size}</span></div>
<p class="price"><span class="pr">{L("Price on request", "कीमत पूछें", "किंमत विचारा")}</span> {tbc("price band to confirm")}</p>{c}
<p class="mto">{ic("check")}{L("Made to order · custom sizes", "ऑर्डर पर बनता है · कस्टम साइज़", "ऑर्डरनुसार बनते · कस्टम साइज")}</p>
<div class="acts"><button type="button" class="btn btn-o" data-add="{p["slug"]}">{ic("bag")}{L(ADD)}</button><button type="button" class="btn btn-wa sq" data-wa="{E(p["name"][0])}" aria-label="Ask the price on WhatsApp">{ic("wa")}</button></div></div></article>'''


def share(title):
    return f'<button type="button" class="btn btn-g share" data-share="{E(title)}">{ic("arrow")}{L("Share on WhatsApp", "WhatsApp पर शेयर करें", "WhatsApp वर शेअर करा")}</button>'


def calc():
    return f'''<div class="calc card" id="calc"><h3>{L("Area calculator", "एरिया कैलकुलेटर", "क्षेत्रफळ कॅल्क्युलेटर")}</h3><p class="note">Work out the floor area of the building you need. Pricing still comes with the drawing.</p>
<div class="calc-row"><div class="fld"><label for="cl">{L("Length", "लंबाई", "लांबी")}</label><input id="cl" type="number" inputmode="decimal" min="0" value="100"></div><span class="x-sym">×</span>
<div class="fld"><label for="cw">{L("Width", "चौड़ाई", "रुंदी")}</label><input id="cw" type="number" inputmode="decimal" min="0" value="60"></div>
<div class="fld"><label for="cu">{L("Unit", "इकाई", "एकक")}</label><select id="cu"><option value="ft">ft</option><option value="m">m</option></select></div></div>
<div class="calc-out" aria-live="polite"><div><span id="ca-ft">6,000</span><small>sq ft</small></div><div><span id="ca-m">557</span><small>sq m</small></div></div>
<button type="button" class="btn btn-o" id="calc-go">{ic("quote")}{L("Ask a quote for this size", "इस साइज़ का कोटेशन", "या साइजचे कोटेशन")}</button></div>'''


def svc_card(s, i=0):
    return f'''<a class="svc" href="{SURL(s["k"])}"><div class="art">{art(s["art"], "")}<span class="num">{i + 1:02d}</span></div><div class="txt"><h3>{L(s["name"])}</h3><p>{L(s["short"])}</p><span class="more-l">{L("Explore", "देखें", "पाहा")} {ic("arrow")}</span></div></a>'''


PROCESS = [(("Requirement", "ज़रूरत", "गरज"), "Size, use, site location and timeline, by WhatsApp, call or a site visit."),
           (("Design and drawing", "डिज़ाइन और ड्रॉइंग", "डिझाइन आणि ड्रॉइंग"), "A layout drawing and written quote to approve before work starts. Structural design " + tbc()),
           (("Fabrication", "फ़ैब्रिकेशन", "फॅब्रिकेशन"), "Cut, welded, painted and fitted out in the Kamptee factory."),
           (("Delivery", "डिलीवरी", "डिलिव्हरी"), "By truck from Nagpur. Delivery area and charges " + tbc()),
           (("Erection and handover", "इरेक्शन और हैंडओवर", "उभारणी आणि हस्तांतरण"), "Placed by crane or bolted together on site. Who erects on site " + tbc())]


def build_service(s):
    others = "".join(f'<a class="chip dark" href="{SURL(o["k"])}">{L(o["name"])}</a>' for o in SERVICES if o["k"] != s["k"])
    prods = [p for p in PRODUCTS if p["fam"] in s["fams"]]
    uses = "".join(f"<li>{ic('check')}{u}</li>" for u in s["uses"])
    specs = "".join(f"<tr><th scope=row>{a}</th><td>{v.replace('(to confirm)', tbc()) if v != 'to confirm' else tbc()}</td></tr>" for a, v in s["specs"])
    steps = "".join(f'<li><b>{L("Step", "स्टेप", "स्टेप")} {n + 1}</b><h3>{L(t)}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(PROCESS))
    faq = [("Can you build to my drawing or BOQ?", "Yes. Send the drawing, BOQ or tender number and you get a technical and price offer."),
           ("How do I get a price?", "Share the size, use and site location on WhatsApp or the quote form. The price comes with a layout drawing."),
           ("Do you erect it on site?", "Placing and erection on site are planned with each order. Whether Godawari's own team does this is still to be confirmed.")]
    pblock = (f'''<section class="band"><div class="wrap"><div class="sec-head"><div><h2>{L("Ready-made options", "तैयार विकल्प", "तयार पर्याय")}</h2><p>Standard products in this line. Add them to your enquiry list.</p></div><a class="btn btn-t" href="products.html">{L("All products", "सभी प्रोडक्ट", "सर्व प्रॉडक्ट")} {ic("arrow")}</a></div><div class="grid">{"".join(card(p) for p in prods)}</div></div></section>'''
              if prods else f'''<section class="band"><div class="wrap"><div class="notice made">{ic("hat")}<p><b>Made to your drawing.</b> Every {E(s["name"][0].split(" (")[0].lower())} job is designed for its site, so there is no fixed catalogue. Send the size or drawing and get a layout and price. <a href="quote.html#{s["k"]}">Start a request</a>.</p></div></div></section>''')
    body = f'''
<section class="svc-hero"><div class="wrap">
<div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{L("Home", "होम", "होम")}</a> / <a href="services.html">{L(SVC)}</a> / {L(s["name"])}</nav>
<h1>{L(s["name"])}</h1><p class="lead">{L(s["short"])}</p>
<div class="ctas"><a class="btn btn-o" href="quote.html#{s["k"]}">{ic("quote")}{L(QUOTE)}</a><button type="button" class="btn btn-wa" data-wa="{E(s["name"][0])}">{ic("wa")}WhatsApp</button>{share(s["name"][0])}</div></div>
<div class="svc-art">{art(s["art"], s["name"][0], 960, 640, lazy=False)}<span class="ill">{L("Illustration. Real photos to come.", "चित्र। असली फ़ोटो आनी हैं।", "चित्र. खरे फोटो येणार आहेत.")}</span></div>
</div></section>
<section class="band"><div class="wrap split top">
<div><h2>{L("What it is", "यह क्या है", "हे काय आहे")}</h2><p class="lead2">{s["what"]}</p></div>
<div><h2>{L("Where it is used", "कहाँ उपयोग होता है", "कुठे वापरले जाते")}</h2><ul class="ticks two">{uses}</ul></div>
</div></section>
<section class="band paper"><div class="wrap split top">
<div><h2>{L("Typical specification", "आम स्पेसिफ़िकेशन", "सामान्य स्पेसिफिकेशन")}</h2><p class="note">Exact figures come with your drawing. Orange tags are still to be confirmed by Godawari.</p><table class="spec"><tbody>{specs}</tbody></table></div>
<div><h2>{L("Questions", "सवाल", "प्रश्न")}</h2><div class="faq one">{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)}</div>{calc() if s["k"] in ("peb", "industrial-sheds", "modular") else ""}</div>
</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>{L("How we deliver it", "हम कैसे पूरा करते हैं", "आम्ही कसे पूर्ण करतो")}</h2></div></div><ol class="how five">{steps}</ol></div></section>
{pblock}
<section class="band paper"><div class="wrap"><h2 class="h-sm">{L("Other services", "दूसरी सेवाएँ", "इतर सेवा")}</h2><div class="chips svc-chips">{others}</div></div></section>
{cta_band()}'''
    page(SURL(s["k"]), f'{s["name"][0]}: Godawari Enterprises (test version)', s["short"][0], body, "service", SURL(s["k"]), forms=s["k"] in ("peb", "industrial-sheds", "modular"), data=f' data-svc="{s["k"]}"')


def build_services():
    body = phead([(None, SVC)], ("What we build", "हम क्या बनाते हैं", "आम्ही काय बनवतो"),
                 ("From pre-engineered steel buildings to a single security cabin, made in our Kamptee factory and delivered across India.", "प्री-इंजीनियर्ड स्टील बिल्डिंग से एक सिक्योरिटी केबिन तक, कामठी फ़ैक्ट्री में बना और पूरे भारत में पहुँचाया।", SERVICE_INTRO_MR)) + f'''
<section class="band"><div class="wrap"><div class="svcs big">{"".join(svc_card(s, i) for i, s in enumerate(SERVICES))}</div>
<div class="notice">{ic("doc")}<p><b>Not sure which one fits?</b> Tell us what the building is for and where, and we suggest the right structure. <a href="quote.html">Start a request</a> or <button type="button" class="linkbtn" data-wa="Not sure which service">ask on WhatsApp</button>.</p></div></div></section>
{cta_band()}'''
    page("services.html", "Services: Godawari Enterprises (test version)", "PEB structures, industrial sheds, portable cabins, modular buildings, steel works and more.", body, "services", "services.html")


def cta_band():
    return f'''<section class="cta-band"><div class="wrap"><div><h2>{L("Tell us the size. We'll send the drawing and price.", "साइज़ बताइए। हम ड्रॉइंग और कीमत भेजेंगे।", "साइज सांगा. आम्ही ड्रॉइंग आणि किंमत पाठवू.")}</h2><p>{L("WhatsApp, call or fill the quote form.", "WhatsApp करें, कॉल करें या कोटेशन फ़ॉर्म भरें।", "WhatsApp करा, कॉल करा किंवा कोटेशन फॉर्म भरा.")}</p></div>
<div class="ctas"><button type="button" class="btn btn-wa" data-wa="General enquiry">{ic("wa")}{L("WhatsApp us", "WhatsApp करें", "WhatsApp करा")}</button><a class="btn btn-o" href="quote.html">{ic("quote")}{L(QUOTE)}</a></div></div></section>'''


# ---------------------------------------------------------------- home
def build_home():
    trust = [("shield", ("GST registered", "GST रजिस्टर्ड", "GST नोंदणीकृत"), "GSTIN " + GSTIN),
             ("star", ("IndiaMART TrustSEAL", "IndiaMART TrustSEAL", "IndiaMART TrustSEAL"), L("Verified seller", "वेरिफ़ाइड सेलर", "व्हेरिफाइड सेलर")),
             ("factory", ("Own fabrication", "खुद का फ़ैब्रिकेशन", "स्वतःचे फॅब्रिकेशन"), "MS, GI, FRP, ACP"),
             ("pin", ("Centre of India", "भारत का केंद्र", "भारताचे केंद्र"), L("Factory in Kamptee, Nagpur", "कामठी, नागपुर में फ़ैक्ट्री", "कामठी, नागपूर येथे फॅक्टरी")),
             ("check", ("Google reviews", "Google रिव्यू", "Google रिव्ह्यू"), tbc("planned"))]
    how = [(("Send your need", "अपनी ज़रूरत भेजें", "तुमची गरज पाठवा"), ("Size, quantity, site and date, by WhatsApp, call or the quote form.", "साइज़, संख्या, साइट और तारीख़, WhatsApp, कॉल या फ़ॉर्म से।", "साइज, संख्या, साइट आणि तारीख, WhatsApp, कॉल किंवा फॉर्मने."), ""),
           (("Drawing and price", "ड्रॉइंग और कीमत", "ड्रॉइंग आणि किंमत"), ("A layout drawing and a written quote.", "लेआउट ड्रॉइंग और लिखित कोटेशन।", "लेआउट ड्रॉइंग आणि लेखी कोटेशन."), tbc("time to quote")),
           (("Fabrication", "फ़ैब्रिकेशन", "फॅब्रिकेशन"), ("Built in the Kamptee factory, with photo updates on WhatsApp.", "कामठी फ़ैक्ट्री में बनता है, WhatsApp पर फ़ोटो अपडेट के साथ।", "कामठी फॅक्टरीत बनते, WhatsApp वर फोटो अपडेटसह."), tbc("planned")),
           (("Delivery and placing", "डिलीवरी और प्लेसिंग", "डिलिव्हरी आणि प्लेसिंग"), ("By truck from Nagpur, placed on site by crane.", "नागपुर से ट्रक द्वारा, साइट पर क्रेन से रखा जाता है।", "नागपूरहून ट्रकने, साइटवर क्रेनने ठेवले जाते."), tbc("lead time"))]
    tops = [p for p in PRODUCTS if p.get("top")]
    chips_s = [("peb", ("PEB building", "PEB बिल्डिंग", "PEB बिल्डिंग")), ("industrial-sheds", ("Industrial shed", "इंडस्ट्रियल शेड", "औद्योगिक शेड")), ("steel-fabrication", ("Steel works", "स्टील वर्क", "स्टील वर्क"))]
    chips = [("site-offices", ("Site office", "साइट ऑफिस", "साइट ऑफिस")), ("security-cabins", ("Security cabin", "सिक्योरिटी केबिन", "सिक्युरिटी केबिन")),
             ("portable-toilets", ("Toilet", "टॉयलेट", "टॉयलेट")), ("labour-camps", ("Labour camp", "लेबर कैंप", "लेबर कॅम्प")),
             ("container-offices", ("Container office", "कंटेनर ऑफिस", "कंटेनर ऑफिस"))]
    faqs = FAQS[:6]
    body = f'''
<section class="hero"><div class="wrap">
<div>
<h1>{L("Steel buildings, sheds and portable cabins, built in Nagpur for sites across India", "स्टील बिल्डिंग, शेड और पोर्टेबल केबिन, नागपुर में बने, पूरे भारत की साइटों के लिए", "स्टील बिल्डिंग, शेड आणि पोर्टेबल केबिन, नागपुरात बनलेले, संपूर्ण भारतातील साइटसाठी")}</h1>
<p class="lead">{L("PEB structures, industrial sheds, modular buildings, structural steel works, site offices, security cabins, labour camps and container offices. Send your size and site, and get a drawing and price on WhatsApp.", "PEB स्ट्रक्चर, इंडस्ट्रियल शेड, मॉड्यूलर बिल्डिंग, स्ट्रक्चरल स्टील वर्क, साइट ऑफिस, सिक्योरिटी केबिन, लेबर कैंप और कंटेनर ऑफिस। अपना साइज़ और साइट भेजें, और WhatsApp पर ड्रॉइंग और कीमत पाएँ।", "PEB स्ट्रक्चर्स, औद्योगिक शेड, मॉड्युलर इमारती, स्ट्रक्चरल स्टील वर्क्स, साइट ऑफिस, सिक्युरिटी केबिन, कामगार निवास आणि कंटेनर ऑफिस. तुमचा साइज आणि साइट पाठवा, आणि WhatsApp वर ड्रॉइंग आणि किंमत मिळवा.")}</p>
<div class="ctas"><a class="btn btn-o" href="quote.html">{ic("quote")}{L(QUOTE)}</a><a class="btn btn-g" href="services.html">{L("Explore services", "सेवाएँ देखें", "सेवा पाहा")} {ic("arrow")}</a></div>
<div class="pick"><p>{L("What do you need?", "आपको क्या चाहिए?", "तुम्हाला काय हवे आहे?")}</p><div class="chips">{"".join(f'<a class="chip" href="{SURL(k)}">{L(t)}</a>' for k, t in chips_s)}{"".join(f'<a class="chip" href="products.html#{k}">{L(t)}</a>' for k, t in chips)}</div></div>
</div>
<div class="hero-art"><img src="img/hero.svg" alt="A Godawari site: a steel building, container office, site office cabin and security cabin" width="960" height="560" fetchpriority="high" decoding="async"></div>
</div></section>
<section class="trust" aria-label="Why buyers trust Godawari"><div class="wrap">{"".join(f'<div>{ic(i)}<span><b>{L(a)}</b>{b}</span></div>' for i, a, b in trust)}</div></section>

<div class="marquee" aria-hidden="true"><div class="mq">{"".join(f"<span>{ic('spark')}{x}</span>" for x in ["Drawing before fabrication", "GST invoice with every order", "Custom sizes and layouts", "Delivered by truck from Nagpur", "MS · GI · FRP · ACP", "Electricals and AC fitted in the factory"] * 2)}</div></div>
<section class="band svc-band"><div class="wrap">
<div class="sec-head"><div><h2>{L("What we build", "हम क्या बनाते हैं", "आम्ही काय बनवतो")}</h2><p>{L("Eight lines of work, from a single guard cabin to a full steel building.", "आठ तरह का काम, एक गार्ड केबिन से पूरी स्टील बिल्डिंग तक।", "आठ प्रकारचे काम, एका गार्ड केबिनपासून संपूर्ण स्टील बिल्डिंगपर्यंत.")}</p></div><a class="btn btn-t" href="services.html">{L("All services", "सभी सेवाएँ", "सर्व सेवा")} {ic("arrow")}</a></div>
<div class="svcs">{"".join(svc_card(s, i) for i, s in enumerate(SERVICES))}</div>
</div></section>
<section class="band paper"><div class="wrap">
<div class="sec-head"><div><h2>{L("Pick a cabin to start", "शुरू करने के लिए केबिन चुनें", "सुरुवातीसाठी केबिन निवडा")}</h2><p>{L("Eight product families, each with standard sizes and options. Every product page shows the size, the materials and what you can add.", "आठ प्रोडक्ट फ़ैमिली, हर एक में स्टैंडर्ड साइज़ और विकल्प।", "आठ प्रॉडक्ट फॅमिली, प्रत्येकात स्टँडर्ड साइज आणि पर्याय.")}</p></div><a class="btn btn-t" href="products.html">{L("See all products", "सभी प्रोडक्ट देखें", "सर्व प्रॉडक्ट पाहा")} {ic("arrow")}</a></div>
<div class="cats">{"".join(f'<a class="cat" href="products.html#{k}"><div class="art">{art(v[2], "")}</div><div class="txt"><h3>{L(v[0])}</h3><p>{L(v[1])}</p></div></a>' for k, v in FAMILIES.items())}</div>
</div></section>

<section class="config"><div class="wrap">
<div><h2>{L("Build your cabin in four steps", "चार स्टेप में अपना केबिन बनाइए", "चार स्टेपमध्ये तुमचा केबिन बनवा")}</h2><p>{L("Choose the product, size, material and add-ons. Godawari sends a drawing and a written price, usually on WhatsApp.", "प्रोडक्ट, साइज़, मटेरियल और ऐड-ऑन चुनें। Godawari ड्रॉइंग और लिखित कीमत भेजता है।", "प्रॉडक्ट, साइज, मटेरियल आणि ॲड-ऑन निवडा. Godawari ड्रॉइंग आणि लेखी किंमत पाठवते.")}</p><a class="btn btn-t" href="{PURL("portable-office-cabin-20ft")}">{L("Try it on a cabin", "एक केबिन पर आज़माएँ", "एका केबिनवर करून पाहा")} {ic("arrow")}</a></div>
<ol class="steps">
<li class="step"><span class="n">1</span><h3>{L("Product", "प्रोडक्ट", "प्रॉडक्ट")}</h3><p>{L("Site office, security cabin, toilet, bunk house or container.", "साइट ऑफिस, सिक्योरिटी केबिन, टॉयलेट, बंक हाउस या कंटेनर।", "साइट ऑफिस, सिक्युरिटी केबिन, टॉयलेट, बंक हाऊस किंवा कंटेनर.")}</p></li>
<li class="step"><span class="n">2</span><h3>{L("Size", "साइज़", "साइज")}</h3><p>{L("10, 20, 30 or 40 ft, or your own size.", "10, 20, 30 या 40 फ़ुट, या आपका अपना साइज़।", "10, 20, 30 किंवा 40 फूट, किंवा तुमचा स्वतःचा साइज.")}</p></li>
<li class="step"><span class="n">3</span><h3>{L("Material", "मटेरियल", "मटेरियल")}</h3><p>{L("MS, GI, FRP or ACP, with insulation options.", "MS, GI, FRP या ACP, इंसुलेशन विकल्पों के साथ।", "MS, GI, FRP किंवा ACP, इन्सुलेशन पर्यायांसह.")}</p></li>
<li class="step"><span class="n">4</span><h3>{L("Add-ons", "ऐड-ऑन", "ॲड-ऑन")}</h3><p>{L("Electricals, AC, furniture, washroom, transport.", "बिजली, AC, फ़र्नीचर, वॉशरूम, ट्रांसपोर्ट।", "वीज, AC, फर्निचर, वॉशरूम, ट्रान्सपोर्ट.")}</p></li>
</ol></div></section>

<section class="band paper"><div class="wrap">
<div class="sec-head"><div><h2>{L("Shop the range", "रेंज देखें", "रेंज पाहा")}</h2><p>{L("Add cabins to your enquiry list and get one quote for all of them. Prices come with the drawing.", "केबिन सूची में जोड़ें और सबका एक कोटेशन पाएँ। कीमत ड्रॉइंग के साथ आती है।", "केबिन यादीत जोडा आणि सगळ्यांचे एक कोटेशन मिळवा. किंमत ड्रॉइंगसह येते.")}</p></div><a class="btn btn-t" href="products.html">{L("All products", "सभी प्रोडक्ट", "सर्व प्रॉडक्ट")} {ic("arrow")}</a></div>
<div class="car" data-car><button type="button" class="car-b prev" aria-label="Previous">‹</button><div class="car-track" tabindex="0" aria-label="Featured cabins">{"".join(card(p) for p in PRODUCTS)}</div><button type="button" class="car-b next" aria-label="Next">›</button></div>
</div></section>

<section class="band"><div class="wrap">
<div class="sec-head"><div><h2>{L("Made for the people who build India", "भारत बनाने वालों के लिए", "भारत घडवणाऱ्यांसाठी")}</h2><p>{L("From one guard cabin at a factory gate to a full labour camp for a highway package.", "फ़ैक्ट्री गेट के एक गार्ड केबिन से लेकर हाईवे प्रोजेक्ट के पूरे लेबर कैंप तक।", "फॅक्टरी गेटच्या एका गार्ड केबिनपासून महामार्ग प्रोजेक्टच्या संपूर्ण लेबर कॅम्पपर्यंत.")}</p></div><a class="btn btn-g" href="industries.html">{L("By industry", "उद्योग के अनुसार", "उद्योगानुसार")} {ic("arrow")}</a></div>
<div class="inds">{"".join(f'<a class="ind" href="industries.html#{k}">{ic(i)}<div><h3>{L(n)}</h3><p>{d}</p></div></a>' for k, i, n, d, _ in INDUSTRIES)}</div>
</div></section>

<section class="band paper"><div class="wrap">
<div class="sec-head"><div><h2>{L("How an order works", "ऑर्डर कैसे होता है", "ऑर्डर कसा होतो")}</h2></div></div>
<ol class="how">{"".join(f'<li><b>{L("Step", "स्टेप", "स्टेप")} {n + 1}</b><h3>{L(a)}</h3><p>{L(b)} {x}</p></li>' for n, (a, b, x) in enumerate(how))}</ol>
</div></section>

<section class="band reach"><div class="wrap">
<div><h2>{L("Built in Kamptee, at the centre of India", "कामठी में बना, भारत के केंद्र में", "कामठीत बनलेले, भारताच्या केंद्रस्थानी")}</h2><p class="lead2">{L("Nagpur sits on the main road and rail routes north to south and east to west, so bulky cabins reach most states quickly by truck.", "नागपुर उत्तर-दक्षिण और पूर्व-पश्चिम के मुख्य सड़क और रेल मार्ग पर है, इसलिए बड़े केबिन ट्रक से जल्दी पहुँचते हैं।", "नागपूर उत्तर-दक्षिण आणि पूर्व-पश्चिम मुख्य रस्ते व रेल्वे मार्गावर आहे, त्यामुळे मोठे केबिन ट्रकने लवकर पोहोचतात.")}</p>
<ul><li>{ic("factory")}<span>{L("In-house fabrication across MS, GI, FRP and ACP", "MS, GI, FRP और ACP में अपना फ़ैब्रिकेशन", "MS, GI, FRP आणि ACP मध्ये स्वतःचे फॅब्रिकेशन")}</span></li>
<li>{ic("truck")}<span>{L("Delivery by road across India", "पूरे भारत में सड़क से डिलीवरी", "संपूर्ण भारतात रस्त्याने डिलिव्हरी")} {tbc("delivery area")}</span></li>
<li>{ic("pin")}<span>{L("Visit the factory: Plot No. 39, Ganga Nagar, Tarodi Road, Kamptee", "फ़ैक्ट्री देखें: प्लॉट नं. 39, गंगा नगर, तरोडी रोड, कामठी", "फॅक्टरी पाहा: प्लॉट नं. 39, गंगा नगर, तरोडी रोड, कामठी")}</span></li></ul>
<div class="row-btns"><a class="btn btn-t" href="about.html">{L("About the factory", "फ़ैक्ट्री के बारे में", "फॅक्टरीबद्दल")}</a><a class="btn btn-g" href="quote.html#visit">{L("Book a factory visit", "फ़ैक्ट्री विज़िट बुक करें", "फॅक्टरी भेट बुक करा")}</a></div></div>
<div>{art("map", "Schematic map: Nagpur at the centre with routes to nearby cities", 560, 560)}</div>
</div></section>

<section class="band why"><div class="wrap">
<div class="sec-head"><div><h2>{L("Why buyers choose Godawari", "खरीदार Godawari क्यों चुनते हैं", "खरेदीदार Godawari का निवडतात")}</h2></div></div>
<div class="whys">{"".join(f'<div class="wy">{ic(i)}<h3>{L(t)}</h3><p>{d}</p></div>' for i, t, d in WHY)}</div>
</div></section>
<section class="band clients"><div class="wrap"><p class="cl-h">{L("Buyers we have delivered to", "जिन्हें हमने डिलीवर किया", "ज्यांना आम्ही डिलिव्हर केले")} {tbc("client names and logos to collect, with permission")}</p>
<div class="logos">{"".join('<span class="lg"></span>' for _ in range(6))}</div></div></section>
<section class="band paper"><div class="wrap">
<div class="sec-head"><div><h2>{L("Delivered projects", "डिलीवर किए गए प्रोजेक्ट", "डिलिव्हर केलेले प्रोजेक्ट")}</h2><p>{L("Photos of real delivered jobs, shown with each buyer's permission.", "असली डिलीवर किए गए काम की फ़ोटो, खरीदार की अनुमति से।", "खऱ्या डिलिव्हर केलेल्या कामाचे फोटो, खरेदीदाराच्या परवानगीने.")}</p></div><span class="tbc">photos and job details to collect</span></div>
<div class="projects">{"".join(f'<article class="proj"><div class="slot">{L("Photo to come", "फ़ोटो आनी है", "फोटो येणार आहे")}: {t}</div><div class="txt"><h3>{L("Case study", "केस स्टडी", "केस स्टडी")} {i}</h3><dl><dt>Buyer type</dt><dd>{tbc()}</dd><dt>Units</dt><dd>{tbc()}</dd><dt>Site</dt><dd>{tbc()}</dd></dl></div></article>' for i, t in ((1, "site office camp"), (2, "security cabins"), (3, "toilet blocks")))}</div>
<p class="more"><a class="btn btn-t" href="projects.html">{L("See the projects page", "प्रोजेक्ट पेज देखें", "प्रोजेक्ट पेज पाहा")} {ic("arrow")}</a></p>
</div></section>

<section class="band"><div class="wrap">
<div class="sec-head"><div><h2>{L(GUIDE_T)}</h2><p>{L("Plain answers before you buy.", "ख़रीदने से पहले सीधे जवाब।", "खरेदीपूर्वी सोपी उत्तरे.")}</p></div><a class="btn btn-g" href="guides.html">{L("All guides", "सभी गाइड", "सर्व मार्गदर्शक")} {ic("arrow")}</a></div>
<div class="guides-t">{"".join(f'<a class="gd" href="guides.html#{k}"><b>{n + 1:02d}</b><h3>{t}</h3><p>{d}</p></a>' for n, (k, t, d, _) in enumerate(GUIDES))}</div>
</div></section>
<section class="band"><div class="wrap">
<div class="sec-head"><div><h2>{L("Questions buyers ask", "खरीदारों के सवाल", "खरेदीदारांचे प्रश्न")}</h2></div><a class="btn btn-g" href="faq.html">{L("All questions", "सभी सवाल", "सर्व प्रश्न")} {ic("arrow")}</a></div>
<div class="faq">{"".join(f'<details{" open" if n < 2 else ""}><summary>{q}</summary><p>{a}</p></details>' for n, (_, q, a) in enumerate(faqs))}</div>
</div></section>
{cta_band()}'''
    page("index.html", "Godawari Enterprises: portable cabins and containers, Nagpur (test version)",
         "Portable cabins, site offices, security cabins, toilets and container offices made in Kamptee, Nagpur.", body, "home")


# ---------------------------------------------------------------- catalogue
def build_products():
    from collections import Counter
    cf = Counter(p["fam"] for p in PRODUCTS); cm = Counter(p["mat"] for p in PRODUCTS); cu = Counter(p["use"] for p in PRODUCTS)

    def fs(legend, key, items):
        return (f'<fieldset><legend>{L(legend)}</legend>' + "".join(
            f'<label><input type="checkbox" data-f="{key}" value="{k}" id="f-{key}-{k}"><span class="lbl">{lab}</span><span class="count">{n}</span></label>'
            for k, lab, n in items) + '</fieldset>')
    filters = (fs(("Product type", "प्रोडक्ट टाइप", "प्रॉडक्ट प्रकार"), "fam", [(k, L(FAMILIES[k][0]), cf[k]) for k in FAMILIES if cf[k]])
               + fs(("Material", "मटेरियल", "मटेरियल"), "mat", [(k, k, cm[k]) for k in MATERIALS if cm[k]])
               + fs(("Use", "उपयोग", "वापर"), "use", [(k, L(USES[k]), cu[k]) for k in USES if cu[k]])
               + f'<fieldset><legend>{L("Buy or rent", "खरीदें या किराया", "खरेदी किंवा भाडे")}</legend><p class="note">{L("Buying only for now.", "अभी सिर्फ़ ख़रीद।", "सध्या फक्त खरेदी.")} {tbc("renting to confirm")}</p></fieldset>')
    cards = "".join(card(p, cmp=True) for p in PRODUCTS)
    body = phead([(None, NAV[1][1])], ("Portable cabins, toilets and containers", "पोर्टेबल केबिन, टॉयलेट और कंटेनर", "पोर्टेबल केबिन, टॉयलेट आणि कंटेनर"),
                 ("Filter by what you need and the material. Every product can be resized or fitted out; ask for a drawing.", "ज़रूरत और मटेरियल से फ़िल्टर करें। हर प्रोडक्ट का साइज़ और फ़िटिंग बदल सकती है।", "गरज आणि मटेरियलनुसार फिल्टर करा. प्रत्येक प्रॉडक्टचा साइज आणि फिटिंग बदलू शकते.")) + f'''
<div class="wrap cat-layout">
<aside class="filters" id="filters" aria-label="Filters">
<div class="fhead"><h2>{L("Filters", "फ़िल्टर", "फिल्टर")}</h2><button type="button" class="x" id="f-close" aria-label="Close filters">×</button></div>
{filters}
<div class="ffoot"><button type="button" class="btn btn-g" id="f-clear2">{L("Clear", "हटाएँ", "काढा")}</button><button type="button" class="btn btn-t" id="f-apply">{L("Show products", "प्रोडक्ट दिखाएँ", "प्रॉडक्ट दाखवा")} (<span id="f-n">{len(PRODUCTS)}</span>)</button></div>
</aside>
<div>
<div class="toolbar">
<div class="search"><label class="sr" for="q">Search products</label>{ic("filter", ' class="i20"')}<input id="q" type="search" autocomplete="off" {ph("Search, for example toilet or 20 ft", "खोजें, जैसे टॉयलेट या 20 फ़ुट", "शोधा, उदा. टॉयलेट किंवा 20 फूट")}></div>
<button type="button" class="btn btn-t mf-btn" id="f-open" aria-controls="filters" aria-expanded="false">{ic("filter")}{L("Filters", "फ़िल्टर", "फिल्टर")} <span class="fcount" id="f-count" hidden></span></button>
<div class="vt" role="group" aria-label="View"><button type="button" class="on" data-view="grid" aria-pressed="true" aria-label="Grid view">{ic("grid")}</button><button type="button" data-view="list" aria-pressed="false" aria-label="List view">{ic("list")}</button></div>
<label class="sortl" for="sort">{L("Sort", "क्रम", "क्रम")}</label><select id="sort"><option value="top" data-t-en="Most asked for" data-t-hi="सबसे ज़्यादा पूछे गए" data-t-mr="सर्वाधिक विचारलेले">Most asked for</option><option value="small" data-t-en="Size: small to large" data-t-hi="साइज़: छोटे से बड़ा" data-t-mr="साइज: लहान ते मोठा">Size: small to large</option><option value="large" data-t-en="Size: large to small" data-t-hi="साइज़: बड़े से छोटा" data-t-mr="साइज: मोठा ते लहान">Size: large to small</option><option value="az" data-t-en="Name: A to Z" data-t-hi="नाम: A से Z" data-t-mr="नाव: A ते Z">Name: A to Z</option></select>
</div>
<div class="resbar"><span class="res" id="res" aria-live="polite">{len(PRODUCTS)} products</span><div class="fchips" id="fchips"></div><button type="button" class="linkbtn" id="f-clear" hidden>{L("Clear all", "सब हटाएँ", "सर्व काढा")}</button></div>
<div class="grid" id="grid">{cards}</div>
<div class="empty" id="empty" hidden><h3>{L("No product matches", "कोई प्रोडक्ट नहीं मिला", "कोणतेही प्रॉडक्ट जुळले नाही")}</h3><p>{L("Clear a filter, or tell us what you need and we'll make it.", "कोई फ़िल्टर हटाएँ, या अपनी ज़रूरत बताएँ।", "एखादा फिल्टर काढा, किंवा तुमची गरज सांगा.")}</p><a class="btn btn-o" href="quote.html">{ic("quote")}{L("Ask for a custom cabin", "कस्टम केबिन माँगें", "कस्टम केबिन मागवा")}</a></div>
<p class="range-note">{L("This test version shows 12 of the listed products.", "इस टेस्ट वर्शन में 12 प्रोडक्ट दिखाए गए हैं।", "या टेस्ट व्हर्जनमध्ये 12 प्रॉडक्ट दाखवले आहेत.")} {tbc("full range to confirm")}</p>
</div></div>
<div class="cmpbar" id="cmpbar" hidden><div class="wrap"><span id="cmp-n"></span><button type="button" class="btn btn-o" id="cmp-go">{L("Compare", "तुलना करें", "तुलना करा")}</button><button type="button" class="linkbtn" id="cmp-clear">{L("Clear", "हटाएँ", "काढा")}</button></div></div>
<section class="band recent" id="recent" hidden><div class="wrap"><div class="sec-head"><div><h2>{L("Recently viewed", "हाल में देखे", "अलीकडे पाहिलेले")}</h2></div></div><div class="car" data-car><button type="button" class="car-b prev" aria-label="Previous">‹</button><div class="car-track" id="recent-track" tabindex="0" aria-label="Recently viewed"></div><button type="button" class="car-b next" aria-label="Next">›</button></div></div></section>
<dialog id="cmp-dlg" class="wide" aria-labelledby="cmp-h"><h3 id="cmp-h">{L("Compare cabins", "केबिन की तुलना", "केबिनची तुलना")}</h3><div class="scroll"><table class="spec cmpt" id="cmp-t"></table></div><div class="dlg-acts"><button type="button" class="btn btn-t" data-close>{L("Close", "बंद करें", "बंद करा")}</button></div></dialog>
{cta_band()}'''
    page("products.html", "Products: Godawari Enterprises (test version)", "Filter portable cabins, toilets, security cabins and containers.", body, "products", "products.html", forms=True)


# ---------------------------------------------------------------- product pages
def specs_for(p):
    sz = p["size"] if "confirm" not in p["size"] else tbc("size to confirm")
    return [("Standard size", f'{sz} <span class="src">(from current listing)</span>' if "confirm" not in p["size"] else sz),
            ("Structure", f'{MATERIALS[p["mat"]][0]} frame {tbc()}'), ("Walls and roof", "Sheet and insulation options " + tbc()),
            ("Floor", "Options " + tbc()), ("Doors and windows", "Count and type " + tbc()),
            ("Electricals", "Points, lights, fan and sockets as an add-on"), ("Delivery", "By truck from Nagpur; crane placing on site " + tbc()),
            ("Lead time", tbc()), ("Warranty", tbc())]


def build_product(p):
    fam = FAMILIES[p["fam"]]
    gal = p["gallery"]
    thumbs = "".join(f'<button type="button" class="th{" on" if i == 0 else ""}" data-img="img/{g}.svg" aria-label="Picture {i + 1}" aria-pressed="{"true" if i == 0 else "false"}">{art(g, "", 160, 107)}</button>' for i, g in enumerate(gal))
    thumbs += f'<div class="th slot">{L("Factory photo to come", "फ़ैक्ट्री फ़ोटो आनी है", "फॅक्टरी फोटो येणार")}</div>'
    sizes = "".join(f'<label{" class=on" if i == p["sel"] else ""}><input class="sr" type="radio" name="size" id="size-{i}" value="{s}"{" checked" if i == p["sel"] else ""}>{s}</label>' for i, s in enumerate(p["sizes"]))
    mats = "".join(f'<label{" class=on" if i == 0 else ""}><input class="sr" type="radio" name="mat" id="mat-{m}" value="{m}"{" checked" if i == 0 else ""}>{m}</label>' for i, m in enumerate(p["mats"]))
    adds = "".join(f'<label><input type="checkbox" id="ad-{i}" value="{a}"{" checked" if a in ("Transport to site", "Electrical fitting") else ""}>{a}</label>' for i, a in enumerate(ADDON_SETS[p["addons"]]))
    related = [q for q in PRODUCTS if q["slug"] != p["slug"] and (q["fam"] == p["fam"] or q["use"] == p["use"])][:3]
    if len(related) < 3:
        related += [q for q in PRODUCTS if q["slug"] != p["slug"] and q not in related][:3 - len(related)]
    matnote = "".join(f'<li><b>{MATERIALS[m][0]}</b>: {MATERIALS[m][1]}</li>' for m in p["mats"])
    spec_rows = "".join(f"<tr><th scope=row>{a}</th><td>{b}</td></tr>" for a, b in specs_for(p))
    pfaq = [f for f in FAQS if f[0] in ("Ordering", "Delivery")][:4]
    body = f'''
<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{L("Home", "होम", "होम")}</a> / <a href="products.html">{L(NAV[1][1])}</a> / <a href="products.html#{p["fam"]}">{L(fam[0])}</a> / {L(p["name"])}</nav></div>
<div class="wrap pd">
<div class="gallery"><div class="main"><img id="g-main" src="img/{gal[0]}.svg" alt="Drawing of the {E(p["name"][0])}" width="960" height="640"><span class="ill">{L("Illustration. Real photos to come.", "चित्र। असली फ़ोटो आनी हैं।", "चित्र. खरे फोटो येणार आहेत.")}</span></div>
<div class="thumbs">{thumbs}</div></div>
<div class="buy">
<p class="fam"><a href="products.html#{p["fam"]}">{L(fam[0])}</a>{(' · <a href="' + SURL(F2S[p["fam"]]) + '">' + L(S[F2S[p["fam"]]]["name"]) + '</a>') if p["fam"] in F2S else ""}</p>
<h1>{L(p["name"])}</h1>
<p class="sub">{L(p["blurb"])}</p>
<div class="rows">
<div class="opt"><span class="lab" id="lab-size">{L("Size", "साइज़", "साइज")} {tbc("standard sizes to confirm")}</span><div class="seg" data-g="size" role="radiogroup" aria-labelledby="lab-size">{sizes}</div>
<div class="custom" id="custom-wrap" hidden><label for="custom-size">{L("Your size (length × width × height)", "आपका साइज़ (लंबाई × चौड़ाई × ऊँचाई)", "तुमचा साइज (लांबी × रुंदी × उंची)")}</label><input id="custom-size" {ph("For example 24 × 10 × 9 ft", "जैसे 24 × 10 × 9 फ़ुट", "उदा. 24 × 10 × 9 फूट")}></div></div>
<div class="opt"><span class="lab" id="lab-mat">{L("Material", "मटेरियल", "मटेरियल")}</span><div class="seg" data-g="mat" role="radiogroup" aria-labelledby="lab-mat">{mats}</div></div>
<div class="opt"><span class="lab" id="lab-add">{L("Add-ons", "ऐड-ऑन", "ॲड-ऑन")}</span><div class="addons" role="group" aria-labelledby="lab-add">{adds}</div></div>
<div class="opt qty"><label for="qty">{L("Quantity", "संख्या", "संख्या")}</label><div class="stepper"><button type="button" data-q="-1" aria-label="One less">−</button><input id="qty" type="number" inputmode="numeric" min="1" max="500" value="1"><button type="button" data-q="1" aria-label="One more">+</button></div></div>
</div>
<div class="quote-box"><div class="row"><span>{L("Your selection", "आपका चयन", "तुमची निवड")}</span><b id="selsum" aria-live="polite"></b></div>
<div class="row"><span>{L("Price", "कीमत", "किंमत")}</span><span>{L("Sent with the drawing", "ड्रॉइंग के साथ भेजी जाएगी", "ड्रॉइंगसह पाठवली जाईल")} {tbc("price bands to confirm")}</span></div>
<button type="button" class="btn btn-o big" id="pd-add">{ic("bag")}{L("Add to enquiry list", "पूछताछ सूची में जोड़ें", "चौकशी यादीत जोडा")}</button>
<div class="ctas"><button type="button" class="btn btn-wa" data-wa="{E(p["name"][0])}" data-sel>{ic("wa")}{L("Price on WhatsApp", "WhatsApp पर कीमत", "WhatsApp वर किंमत")}</button><button type="button" class="btn btn-t" id="to-quote">{ic("quote")}{L("Quote for this cabin", "इस केबिन का कोटेशन", "या केबिनचे कोटेशन")}</button></div></div>
{share(p["name"][0])}
<div class="assure"><div>{ic("check")}{L("Drawing shared before fabrication", "फ़ैब्रिकेशन से पहले ड्रॉइंग", "फॅब्रिकेशनपूर्वी ड्रॉइंग")}</div><div>{ic("truck")}{L("Delivered by truck from Kamptee, Nagpur", "कामठी, नागपुर से ट्रक द्वारा डिलीवरी", "कामठी, नागपूरहून ट्रकने डिलिव्हरी")}</div><div>{ic("shield")}{L("GST invoice · IndiaMART TrustSEAL seller", "GST बिल · IndiaMART TrustSEAL सेलर", "GST बिल · IndiaMART TrustSEAL सेलर")}</div></div>
</div></div>
<section class="band paper pd-info"><div class="wrap">
<div class="tabs" role="tablist" aria-label="Product details">
<button type="button" role="tab" id="tab-1" aria-controls="pan-1" aria-selected="true">{L("Specifications", "स्पेसिफ़िकेशन", "स्पेसिफिकेशन")}</button>
<button type="button" role="tab" id="tab-2" aria-controls="pan-2" aria-selected="false" tabindex="-1">{L("Materials", "मटेरियल", "मटेरियल")}</button>
<button type="button" role="tab" id="tab-3" aria-controls="pan-3" aria-selected="false" tabindex="-1">{L("Delivery and installation", "डिलीवरी और इंस्टॉलेशन", "डिलिव्हरी आणि इन्स्टॉलेशन")}</button>
<button type="button" role="tab" id="tab-4" aria-controls="pan-4" aria-selected="false" tabindex="-1">{L("Questions", "सवाल", "प्रश्न")}</button></div>
<div role="tabpanel" id="pan-1" aria-labelledby="tab-1" tabindex="0"><div class="two"><table class="spec"><tbody>{spec_rows}</tbody></table>
<div class="dl"><h3>{L("Downloads", "डाउनलोड", "डाउनलोड")}</h3><span class="dlrow">{ic("doc")}Layout drawing (PDF) {tbc("to add")}</span><span class="dlrow">{ic("doc")}Product brochure (PDF) {tbc("to add")}</span><span class="dlrow">{ic("cube")}Plan view and sizes {tbc("to add")}</span>
<p class="note">Tender buyers often need a drawing and spec sheet before they call. Having these ready shortens the sale.</p></div></div></div>
<div role="tabpanel" id="pan-2" aria-labelledby="tab-2" tabindex="0" hidden><ul class="matlist">{matnote}</ul></div>
<div role="tabpanel" id="pan-3" aria-labelledby="tab-3" tabindex="0" hidden><ol class="dsteps"><li>The cabin is built and finished in the Kamptee factory, with electricals and add-ons fitted.</li><li>It travels by truck from Nagpur. Delivery charges depend on distance {tbc("delivery area and charges")}.</li><li>On site it is lifted into place with a crane on a level base. {tbc("crane: offered or arranged")}</li><li>Power and water are connected by the buyer's electrician and plumber, or on request {tbc()}.</li></ol></div>
<div role="tabpanel" id="pan-4" aria-labelledby="tab-4" tabindex="0" hidden><div class="faq one">{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for _, q, a in pfaq)}</div></div>
</div></section>
<section class="band recent" id="recent" hidden><div class="wrap"><div class="sec-head"><div><h2>{L("Recently viewed", "हाल में देखे", "अलीकडे पाहिलेले")}</h2></div></div><div class="car" data-car><button type="button" class="car-b prev" aria-label="Previous">‹</button><div class="car-track" id="recent-track" tabindex="0" aria-label="Recently viewed"></div><button type="button" class="car-b next" aria-label="Next">›</button></div></div></section>
<div class="pbar" id="pbar"><div class="pbar-t"><b>{L(p["name"])}</b><span data-selsum></span></div><button type="button" class="btn btn-o" data-pd-add>{ic("bag")}{L("Add", "जोड़ें", "जोडा")}</button><button type="button" class="btn btn-wa sq" data-wa="{E(p["name"][0])}" data-sel aria-label="Price on WhatsApp">{ic("wa")}</button></div>
<section class="band"><div class="wrap"><div class="sec-head"><div><h2>{L("Often bought with this", "इसके साथ अक्सर लिया जाता है", "यासोबत अनेकदा घेतले जाते")}</h2></div></div>
<div class="grid">{"".join(card(q) for q in related)}</div></div></section>
{cta_band()}'''
    data = f' data-slug="{p["slug"]}" data-name="{E(p["name"][0])}" data-fam="{p["fam"]}"'
    page(PURL(p["slug"]), f'{p["name"][0]}: Godawari Enterprises (test version)', p["blurb"][0], body, "product", "products.html", forms=True, data=data)


# ---------------------------------------------------------------- industries
def build_industries():
    secs = ""
    for i, (k, icon, n, d, prods) in enumerate(INDUSTRIES):
        secs += f'''<section class="band{" paper" if i % 2 else ""} sector" id="{k}"><div class="wrap"><div class="sector-in">
<div class="s-txt">{ic(icon, ' class="s-ic"')}<h2>{L(n)}</h2><p>{d}</p><div class="chips svc-chips">{"".join(f'<a class="chip dark" href="{SURL(x)}">{L(S[x]["name"])}</a>' for x in IND_SVC[k])}</div><a class="btn btn-o" href="quote.html">{ic("quote")}{L(QUOTE)}</a></div>
<div class="grid g3">{"".join(card(P[s]) for s in prods[:3])}</div></div></div></section>'''
    jump = "".join(f'<a class="chip dark" href="#{k}">{L(n)}</a>' for k, _, n, _, _ in INDUSTRIES)
    body = phead([(None, NAV[2][1])], ("Cabins for every kind of site", "हर तरह की साइट के लिए केबिन", "प्रत्येक प्रकारच्या साइटसाठी केबिन"),
                 ("Pick your industry to see the cabins buyers like you ask for most.", "अपना उद्योग चुनें और देखें कि आप जैसे खरीदार कौन से केबिन लेते हैं।", "तुमचा उद्योग निवडा आणि पाहा तुमच्यासारखे खरेदीदार कोणते केबिन घेतात.")) + f'<div class="wrap jump">{jump}</div>' + secs + cta_band()
    page("industries.html", "Industries: Godawari Enterprises (test version)", "Cabins for construction, factories, highways, banks, events and shops.", body, "industries", "industries.html")


# ---------------------------------------------------------------- projects
def build_projects():
    kinds = [("site-offices", "Site office camp"), ("security-cabins", "Security cabins at a plant gate"), ("portable-toilets", "Toilet blocks for an event"),
             ("labour-camps", "Labour camp for a road project"), ("container-offices", "Container office and store"), ("shops-stalls", "Shop cabins")]
    cards = "".join(f'''<article class="proj" data-fam="{k}"><button type="button" class="ph" data-lb="img/{FAMILIES[k][2]}.svg" data-cap="{E(t)}" aria-label="Open picture: {E(t)}">{art(FAMILIES[k][2], "")}<span class="ill">Sample layout. Real photo to come.</span></button>
<div class="txt"><h3>{t}</h3><dl><dt>Buyer type</dt><dd>{tbc()}</dd><dt>Units</dt><dd>{tbc()}</dd><dt>Site</dt><dd>{tbc()}</dd><dt>Days to deliver</dt><dd>{tbc()}</dd></dl></div></article>''' for k, t in kinds)
    chips = f'<button type="button" class="chip dark on" data-pf="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" class="chip dark" data-pf="{k}" aria-pressed="false">{L(FAMILIES[k][0])}</button>' for k, _ in kinds)
    body = phead([(None, NAV[3][1])], ("Delivered projects", "डिलीवर किए गए प्रोजेक्ट", "डिलिव्हर केलेले प्रोजेक्ट"),
                 ("Each card will show a real job: the photo, the buyer type, how many units, where and how fast. Until photos arrive, drawings hold the places.", "हर कार्ड एक असली काम दिखाएगा: फ़ोटो, खरीदार, यूनिट, जगह और समय।", "प्रत्येक कार्ड एक खरे काम दाखवेल: फोटो, खरेदीदार, युनिट, ठिकाण आणि वेळ.")) + f'''
<section class="band"><div class="wrap">
<div class="notice">{ic("doc")}<p><b>No real projects are shown yet.</b> Buyer names, sites and numbers appear only after Abhi Dada shares the job and the buyer agrees. {tbc("5 jobs with photos to collect")}</p></div>
<div class="chips pf" role="group" aria-label="Filter projects">{chips}</div>
<div class="projects" id="pgrid">{cards}</div>
</div></section>
<dialog id="lb" class="wide lb" aria-label="Picture"><img id="lb-img" src="img/mark.svg" alt="" width="960" height="640"><p id="lb-cap"></p><div class="dlg-acts"><button type="button" class="btn btn-t" data-close>Close</button></div></dialog>
{cta_band()}'''
    page("projects.html", "Projects: Godawari Enterprises (test version)", "Delivered cabin projects by Godawari Enterprises.", body, "projects", "projects.html")


# ---------------------------------------------------------------- about
def build_about():
    mats = "".join(f'<div class="mat"><b>{k}</b><h3>{v[0]}</h3><p>{v[1]}</p></div>' for k, v in MATERIALS.items())
    regs = [("GST", GSTIN, ""), ("IndiaMART TrustSEAL", "Verified seller on IndiaMART", ""), ("Udyam (MSME)", tbc(), ""), ("GeM seller", tbc(), ""), ("ISO certification", tbc(), "")]
    body = phead([(None, ("About", "हमारे बारे में", "आमच्याबद्दल"))], ("A cabin maker in Kamptee, Nagpur", "कामठी, नागपुर का केबिन निर्माता", "कामठी, नागपूरचा केबिन निर्माता"),
                 ("Godawari Enterprises designs and fabricates portable cabins, toilets, security cabins and container offices, and sends them by road to sites across India.", "Godawari Enterprises पोर्टेबल केबिन, टॉयलेट, सिक्योरिटी केबिन और कंटेनर ऑफिस बनाता है और सड़क से पूरे भारत में भेजता है।", "Godawari Enterprises पोर्टेबल केबिन, टॉयलेट, सिक्युरिटी केबिन आणि कंटेनर ऑफिस बनवते आणि रस्त्याने संपूर्ण भारतात पाठवते.")) + f'''
<section class="band"><div class="wrap split">
<div><h2>{L("What we do", "हम क्या करते हैं", "आम्ही काय करतो")}</h2>
<p class="lead2">Every cabin is drawn, cut, welded, painted and fitted out in our own workshop, so the size, layout and add-ons follow the buyer's site, not a catalogue.</p>
<p class="mr-quote" lang="mr">“{SERVICE_INTRO_MR}”</p>
<ol class="svc-list">{"".join(f'<li><a href="{SURL(s["k"])}">{L(s["name"])}</a></li>' for s in SERVICES)}</ol>
<ul class="ticks"><li>{ic("check")}Custom sizes and layouts, with a drawing before work starts</li><li>{ic("check")}MS, GI, FRP and ACP builds under one roof</li><li>{ic("check")}Electricals, AC, furniture and washrooms fitted in the factory</li><li>{ic("check")}GST invoice with every order</li></ul>
<p class="note">Year founded, team size and factory story {tbc()}</p></div>
<div class="slot tall">{L("Factory photo or short video to come", "फ़ैक्ट्री फ़ोटो या वीडियो आना है", "फॅक्टरी फोटो किंवा व्हिडिओ येणार")}</div>
</div></section>
<section class="band paper"><div class="wrap"><div class="sec-head"><div><h2>{L("Four materials, one workshop", "चार मटेरियल, एक वर्कशॉप", "चार मटेरियल, एक वर्कशॉप")}</h2><p>Which one suits your site depends on how long it stays and how often it moves.</p></div></div><div class="mats">{mats}</div></div></section>
<section class="band"><div class="wrap"><div class="figs">
<div><span class="fig">{tbc()}</span><p>Factory area</p></div><div><span class="fig">{tbc()}</span><p>Cabins a month</p></div><div><span class="fig">{tbc()}</span><p>Years in business</p></div><div><span class="fig">{tbc()}</span><p>States delivered to</p></div></div>
<p class="note center">These four figures go here once Abhi Dada confirms them. No number is shown until it is real.</p></div></section>
<section class="band paper"><div class="wrap split">
<div><h2>{L("Registrations", "रजिस्ट्रेशन", "नोंदणी")}</h2><table class="spec"><tbody>{"".join(f"<tr><th scope=row>{a}</th><td>{b}</td></tr>" for a, b, _ in regs)}</tbody></table></div>
<div><h2>{L("Visit the factory", "फ़ैक्ट्री देखें", "फॅक्टरी पाहा")}</h2><p class="lead2">See cabins being built and check the finish before you order.</p>
<div class="contact-line">{ic("pin")}<span>{ADDRESS}</span></div><div class="contact-line">{ic("clock")}<span>Mon to Sat, 9 am to 7 pm {tbc()}</span></div>
<div class="row-btns"><a class="btn btn-o" href="quote.html#visit">{L("Book a visit", "विज़िट बुक करें", "भेट बुक करा")}</a><button type="button" class="btn btn-wa" data-wa="Factory visit">{ic("wa")}WhatsApp</button></div></div>
</div></section>
<section class="band reach"><div class="wrap"><div><h2>{L("Why Nagpur works for delivery", "डिलीवरी के लिए नागपुर क्यों", "डिलिव्हरीसाठी नागपूर का")}</h2><p class="lead2">Nagpur is close to the geographic centre of India, on the main north to south and east to west highways, so a truck from Kamptee reaches most of central India within a day or two.</p><p class="note">Delivery area and charges {tbc()}</p></div><div>{art("map", "Schematic map: Nagpur at the centre with routes to nearby cities", 560, 560)}</div></div></section>
{cta_band()}'''
    page("about.html", "About and factory: Godawari Enterprises (test version)", "About Godawari Enterprises and its factory in Kamptee, Nagpur.", body, "about", "about.html")


# ---------------------------------------------------------------- tenders
def build_tenders():
    body = phead([(None, ("Tenders", "टेंडर", "टेंडर"))], ("Tenders and government supply", "टेंडर और सरकारी सप्लाई", "टेंडर आणि सरकारी पुरवठा"),
                 ("Departments, PSUs and their contractors need site offices, toilets and camps fast. This page puts everything a bid needs in one place.", "सरकारी विभाग, PSU और उनके ठेकेदारों को जल्दी साइट ऑफिस, टॉयलेट और कैंप चाहिए।", "सरकारी विभाग, PSU आणि त्यांच्या कंत्राटदारांना लवकर साइट ऑफिस, टॉयलेट आणि कॅम्प हवे असतात.")) + f'''
<section class="band"><div class="wrap"><div class="inds">
<div class="ind">{ic("doc")}<div><h3>Registrations</h3><p>GST {GSTIN}. Udyam (MSME), GeM seller ID and ISO {tbc()}</p></div></div>
<div class="ind">{ic("camp")}<div><h3>Complete project camps</h3><p>Site offices, labour camps, toilet blocks, security cabins and stores for highway, metro, mining and power projects.</p></div></div>
<div class="ind">{ic("mail")}<div><h3>Tender desk</h3><p>One contact for bid documents, technical questions and samples. Contact person {tbc()}</p></div></div>
</div></div></section>
<section class="band paper"><div class="wrap split">
<div><h2>Documents for bids</h2><p class="lead2">Ready to send with a bid or a vendor registration.</p>
<div class="dl"><span class="dlrow">{ic("doc")}Company profile (PDF) {tbc("to add")}</span><span class="dlrow">{ic("doc")}GST certificate {tbc("to add")}</span><span class="dlrow">{ic("doc")}Udyam certificate {tbc("to add")}</span><span class="dlrow">{ic("cube")}Standard drawings and spec sheets {tbc("to add")}</span></div></div>
<div><h2>Past supply</h2><p class="lead2">A list of departments and contractors supplied, with order sizes, goes here once confirmed and cleared for sharing.</p><div class="slot">{tbc("past supply list to collect")}</div></div>
</div></section>
<section class="cta-band"><div class="wrap"><div><h2>Send the tender or BOQ</h2><p>Share the tender number or bill of quantities and get a technical and price offer.</p></div><div class="ctas"><a class="btn btn-o" href="quote.html#tender">{ic("quote")}Request a tender quote</a><button type="button" class="btn btn-wa" data-wa="Tender enquiry">{ic("wa")}WhatsApp</button></div></div></section>'''
    page("tenders.html", "Tenders and government: Godawari Enterprises (test version)", "Tender and government supply of cabins and site camps.", body, "tenders", "tenders.html")


# ---------------------------------------------------------------- faq
def build_faq():
    groups = []
    for g, q, a in FAQS:
        if g not in groups:
            groups.append(g)
    secs = "".join(f'<section class="fgroup" aria-label="{g}"><h2>{g}</h2><div class="faq one">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for gg, q, a in FAQS if gg == g) + '</div></section>' for g in groups)
    body = phead([(None, ("Questions", "सवाल", "प्रश्न"))], ("Questions buyers ask", "खरीदारों के सवाल", "खरेदीदारांचे प्रश्न"),
                 ("Answers are drafts for Abhi Dada to confirm.", "जवाब ड्राफ़्ट हैं, पक्के होने बाकी हैं।", "उत्तरे ड्राफ्ट आहेत, नक्की व्हायची आहेत.")) + f'''
<section class="band"><div class="wrap narrow">
<div class="search big"><label class="sr" for="fq">Search questions</label>{ic("filter", ' class="i20"')}<input id="fq" type="search" autocomplete="off" {ph("Search questions", "सवाल खोजें", "प्रश्न शोधा")}></div>
<p class="res" id="fq-res" aria-live="polite"></p>
{secs}
<div class="notice">{ic("wa")}<p>Didn't find it? <button type="button" class="linkbtn" data-wa="Question">Ask on WhatsApp</button> or <a href="contact.html">send a message</a>.</p></div>
</div></section>'''
    page("faq.html", "Questions: Godawari Enterprises (test version)", "Answers to common questions about portable cabins.", body, "faq", forms=True)


# ---------------------------------------------------------------- contact
def build_contact():
    body = phead([(None, NAV[5][1])], ("Talk to Godawari", "Godawari से बात करें", "Godawari शी बोला"),
                 ("WhatsApp is the fastest. You can also call, send a message here or visit the factory.", "WhatsApp सबसे तेज़ है। आप कॉल कर सकते हैं, यहाँ मैसेज भेज सकते हैं या फ़ैक्ट्री आ सकते हैं।", "WhatsApp सर्वात जलद आहे. तुम्ही कॉल करू शकता, इथे मेसेज पाठवू शकता किंवा फॅक्टरीला भेट देऊ शकता.")) + f'''
<div class="wrap qlayout">
<form class="form card" id="cform" novalidate aria-labelledby="cf-h">
<h2 id="cf-h">{L("Send a message", "मैसेज भेजें", "मेसेज पाठवा")}</h2>
<div class="two-col"><div class="fld"><label for="c-name">{L("Your name", "आपका नाम", "तुमचे नाव")}</label><input id="c-name" autocomplete="name" required aria-describedby="c-name-e"><p class="err" id="c-name-e"></p></div>
<div class="fld"><label for="c-mob">{L("Mobile number", "मोबाइल नंबर", "मोबाइल नंबर")}</label><input id="c-mob" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="c-mob-h c-mob-e" {ph("10-digit mobile", "10 अंकों का मोबाइल", "10 अंकी मोबाइल")}><p class="hint" id="c-mob-h">{L("WhatsApp number if you have one.", "हो सके तो WhatsApp नंबर।", "शक्य असल्यास WhatsApp नंबर.")}</p><p class="err" id="c-mob-e"></p></div></div>
<div class="fld"><label for="c-topic">{L("About", "विषय", "विषय")}</label><select id="c-topic"><option>Price or quote</option><option>An order I placed</option><option>Factory visit</option><option>Tender or government supply</option><option>Something else</option></select></div>
<div class="fld"><label for="c-msg">{L("Message", "मैसेज", "मेसेज")}</label><textarea id="c-msg" required aria-describedby="c-msg-e" {ph("What do you need, and where?", "आपको क्या चाहिए और कहाँ?", "तुम्हाला काय आणि कुठे हवे आहे?")}></textarea><p class="err" id="c-msg-e"></p></div>
<div class="actions"><button class="btn btn-o" type="submit">{L("Send message", "मैसेज भेजें", "मेसेज पाठवा")}</button><button type="button" class="btn btn-wa" data-wa="Message" data-from="cform">{ic("wa")}{L("Send on WhatsApp instead", "WhatsApp पर भेजें", "WhatsApp वर पाठवा")}</button></div>
<div class="thanks" id="c-ok" role="status" tabindex="-1" hidden><b>{L("Message ready.", "मैसेज तैयार है।", "मेसेज तयार आहे.")}</b> Test version: nothing was sent. On the live site this goes to Godawari's sales team and an instant WhatsApp reply confirms it.</div>
</form>
<aside class="side">
<div class="card dark"><h3>{L("Faster on WhatsApp", "WhatsApp पर जल्दी", "WhatsApp वर लवकर")}</h3><p>Send a photo or rough sketch and your site location, and a person from sales replies. {tbc("reply time")}</p><button type="button" class="btn btn-wa full" data-wa="General enquiry">{ic("wa")}{L("Chat on WhatsApp", "WhatsApp पर चैट करें", "WhatsApp वर चॅट करा")}</button></div>
<div class="card"><h3>{L("Contact", "संपर्क", "संपर्क")}</h3>
<div class="contact-line">{ic("phone")}<span><b>Call and WhatsApp</b><br>{PHONE_SHOW} {tbc()}</span></div>
<div class="contact-line">{ic("mail")}<span><b>Email</b><br>{tbc("address to add")}</span></div>
<div class="contact-line">{ic("pin")}<span><b>Factory</b><br>{ADDRESS}</span></div>
<div class="contact-line">{ic("clock")}<span><b>Hours</b><br>Mon to Sat, 9 am to 7 pm {tbc()}</span></div></div>
<div class="mapbox">{art("map", "Schematic map: Nagpur at the centre with routes to nearby cities", 560, 560)}<p class="note">Schematic. A Google Maps pin goes here on the live site.</p></div>
</aside></div>'''
    page("contact.html", "Contact: Godawari Enterprises (test version)", "Call, WhatsApp or visit Godawari Enterprises in Kamptee, Nagpur.", body, "contact", "contact.html", forms=True)


# ---------------------------------------------------------------- quote
def build_quote():
    tiles = "".join(f'<label class="ptile"><input class="sr" type="radio" name="ptype" id="pt-{s["k"]}" value="{s["k"]}" data-name="{E(s["name"][0])}">{art(s["art"], "")}<span>{L(s["name"])}</span></label>' for s in SERVICES)
    tiles += f'<label class="ptile"><input class="sr" type="radio" name="ptype" id="pt-other" value="other" data-name="Not sure yet"><div class="unsure">?</div><span>{L("Not sure yet", "अभी तय नहीं", "अजून ठरले नाही")}</span></label>'
    sizes = '<option value="As per drawing" data-t-en="As per drawing or BOQ" data-t-hi="ड्रॉइंग या BOQ के अनुसार" data-t-mr="ड्रॉइंग किंवा BOQ नुसार">As per drawing or BOQ</option>' + "".join(f"<option>{s}</option>" for s in ["10 ft", "20 ft", "30 ft", "40 ft"]) + '<option value="Custom size" data-t-en="Custom size" data-t-hi="कस्टम साइज़" data-t-mr="कस्टम साइज">Custom size</option><option value="Not sure" data-t-en="Not sure" data-t-hi="तय नहीं" data-t-mr="ठरले नाही">Not sure</option>'
    mats = "".join(f'<label><input class="sr" type="radio" name="qmat" id="qm-{m}" value="{m}">{m}</label>' for m in ["MS", "GI", "FRP", "ACP", "Not sure"])
    adds = "".join(f'<label><input type="checkbox" id="qa-{i}" value="{a}">{a}</label>' for i, a in enumerate(["Electrical fitting", "Split AC", "Furniture", "Washroom", "Insulated walls", "Transport to site"]))
    steps = [("What you need", "क्या चाहिए", "काय हवे"), ("Size and options", "साइज़ और विकल्प", "साइज आणि पर्याय"), ("Site and date", "साइट और तारीख़", "साइट आणि तारीख"), ("Your details", "आपकी जानकारी", "तुमची माहिती"), ("Check and send", "जाँचें और भेजें", "तपासा आणि पाठवा")]
    prog = "".join(f'<li><button type="button" data-go="{i + 1}" disabled><span class="pn">{i + 1}</span><span class="pt">{L(s)}</span></button></li>' for i, s in enumerate(steps))
    body = phead([(None, QUOTE)], ("Get a drawing and price", "ड्रॉइंग और कीमत पाएँ", "ड्रॉइंग आणि किंमत मिळवा"),
                 ("Five short steps, about a minute. You can also skip the form and WhatsApp or call.", "पाँच छोटे स्टेप, लगभग एक मिनट। चाहें तो सीधे WhatsApp या कॉल करें।", "पाच छोटे स्टेप, सुमारे एक मिनिट. हवे तर थेट WhatsApp किंवा कॉल करा.")) + f'''
<div class="wrap qlayout">
<form class="form" id="qform" novalidate aria-label="Quote request">
<ol class="progress" id="prog">{prog}</ol>
<p class="sr" id="q-live" aria-live="polite"></p>

<fieldset class="qstep" data-step="1"><legend><h2>{L(steps[0])}</h2></legend>
<div class="qcart" id="qcart" hidden><h3>{ic("bag")}{L("From your enquiry list", "आपकी पूछताछ सूची से", "तुमच्या चौकशी यादीतून")}</h3><ul id="qcart-list"></ul><button type="button" class="linkbtn" data-open-cart>{L("Change the list", "सूची बदलें", "यादी बदला")}</button></div>
<p class="err" id="pt-e"></p><div class="ptiles" role="radiogroup" aria-label="What do you need" aria-describedby="pt-e">{tiles}</div>
<div class="fld"><label for="q-prod">{L("A particular product? (optional)", "कोई ख़ास प्रोडक्ट? (वैकल्पिक)", "एखादे विशिष्ट प्रॉडक्ट? (ऐच्छिक)")}</label><input id="q-prod" {ph("For example 20 ft portable office cabin", "जैसे 20 फ़ुट पोर्टेबल ऑफिस केबिन", "उदा. 20 फूट पोर्टेबल ऑफिस केबिन")}></div>
</fieldset>

<fieldset class="qstep" data-step="2" hidden><legend><h2>{L(steps[1])}</h2></legend>
<div class="two-col"><div class="fld"><label for="q-size">{L("Size", "साइज़", "साइज")}</label><select id="q-size">{sizes}</select></div>
<div class="fld"><label for="q-qty">{L("Quantity", "संख्या", "संख्या")}</label><input id="q-qty" type="number" inputmode="numeric" min="1" max="500" value="1" aria-describedby="q-qty-e"><p class="err" id="q-qty-e"></p></div></div>
<div class="fld" id="q-custom-wrap" hidden><label for="q-custom">{L("Your size (length × width × height)", "आपका साइज़ (लंबाई × चौड़ाई × ऊँचाई)", "तुमचा साइज (लांबी × रुंदी × उंची)")}</label><input id="q-custom" aria-describedby="q-custom-e" {ph("For example 24 × 10 × 9 ft", "जैसे 24 × 10 × 9 फ़ुट", "उदा. 24 × 10 × 9 फूट")}><p class="err" id="q-custom-e"></p></div>
<div class="fld"><span class="lab" id="qm-l">{L("Material", "मटेरियल", "मटेरियल")}</span><div class="seg" role="radiogroup" aria-labelledby="qm-l">{mats}</div></div>
<div class="fld"><span class="lab" id="qa-l">{L("Add-ons (optional)", "ऐड-ऑन (वैकल्पिक)", "ॲड-ऑन (ऐच्छिक)")}</span><div class="addons" role="group" aria-labelledby="qa-l">{adds}</div></div>
<div class="fld"><span class="lab" id="qb-l">{L("Buy or rent", "खरीदें या किराया", "खरेदी किंवा भाडे")}</span><div class="seg" role="radiogroup" aria-labelledby="qb-l"><label class="on"><input class="sr" type="radio" name="qbuy" id="qb-buy" value="Buy" checked>{L("Buy", "खरीदें", "खरेदी")}</label><label><input class="sr" type="radio" name="qbuy" id="qb-rent" value="Rent">{L("Rent", "किराया", "भाडे")}</label><label><input class="sr" type="radio" name="qbuy" id="qb-ns" value="Not sure">{L("Not sure", "तय नहीं", "ठरले नाही")}</label></div><p class="hint">Renting {tbc()}</p></div>
</fieldset>

<fieldset class="qstep" data-step="3" hidden><legend><h2>{L(steps[2])}</h2></legend>
<div class="two-col"><div class="fld"><label for="q-city">{L("Site location (city or district)", "साइट का स्थान (शहर या ज़िला)", "साइटचे ठिकाण (शहर किंवा जिल्हा)")}</label><input id="q-city" autocomplete="address-level2" required aria-describedby="q-city-h q-city-e" {ph("For example Chandrapur", "जैसे चंद्रपुर", "उदा. चंद्रपूर")}><p class="hint" id="q-city-h">{L("Helps work out delivery.", "डिलीवरी तय करने में मदद करता है।", "डिलिव्हरी ठरवायला मदत होते.")}</p><p class="err" id="q-city-e"></p></div>
<div class="fld"><label for="q-pin">{L("PIN code (optional)", "पिन कोड (वैकल्पिक)", "पिन कोड (ऐच्छिक)")}</label><input id="q-pin" inputmode="numeric" maxlength="6" autocomplete="postal-code" aria-describedby="q-pin-e"><p class="err" id="q-pin-e"></p></div></div>
<div class="two-col"><div class="fld"><label for="q-date">{L("Needed by (optional)", "कब तक चाहिए (वैकल्पिक)", "कधीपर्यंत हवे (ऐच्छिक)")}</label><input id="q-date" type="date" aria-describedby="q-date-e"><p class="err" id="q-date-e"></p></div>
<div class="fld"><span class="lab" id="qc-l">{L("Crane access on site", "साइट पर क्रेन पहुँच", "साइटवर क्रेन पोहोच")}</span><div class="seg" role="radiogroup" aria-labelledby="qc-l"><label><input class="sr" type="radio" name="qcrane" id="qc-y" value="Yes">{L("Yes", "हाँ", "हो")}</label><label><input class="sr" type="radio" name="qcrane" id="qc-n" value="No">{L("No", "नहीं", "नाही")}</label><label class="on"><input class="sr" type="radio" name="qcrane" id="qc-ns" value="Not sure" checked>{L("Not sure", "तय नहीं", "ठरले नाही")}</label></div></div></div>
<div class="fld"><label for="q-note">{L("Anything else (layout, use, site access)", "और कुछ (लेआउट, उपयोग, साइट तक रास्ता)", "आणखी काही (लेआउट, वापर, साइटपर्यंत रस्ता)")}</label><textarea id="q-note" {ph("For example two site offices with AC and one toilet block", "जैसे AC वाले दो साइट ऑफिस और एक टॉयलेट ब्लॉक", "उदा. AC असलेले दोन साइट ऑफिस आणि एक टॉयलेट ब्लॉक")}></textarea></div>
</fieldset>

<fieldset class="qstep" data-step="4" hidden><legend><h2>{L(steps[3])}</h2></legend>
<div class="two-col"><div class="fld"><label for="q-name">{L("Your name", "आपका नाम", "तुमचे नाव")}</label><input id="q-name" autocomplete="name" required aria-describedby="q-name-e"><p class="err" id="q-name-e"></p></div>
<div class="fld"><label for="q-mob">{L("Mobile number", "मोबाइल नंबर", "मोबाइल नंबर")}</label><input id="q-mob" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="q-mob-h q-mob-e" {ph("10-digit mobile", "10 अंकों का मोबाइल", "10 अंकी मोबाइल")}><p class="hint" id="q-mob-h">{L("The drawing and price come here on WhatsApp.", "ड्रॉइंग और कीमत यहीं WhatsApp पर आएगी।", "ड्रॉइंग आणि किंमत इथेच WhatsApp वर येईल.")}</p><p class="err" id="q-mob-e"></p></div></div>
<div class="two-col"><div class="fld"><label for="q-co">{L("Company (optional)", "कंपनी (वैकल्पिक)", "कंपनी (ऐच्छिक)")}</label><input id="q-co" autocomplete="organization"></div>
<div class="fld"><label for="q-mail">{L("Email (optional)", "ईमेल (वैकल्पिक)", "ईमेल (ऐच्छिक)")}</label><input id="q-mail" type="email" autocomplete="email" aria-describedby="q-mail-e"><p class="err" id="q-mail-e"></p></div></div>
<div class="fld"><span class="lab" id="qr-l">{L("How should we reply?", "हम कैसे जवाब दें?", "आम्ही कसे उत्तर द्यावे?")}</span><div class="seg" role="radiogroup" aria-labelledby="qr-l"><label class="on"><input class="sr" type="radio" name="qreply" id="qr-wa" value="WhatsApp" checked>WhatsApp</label><label><input class="sr" type="radio" name="qreply" id="qr-call" value="Call">{L("Call", "कॉल", "कॉल")}</label><label><input class="sr" type="radio" name="qreply" id="qr-mail" value="Email">Email</label></div></div>
</fieldset>

<fieldset class="qstep" data-step="5" hidden><legend><h2>{L(steps[4])}</h2></legend>
<dl class="review" id="review"></dl>
<p class="hint">Test version: pressing Send shows the confirmation only. Nothing leaves this page.</p>
</fieldset>

<div class="actions wiz"><button type="button" class="btn btn-g" id="q-back" hidden>{L("Back", "पीछे", "मागे")}</button><button type="button" class="btn btn-t" id="q-next">{L("Next", "आगे", "पुढे")} {ic("arrow")}</button><button type="submit" class="btn btn-o" id="q-send" hidden>{ic("quote")}{L("Send request", "रिक्वेस्ट भेजें", "रिक्वेस्ट पाठवा")}</button></div>
<div class="done" id="q-done" hidden tabindex="-1"><h2>{L("Request ready", "रिक्वेस्ट तैयार", "रिक्वेस्ट तयार")}</h2><p>Test version: nothing was sent. On the live site this lands in Godawari's lead list and an instant WhatsApp reply confirms it with a reference number.</p><p>Test reference: <b id="q-ref"></b></p>
<div class="row-btns"><button type="button" class="btn btn-wa" data-wa="Quote request" data-from="qform">{ic("wa")}{L("Send it on WhatsApp", "WhatsApp पर भेजें", "WhatsApp वर पाठवा")}</button><button type="button" class="btn btn-g" id="q-again">{L("Start a new request", "नई रिक्वेस्ट", "नवी रिक्वेस्ट")}</button></div></div>
</form>
<aside class="side">
<div class="card dark"><h3>{L("Faster on WhatsApp", "WhatsApp पर जल्दी", "WhatsApp वर लवकर")}</h3><p>Send a photo or rough sketch and your site location. {tbc("reply time")}</p><button type="button" class="btn btn-wa full" data-wa="Quote request" data-from="qform">{ic("wa")}{L("Send what I've filled on WhatsApp", "भरा हुआ WhatsApp पर भेजें", "भरलेले WhatsApp वर पाठवा")}</button></div>
<div class="card"><h3>{L("What happens next", "आगे क्या होगा", "पुढे काय होईल")}</h3><ol class="dsteps"><li>Sales checks your size and site.</li><li>You get a layout drawing and written price {tbc("time to quote")}.</li><li>You approve, and fabrication starts.</li></ol></div>
<div class="card"><div class="contact-line">{ic("phone")}<span><b>Call</b><br><button type="button" class="linkbtn" data-call>{PHONE_SHOW}</button></span></div><div class="contact-line">{ic("pin")}<span><b>Factory</b><br>Kamptee, Nagpur</span></div></div>
</aside></div>'''
    page("quote.html", "Get a quote: Godawari Enterprises (test version)", "Request a drawing and price for a portable cabin.", body, "quote", forms=True)


def build_guides():
    secs = ""
    for n, (k, t, d, table) in enumerate(GUIDES):
        inner = ""
        if table:
            inner = '<div class="scroll"><table class="spec cmpt"><thead><tr><th></th><th scope="col">PEB steel building</th><th scope="col">Brick and concrete</th></tr></thead><tbody>' + "".join(f"<tr><th scope=row>{a}</th><td>{x}</td><td>{y}</td></tr>" for a, x, y in table) + "</tbody></table></div>"
        else:
            inner = '<ul class="ticks">' + "".join(f"<li>{ic('check')}{x}</li>" for x in GUIDE_LISTS[k]) + "</ul>"
        secs += f'<section class="gsec" id="{k}"><span class="gnum">{n + 1:02d}</span><h2>{t}</h2><p class="lead2">{d}</p>{inner}</section>'
    toc = "".join(f'<a class="chip dark" href="#{k}">{t}</a>' for k, t, _, _ in GUIDES)
    body = phead([(None, GUIDE_T)], GUIDE_T, ("Plain answers to the questions buyers ask before ordering a steel building or cabin. General guidance; your drawing and quote set the exact details.", "स्टील बिल्डिंग या केबिन ऑर्डर करने से पहले के सवालों के सीधे जवाब।", "स्टील बिल्डिंग किंवा केबिन ऑर्डर करण्याआधीच्या प्रश्नांची सोपी उत्तरे.")) + f'''
<section class="band"><div class="wrap narrow"><div class="chips toc">{toc}</div>{secs}
{calc()}
</div></section>{cta_band()}'''
    page("guides.html", "Buyer guides: Godawari Enterprises (test version)", "Guides on PEB buildings, cabin materials, site preparation, labour camps and care.", body, "guides", forms=True)


def build_404():
    body = f'''<section class="band nf"><div class="wrap"><img src="img/security-cabin.svg" alt="" width="320" height="213"><h1>This page isn't here</h1><p class="lead2">The link may be old. Try the products page or ask on WhatsApp.</p><div class="row-btns"><a class="btn btn-t" href="products.html">Products</a><a class="btn btn-o" href="index.html">Home</a></div></div></section>'''
    page("404.html", "Page not found: Godawari Enterprises (test version)", "Page not found.", body, "404")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    css = open(os.path.join(HERE, "base.css")).read() + "\n" + open(os.path.join(HERE, "extra.css")).read()
    open(os.path.join(OUT, "site.css"), "w").write(css)
    shutil.copy(os.path.join(HERE, "site.js"), os.path.join(OUT, "js", "site.js"))
    open(os.path.join(OUT, "robots.txt"), "w").write("# Test version: keep out of search engines\nUser-agent: *\nDisallow: /\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    import json
    pj = {p["slug"]: dict(n=p["name"], f=FAMILIES[p["fam"]][0], fam=p["fam"], mat=p["mat"], size=p["size"], art=p["art"], b=p["blurb"],
                         sizes=p["sizes"], sel=p["sel"], mats=p["mats"], u=PURL(p["slug"])) for p in PRODUCTS}
    open(os.path.join(OUT, "js", "products.js"), "w").write("/* Product data for the enquiry list and quick view (built from data.py) */\nwindow.GW_P = " + json.dumps(pj, ensure_ascii=False) + ";\nwindow.GW_F2S = " + json.dumps(F2S) + ";\n")
    build_home(); build_products(); [build_product(p) for p in PRODUCTS]
    build_services(); [build_service(s) for s in SERVICES]
    build_guides()
    build_industries(); build_projects(); build_about(); build_tenders(); build_faq(); build_contact(); build_quote(); build_404()
    print("built", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")
