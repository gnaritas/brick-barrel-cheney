#!/usr/bin/env python3
"""gen_pages.py — single-source template-v2 generator for Brick & Barrel Sports Bar &
Craft Kitchen, Cheney KS (t_3b1d1445, built 2026-12-02).
Emits all 10 html files + sitemap + robots. Facts ONLY from the card sources:
kansas.com Denise Neil 2026-11-16 + kansas.com roundup 2026-12-01 + shop FB page.
Clone-source pattern: ortaya-coffee-matcha (header/footer single-source, per-page meta/OG/JSON-LD)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://brick-barrel-cheney-demo.up.railway.app"
BUILT = "2026-12-02"
NAME = "Brick &amp; Barrel Sports Bar &amp; Craft Kitchen"
NAME_APOS = "Brick & Barrel Sports Bar & Craft Kitchen"
FB = "https://www.facebook.com/profile.php?id=61594878643068"
EMAIL = "bricknbarrel1898@gmail.com"

MAP_SRC = "https://www.google.com/maps?q=213%20N%20Main%20St,%20Cheney,%20KS%2067036&amp;output=embed"
MAP_IFRAME = ('<iframe src="' + MAP_SRC + '" '
              'title="Map showing Brick &amp; Barrel Sports Bar &amp; Craft Kitchen at 213 N Main St in Cheney, Kansas"></iframe>')

HEADER = '''<header class="site">
  <div class="bar wrap">
    <a class="brand" href="/">
      <svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#1b1613"/><circle cx="20" cy="20" r="14.5" fill="#a3402c" stroke="#d99b2e" stroke-width="2"/><rect x="5.2" y="13.4" width="29.6" height="3.2" rx="1.6" fill="#d99b2e"/><rect x="5.2" y="23.4" width="29.6" height="3.2" rx="1.6" fill="#d99b2e"/><circle cx="20" cy="20" r="4.4" fill="#f4eee1"/><path d="M13.2 6.4 q2.2 -2.2 0 -4.4 M26.8 6.4 q-2.2 -2.2 0 -4.4" stroke="#d99b2e" stroke-width="1.5" fill="none" stroke-linecap="round" opacity=".85"/></svg>
      <span><span class="bname">Brick &amp; Barrel</span><span class="bsub">Sports Bar &amp; Craft Kitchen &middot; Cheney KS</span></span>
    </a>
    <nav class="top">
      <a href="/menu">Menu</a>
      <a href="/watch-the-game">Watch</a>
      <a href="/draft-bar">Beers</a>
      <a href="/story">Story</a>
      <a href="/contact">Visit</a>
    </nav>
  </div>
</header>'''

FOOTER = '''<footer class="site">
  <div class="wrap">
    <div class="wave"></div>
    <div class="footgrid">
      <div>
        <div class="bname">Brick &amp; Barrel Sports Bar &amp; Craft Kitchen</div>
        <p>A rustic sports bar and craft kitchen — exposed brick, tables built from whiskey barrels, and a wall of 75-inch screens.</p>
        <p>213 N Main St, Cheney, KS 67036.<br>
        <a href="mailto:bricknbarrel1898@gmail.com">bricknbarrel1898@gmail.com</a></p>
      </div>
      <div>
        <p class="fhead">Opening</p>
        <p>Planned for December 2026.<br>
        Follow along on <a href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Facebook</a> for the opening-night announcement.</p>
      </div>
      <div>
        <p class="fhead">Pages</p>
        <p><a href="/menu">Opening menu</a><br>
        <a href="/share-plates">Share plates &amp; dips</a><br>
        <a href="/draft-bar">Draft bar</a><br>
        <a href="/watch-the-game">Watch the game</a><br>
        <a href="/story">The 1898 building</a><br>
        <a href="/contact">Visit &amp; contact</a><br>
        <a href="/privacy">Privacy</a></p>
      </div>
    </div>
    <p class="footline">Brick &amp; Barrel Sports Bar &amp; Craft Kitchen &middot; Cheney, Kansas</p>
  </div>
</footer>'''

PROVIDER = {"@type": "BarOrPub", "name": NAME_APOS,
            "address": {"@type": "PostalAddress", "streetAddress": "213 N Main St",
                        "addressLocality": "Cheney", "addressRegion": "KS",
                        "postalCode": "67036", "addressCountry": "US"}}

def head(title, desc, canonical, og_title, og_desc, ld_blocks, main):
    ld = "".join('<script type="application/ld+json">\n' + blk + '\n</script>\n' for blk in ld_blocks)
    return ('<!DOCTYPE html>\n<!-- BUILT-' + BUILT + ' -->\n<html lang="en">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="robots" content="noindex, nofollow">\n'
            '<title>' + title + '</title>\n'
            '<meta name="description" content="' + desc + '">\n'
            '<link rel="canonical" href="' + ORIGIN + canonical + '">\n'
            '<link rel="icon" type="image/svg+xml" href="/favicon.svg">\n'
            '<meta property="og:type" content="website">\n'
            '<meta property="og:site_name" content="Brick &amp; Barrel Sports Bar &amp; Craft Kitchen">\n'
            '<meta property="og:title" content="' + og_title + '">\n'
            '<meta property="og:description" content="' + og_desc + '">\n'
            '<meta property="og:url" content="' + ORIGIN + canonical + '">\n'
            '<meta property="og:image" content="' + ORIGIN + '/og.png">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            '<link rel="stylesheet" href="/style.css">\n'
            + ld + '</head>\n<body>\n'
            '<a class="skip" href="#main">Skip to main content</a>\n'
            + HEADER + '\n<main id="main">\n' + main + '\n</main>\n'
            + FOOTER + '\n</body>\n</html>\n')

def crumb(b):
    return '<p class="crumbs"><a href="/">Home</a> &middot; ' + b + '</p>'

def bld(name, pos2):
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": ORIGIN + "/" + pos2}]}, ensure_ascii=False)

def service_ld(sname, stype, sdesc, canonical):
    return json.dumps({"@context": "https://schema.org", "@type": "Service", "name": sname,
                       "serviceType": stype, "description": sdesc, "provider": PROVIDER,
                       "areaServed": {"@type": "City", "name": "Cheney",
                                      "address": {"@type": "PostalAddress", "addressLocality": "Cheney",
                                                  "addressRegion": "KS", "postalCode": "67036", "addressCountry": "US"}},
                       "url": ORIGIN + canonical}, ensure_ascii=False)

MAPBAND = '''
<section class="band dark">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>
      <div class="infocard">
        <h3>Find the corner of N Main</h3>
        <dl>
          <dt>Address</dt><dd>213 N Main St<br>Cheney, KS 67036 — downtown Cheney, twenty miles west of Wichita</dd>
          <dt>Opening</dt><dd>December 2026 (planned)</dd>
          <dt>Email</dt><dd><a href="mailto:bricknbarrel1898@gmail.com">bricknbarrel1898@gmail.com</a></dd>
          <dt>Find online</dt><dd><a href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Facebook</a></dd>
        </dl>
      </div>
    </div>
  </div>
</section>
'''

pages = {}

# ============================== index.html ==============================
hero_art = '''
      <div class="hero-art" aria-hidden="true">
        <svg viewBox="0 0 420 420" role="img" aria-label="Illustration of a whiskey barrel, a pint of amber beer with foam, and a football">
          <defs>
            <linearGradient id="beer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efc06a"/><stop offset="1" stop-color="#b9770f"/></linearGradient>
          </defs>
          <g transform="rotate(-18 92 88)">
            <ellipse cx="92" cy="88" rx="46" ry="30" fill="#f4eee1" stroke="#2b2320" stroke-width="5"/>
            <path d="M70 76 h44 M74 100 h36 M86 66 v44" stroke="#a3402c" stroke-width="5" stroke-linecap="round" fill="none"/>
          </g>
          <path d="M120 118 q10 -14 26 -14 h118 q16 0 26 14 12 26 12 128 0 102 -12 128 -10 14 -26 14 h-118 q-16 0 -26 -14 -12 -26 -12 -128 0 -102 12 -128 z" fill="#8a5a33" stroke="#2b2320" stroke-width="7"/>
          <path d="M158 104 v282 M196 100 v290 M234 100 v290 M272 104 v282" stroke="#5f3c1f" stroke-width="4" fill="none"/>
          <rect x="106" y="152" width="198" height="16" rx="8" fill="#d99b2e" stroke="#2b2320" stroke-width="4"/>
          <rect x="106" y="330" width="198" height="16" rx="8" fill="#d99b2e" stroke="#2b2320" stroke-width="4"/>
          <ellipse cx="205" cy="110" rx="99" ry="22" fill="#a86f40" stroke="#2b2320" stroke-width="6"/>
          <ellipse cx="205" cy="110" rx="74" ry="13" fill="#5f3c1f"/>
          <g transform="translate(300 132)">
            <path d="M18 34 l10 190 q1 16 16 16 h42 q15 0 16 -16 l10 -190 z" fill="#f4eee1" stroke="#2b2320" stroke-width="6"/>
            <path d="M26 82 l8.6 158 q1 12 13 12 h36 q12 0 13 -12 l8.6 -158 z" fill="url(#beer)"/>
            <path d="M14 34 q6 -22 42 -22 q40 0 42 26 16 -6 24 8 8 16 -4 28 -6 8 -20 8 h-72 q-22 0 -26 -22 q-3 -16 14 -26 z" fill="#f4eee1" stroke="#2b2320" stroke-width="6"/>
            <g fill="#f4eee1" opacity=".65"><circle cx="52" cy="120" r="5"/><circle cx="66" cy="150" r="4"/><circle cx="56" cy="176" r="3.5"/></g>
          </g>
          <path d="M336 380 q14 -16 0 -32 M352 386 q14 -16 0 -32 q-12 -14 0 -28" stroke="#d99b2e" stroke-width="6" fill="none" stroke-linecap="round" opacity=".5"/>
        </svg>
      </div>'''

main = '''
<section class="hero">
  <div class="wrap">
    <div class="grid">
      <div>
        <p class="kicker">Opening December 2026 &middot; Downtown Cheney, Kansas</p>
        <h1>Game night.<br>Craft kitchen.<br>1898 bricks.</h1>
        <p class="lead">Brick &amp; Barrel is a rustic sports bar and craft kitchen coming to 213 North Main Street — exposed brick, tables built from whiskey barrels, 75-inch screens, and a game room, in a 128-year-old building twenty miles west of Wichita.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See the opening menu</a>
          <a class="btn-ghost" href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Follow the opening</a>
          <a class="btn-ghost" href="https://www.google.com/maps?q=213%20N%20Main%20St,%20Cheney,%20KS%2067036" rel="noopener">Get directions</a>
        </p>
        <p class="here">213 N Main St, Cheney, KS 67036 &middot; opening December 2026 &middot; <a href="mailto:bricknbarrel1898@gmail.com" style="color:#efc06a">bricknbarrel1898@gmail.com</a></p>
      </div>
''' + hero_art + '''
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="kicker">What you'll come for</p>
    <h2>The bar, the kitchen, the games.</h2>
    <hr class="goldrule">
    <p class="note">One old building, three reasons to be in it.</p>
    <div class="cards">
      <div class="card">
        <svg viewBox="0 0 44 44" aria-hidden="true"><path d="M8 24 a14 14 0 0 1 28 0 q-2 5 -6.5 3.5 a12.4 12.4 0 0 0 -15 0 Q10 29 8 24 z" fill="#d99b2e" stroke="#1b1613" stroke-width="2.4" stroke-linejoin="round"/><path d="M14 15.5 q2.5 -3 0 -6 M22 13.5 q2 -3 0 -6 M30 15.5 q-2.5 -3 0 -6" stroke="#a3402c" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M12 30 h20 M15 34 h14" stroke="#1b1613" stroke-width="2.2" stroke-linecap="round"/></svg>
        <h3>Share plates first</h3>
        <p>Pretzels with beer cheese, spinach-artichoke dip, corn dip, wings — the opening menu leads with the things a table passes around.</p>
        <a class="go" href="/menu">See the opening menu &rarr;</a>
      </div>
      <div class="card">
        <svg viewBox="0 0 44 44" aria-hidden="true"><path d="M16 8 l1.8 27 a2.6 2.6 0 0 0 2.6 2.4 h5.2 a2.6 2.6 0 0 0 2.6 -2.4 L30 8 z" fill="#f4eee1" stroke="#1b1613" stroke-width="2.4" stroke-linejoin="round"/><path d="M17.4 17 l1.3 19 a2 2 0 0 0 2 2 h4.6 a2 2 0 0 0 2 -2 l1.3 -19 z" fill="#d99b2e"/><path d="M14.6 8 q1.6 -4 8.6 -4 q7 0 8.6 4 4.6 -1.6 6 3 1.4 4.6 -2.6 6.4 h-24 q-4 -1.8 -2.6 -6.4 1.4 -4.6 6 -3 z" fill="#f4eee1" stroke="#1b1613" stroke-width="2.2"/></svg>
        <h3>Kansas on draft</h3>
        <p>Domestic drafts plus three or four Kansas craft taps, poured at tables built from whiskey barrels.</p>
        <a class="go" href="/draft-bar">Inside the draft bar &rarr;</a>
      </div>
      <div class="card">
        <svg viewBox="0 0 44 44" aria-hidden="true"><rect x="5" y="8" width="34" height="22" rx="3" fill="#1b1613" stroke="#1b1613" stroke-width="2.4"/><path d="M18 14 l9 5 -9 5 z" fill="#d99b2e"/><path d="M16 34 h12 M22 30 v4" stroke="#1b1613" stroke-width="2.6" stroke-linecap="round"/></svg>
        <h3>Every game, big</h3>
        <p>A wall of 75-inch TVs and a game room for before the doors and after the final whistle.</p>
        <a class="go" href="/watch-the-game">Watch the game &rarr;</a>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <p class="kicker">The 1898 building</p>
    <h2>128 years old. A new idea.</h2>
    <hr class="goldrule">
    <div class="spread">
      <div class="prose">
        <p>The brick at 213 North Main was laid in 1898. For the last two decades it was home to Hank is Wiser Brewery — a Cheney institution that poured its last pint in April 2026. The building changed hands in June 2026, and what's coming next isn't the old place with new paint: a Cheney native is rebuilding it as a sports bar with a real kitchen.</p>
        <p>The bones stay — exposed brick, the feel of an old main-street room. What goes in is whiskey-barrel tables, a wall of 75-inch screens, a game room, and a craft kitchen built from the appetizers up.</p>
        <p class="ctas">
          <a class="btn" href="/story">Read the full story</a>
          <a class="btn-ghost" href="/contact">Get opening updates</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>The scoreboard</h3>
        <div class="score" style="margin-top:8px;border-color:#d99b2e">
          <div><b>1898</b><span>Year built</span></div>
          <div><b>128</b><span>Years old</span></div>
          <div><b>75"</b><span>TV wall</span></div>
          <div><b>DEC</b><span>Opening '26</span></div>
        </div>
        <p style="margin-bottom:0"><a href="mailto:bricknbarrel1898@gmail.com">Questions? Write the shop &rarr;</a></p>
      </div>
    </div>
  </div>
</section>
''' + MAPBAND

home_ld = json.dumps({
    "@context": "https://schema.org", "@type": "Restaurant",
    "name": NAME_APOS,
    "alternateName": ["Brick & Barrel", "Brick and Barrel Sports Bar & Craft Kitchen", "Brick & Barrel Cheney"],
    "description": "A rustic sports bar and craft kitchen opening December 2026 at 213 N Main St in downtown Cheney, Kansas — exposed brick, whiskey-barrel tables, 75-inch TVs, a game room, an appetizers-first menu, and Kansas craft beer on draft.",
    "url": ORIGIN + "/",
    "logo": ORIGIN + "/favicon.svg",
    "image": ORIGIN + "/og.png",
    "email": "mailto:" + EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "213 N Main St", "addressLocality": "Cheney",
                "addressRegion": "KS", "postalCode": "67036", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 37.6284470, "longitude": -97.7814755},
    "hasMap": "https://www.google.com/maps?q=213%20N%20Main%20St,%20Cheney,%20KS%2067036",
    "sameAs": [FB]
}, ensure_ascii=False)

home_faq = json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "When are you opening?", "acceptedAnswer": {"@type": "Answer", "text": "The plan is December 2026. Follow the shop's Facebook page for the opening-night announcement — the date gets posted there first."}},
        {"@type": "Question", "name": "Where are you located?", "acceptedAnswer": {"@type": "Answer", "text": "213 N Main St, Cheney, KS 67036 — downtown Cheney, twenty miles west of Wichita."}},
        {"@type": "Question", "name": "What's on the menu?", "acceptedAnswer": {"@type": "Answer", "text": "The opening menu leads with appetizers: pretzels with beer cheese, spinach-artichoke dip, corn dip, and wings, alongside domestic drafts and three or four Kansas craft beers on tap."}},
        {"@type": "Question", "name": "Can I watch the game?", "acceptedAnswer": {"@type": "Answer", "text": "That's the point — a wall of 75-inch TVs plus a separate game room."}},
        {"@type": "Question", "name": "Is this the old Hank is Wiser Brewery?", "acceptedAnswer": {"@type": "Answer", "text": "The building, yes. Hank is Wiser Brewery ran in this 1898 building for two decades and closed in April 2026. Brick & Barrel is a new concept from a new owner — a sports bar with a craft kitchen."}}
    ]
}, ensure_ascii=False)

pages["index.html"] = head(
    "Sports Bar &amp; Craft Kitchen Opening in Cheney KS — Brick &amp; Barrel",
    "A rustic sports bar and craft kitchen opening December 2026 at 213 N Main St, Cheney, KS — exposed brick, whiskey-barrel tables, 75-inch TVs, a game room, appetizers-first menu, and Kansas craft drafts. Email bricknbarrel1898@gmail.com.",
    "/",
    "Brick &amp; Barrel — sports bar &amp; craft kitchen, opening Dec 2026 in Cheney KS",
    "Opening December 2026 at 213 N Main St, downtown Cheney — 1898 brick, whiskey-barrel tables, 75-inch screens, share plates, and Kansas craft on draft.",
    [home_ld, home_faq], main)

# ============================== menu.html (hub) ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Opening menu") + '''
    <h1>Opening menu &amp; draft bar.</h1>
    <p class="lead">Built from the share plates up — dips, pretzels, and wings to keep the table going through the game, with Kansas craft on draft beside them.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Brick &amp; Barrel's opening menu leans appetizers — the way a sports bar should be built. These are the plates that lead opening night:</p>
        <ul class="menulist">
          <li><b>Pretzels with beer cheese</b><small>The opener: warm pretzels, beer cheese to dip them in.</small></li>
          <li><b>Spinach-artichoke dip</b><small>The crowd-pleaser, straight from the kitchen.</small></li>
          <li><b>Corn dip</b><small>Another to keep the table passing plates between innings.</small></li>
          <li><b>Wings</b><small>The order half the table gets anyway.</small></li>
        </ul>
        <div class="pull">The draft list works the same way as the menu: the dependable domestics, plus three or four Kansas craft taps — in-state breweries getting wall space in an old Cheney brick room.</div>
        <p>The kitchen program keeps growing as the chef is brought on — the craft-kitchen side of the name is the point, not a tagline. Prices hit the board the week the doors open.</p>
        <p class="ctas">
          <a class="btn" href="/share-plates">Share plates &amp; dips</a>
          <a class="btn-ghost" href="/draft-bar">The draft bar</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>Before opening night</h3>
        <p>The menu, the hours, and the opening date all land on the shop's Facebook page first.</p>
        <a class="btn" href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Follow on Facebook</a>
        <a class="btn-ghost" href="/contact">Ask the shop</a>
        <p style="margin-top:18px;margin-bottom:0">Planning a game-night group? Tell them via the <a href="/contact">contact form</a> — it goes straight to the owners.</p>
      </div>
    </div>
  </div>
</section>
''' + MAPBAND

menu_ld = json.dumps({"@context": "https://schema.org", "@type": "Menu",
                      "name": "Opening Menu — Brick & Barrel Sports Bar & Craft Kitchen",
                      "hasMenuSection": [
                          {"@type": "MenuSection", "name": "Share plates & dips",
                           "description": "Appetizers leading the opening menu.",
                           "hasItem": [{"@type": "MenuItem", "name": n} for n in
                                       ("Pretzels with beer cheese", "Spinach-artichoke dip", "Corn dip", "Wings")]},
                          {"@type": "MenuSection", "name": "On draft",
                           "description": "Domestic drafts plus three or four rotating Kansas craft taps.",
                           "hasItem": [{"@type": "MenuItem", "name": n} for n in
                                       ("Domestic drafts", "Kansas craft drafts (3–4 rotating)")]},
                      ],
                      "about": PROVIDER, "url": ORIGIN + "/menu"}, ensure_ascii=False)

pages["menu.html"] = head(
    "Opening Menu &amp; Draft Bar — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney KS",
    "The Brick &amp; Barrel opening menu in Cheney, KS: pretzels with beer cheese, spinach-artichoke dip, corn dip, and wings, with domestic drafts and three or four Kansas craft beers on tap. Opening December 2026.",
    "/menu",
    "Opening menu — share plates, dips &amp; Kansas craft on draft",
    "Pretzels with beer cheese, spinach-artichoke dip, corn dip, wings — plus domestic drafts and three or four Kansas craft taps.",
    [menu_ld, bld("Opening Menu", "menu")], main)

# ============================== share-plates.html (detail 1) ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Share plates &amp; dips") + '''
    <h1>Share plates &amp; dips.</h1>
    <p class="lead">The opening menu was built around one question: what does a table order when everybody's watching the game? This is the answer.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Brick &amp; Barrel opens appetizers-first. That's a deliberate build — dips and plates meant for the middle of the table, ordered once and finished by six people, with the kitchen program growing from there as the chef is brought on.</p>
        <ul class="menulist">
          <li><b>Pretzels with beer cheese</b><small>The lead plate at a sports bar in Kansas beer country — pretzels, a beer-cheese dip that tastes like it came from the same brewery.</small></li>
          <li><b>Spinach-artichoke dip</b><small>Hot, creamy, gone first.</small></li>
          <li><b>Corn dip</b><small>The other one the spoilsports keep ordering.</small></li>
          <li><b>Wings</b><small>Sauced, stacked, the standard order for a game-watching crew.</small></li>
        </ul>
        <div class="pull">Appetizers first, the craft-kitchen menu growing as the kitchen builds out — the full lineup gets announced opening week.</div>
        <p>No pretense about it: this is bar food done with a kitchen's standards, meant to be eaten in front of a 75-inch screen while somebody explains the officiating.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See the full menu</a>
          <a class="btn-ghost" href="/contact">Ask about opening week</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>Order this for the crew</h3>
        <p>The dip-and-wings spread is what the room was built for. Get it on the table before kickoff.</p>
        <a class="btn" href="/watch-the-game">Where you'll watch &rarr;</a>
        <a class="btn-ghost" href="/draft-bar">What's on tap &rarr;</a>
        <p style="margin-top:18px;margin-bottom:0">Menu updates post to the shop's <a href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Facebook page</a> as opening nears.</p>
      </div>
    </div>
  </div>
</section>
''' + MAPBAND

pages["share-plates.html"] = head(
    "Share Plates &amp; Appetizers — Brick &amp; Barrel, Cheney KS",
    "Pretzels with beer cheese, spinach-artichoke dip, corn dip, and wings — the share-plate opening menu at Brick &amp; Barrel Sports Bar &amp; Craft Kitchen in Cheney, KS. Opening December 2026.",
    "/share-plates",
    "Share plates &amp; dips — opening menu at Brick &amp; Barrel",
    "Pretzels with beer cheese, spinach-artichoke dip, corn dip, wings — appetizers built for a game-watching table.",
    [service_ld("Share Plates & Appetizers", "Appetizers · Dips · Wings · Craft Kitchen",
                "The appetizers-first opening menu at Brick & Barrel Sports Bar & Craft Kitchen in Cheney, Kansas — pretzels with beer cheese, spinach-artichoke dip, corn dip, and wings.", "/share-plates"),
     bld("Share Plates & Dips", "share-plates")], main)

# ============================== draft-bar.html (detail 2) ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Draft bar") + '''
    <h1>Domestic drafts, Kansas taps.</h1>
    <p class="lead">The draft list keeps it simple: the beers everybody asks for, plus three or four Kansas craft taps — poured into glasses, set down on tables built from whiskey barrels.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Brick &amp; Barrel leads the draft wall with the domestics — the reliable pilsners and lagers that fill in for any crowd — and gives three or four handles to Kansas craft. In-state breweries get wall space in an old Cheney brick room a short drive from Wichita.</p>
        <p>Where you drink it matters as much as what: the tables are built from whiskey barrels, the brick is the original 1898, and the room was rebuilt to feel like a bar, not a restaurant with a TV bolted to the wall.</p>
        <div class="pull">Three or four Kansas craft taps is a promise, not a menu line — which ones is the kind of thing that changes when a new local batch lands.</div>
        <p>Which Kansas taps are pouring gets posted as opening approaches; the domestics don't move, the local rotates, and that's the right balance for a sports bar.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See the menu</a>
          <a class="btn-ghost" href="/contact">Ask the shop</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>What's pouring</h3>
        <dl>
          <dt>Domestics</dt><dd>The reliable drafts, always on</dd>
          <dt>Kansas craft</dt><dd>3–4 rotating taps from in-state breweries</dd>
          <dt>The tables</dt><dd>Built from whiskey barrels</dd>
        </dl>
        <a class="btn-ghost" href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener" style="margin-top:18px">Tap updates post to Facebook</a>
      </div>
    </div>
  </div>
</section>
''' + MAPBAND

pages["draft-bar.html"] = head(
    "Draft Bar — Kansas Craft &amp; Domestic Taps — Brick &amp; Barrel, Cheney KS",
    "Domestic drafts plus three or four rotating Kansas craft taps at Brick &amp; Barrel Sports Bar &amp; Craft Kitchen in Cheney, KS — poured at whiskey-barrel tables in an 1898 brick room. Opening December 2026.",
    "/draft-bar",
    "The draft bar — domestics + 3–4 Kansas craft taps",
    "Domestic drafts plus three or four rotating Kansas craft taps, poured at whiskey-barrel tables in downtown Cheney.",
    [service_ld("Draft Bar", "Domestic drafts · Kansas craft beer · Draft beer",
                "Domestic drafts plus three or four rotating Kansas craft taps on draft at Brick & Barrel Sports Bar & Craft Kitchen in Cheney, Kansas.", "/draft-bar"),
     bld("Draft Bar", "draft-bar")], main)

# ============================== watch-the-game.html (detail 3) ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Watch the game") + '''
    <h1>Every game, on 75 inches.</h1>
    <p class="lead">A wall of 75-inch screens in the main room and a separate game room for before the doors and after the final whistle. This is the reason the place exists.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Brick &amp; Barrel is being built sports-bar-first: the screen wall runs 75 inches across, big enough that the far corner of the room is still in the game. Nobody squints at a phone in this crowd.</p>
        <p>And there's a game room apart from the bar — the kind of room where the board games come out while somebody argues about the officiating on the main wall, and the crew stays after the score is final.</p>
        <div class="pull">Kickoff ritual: dip and wings on the table, Kansas craft in hand, somebody's team about to disappoint everybody again.</div>
        <p>The whole building was rebuilt with that in mind — 1898 brick, whiskey-barrel tables, and screens sized for a room that's been standing on Cheney's main street since before radio.</p>
        <p class="ctas">
          <a class="btn" href="/menu">Menu for the crew</a>
          <a class="btn-ghost" href="/contact">Plan a group visit</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>Game-day plan</h3>
        <dl>
          <dt>Screens</dt><dd>Wall of 75-inch TVs</dd>
          <dt>Game room</dt><dd>Separate room for groups and board games</dd>
          <dt>Food</dt><dd>Dips, pretzels, wings — built to share</dd>
        </dl>
        <a class="btn" href="/contact">Tell the shop your date</a>
        <p style="margin-top:18px;margin-bottom:0">Opening date and event nights post to <a href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Facebook</a>.</p>
      </div>
    </div>
  </div>
</section>
''' + MAPBAND

pages["watch-the-game.html"] = head(
    "Watch the Game — 75-Inch TVs &amp; Game Room — Brick &amp; Barrel, Cheney KS",
    "A wall of 75-inch TVs and a separate game room at Brick &amp; Barrel Sports Bar &amp; Craft Kitchen in Cheney, KS — watch the game over dips, wings, and Kansas craft drafts. Opening December 2026.",
    "/watch-the-game",
    "Watch the game — 75-inch screens &amp; a game room",
    "Wall of 75-inch TVs plus a separate game room — the reason this old Cheney brick bar exists.",
    [service_ld("Watch the Game", "Sports bar · Large-screen viewing · Game room",
                "A wall of 75-inch TVs and a separate game room for watching games in groups at Brick & Barrel Sports Bar & Craft Kitchen in Cheney, Kansas.", "/watch-the-game"),
     bld("Watch the Game", "watch-the-game")], main)

# ============================== story.html ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("The 1898 building") + '''
    <h1>128 years old, and just getting started.</h1>
    <p class="lead">The corner of N Main has outlasted the town's mood swings since 1898. Its next chapter is a sports bar with a real kitchen.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Brick laid in 1898 still holds the walls at 213 North Main Street. For most of the last century this was simply a building on Cheney's main street — the kind of old brick room small Kansas towns were built around.</p>
        <p>Its best-known recent life: Hank is Wiser Brewery. For two decades the brewery filled this building, drew a crowd, and became the kind of place Cheney measured distance to. It closed in April 2026. The building sold in June 2026 — not to the brewery's people, but to a Cheney native with a different idea.</p>
        <p>That's the distinction worth making plain: Brick &amp; Barrel is not a relaunch of what came before. Same 128-year-old shell, new owners, new concept — a rustic sports bar with exposed brick, tables built from whiskey barrels, a wall of 75-inch screens, a game room, and a craft kitchen that starts with appetizers and grows as the kitchen staffs up.</p>
        <div class="pull">The brewery is remembered here. The next act isn't its sequel.</div>
        <p>Opening is planned for December 2026, with the announcement, the menu details, and the schedule landing on the shop's Facebook page first. Twenty miles west of Wichita, on the main street Cheney already knows.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See what's on the menu</a>
          <a class="btn-ghost" href="/contact">Get in touch</a>
        </p>
      </div>
      <div class="sidecard">
        <h3>The timeline</h3>
        <dl>
          <dt>1898</dt><dd>Building completed on N Main St</dd>
          <dt>2006–2026</dt><dd>Home of Hank is Wiser Brewery — two decades of Cheney nights</dd>
          <dt>April 2026</dt><dd>Hank is Wiser Brewery closes</dd>
          <dt>June 2026</dt><dd>Building sold to a new owner</dd>
          <dt>Dec 2026</dt><dd>Brick &amp; Barrel planned to open</dd>
        </dl>
        <a class="btn" href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Follow the rebuild</a>
        <p style="margin-bottom:0;margin-top:14px"><a href="/contact">Questions? Write us &rarr;</a></p>
      </div>
    </div>
  </div>
</section>
''' + MAPBAND

story_ld = json.dumps({"@context": "https://schema.org", "@type": "AboutPage",
                       "name": "The 1898 Building — Brick & Barrel Sports Bar & Craft Kitchen",
                       "description": "The story of 213 N Main St in Cheney, Kansas — an 1898 building, home of Hank is Wiser Brewery for two decades, rebuilt as a rustic sports bar and craft kitchen opening December 2026.",
                       "url": ORIGIN + "/story", "about": PROVIDER}, ensure_ascii=False)

pages["story.html"] = head(
    "The 1898 Building — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney KS",
    "The story behind Brick &amp; Barrel: a 128-year-old Cheney, KS building (built 1898), home of Hank is Wiser Brewery for two decades, sold in June 2026 and rebuilt as a sports bar &amp; craft kitchen opening December 2026.",
    "/story",
    "The 1898 building — from brewery to sports bar",
    "Built 1898. Hank is Wiser Brewery for two decades. New owner, new concept: Brick &amp; Barrel opens December 2026.",
    [story_ld, bld("The 1898 Building", "story")], main)

# ============================== contact.html ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Visit &amp; contact") + '''
    <h1>Find 213 N Main.</h1>
    <p class="lead">Downtown Cheney, twenty miles west of Wichita. The bar is opening December 2026 — the Facebook page carries the opening-night announcement, and the form below lands directly at the shop.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div>
        <h2>Send a note</h2>
        <hr class="goldrule">
        <form class="cform" method="post" action="/contact">
          <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
          <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
          <div class="field"><label for="f-message">Message</label><textarea id="f-message" name="message" required></textarea></div>
          <p style="margin:0"><button class="btn" type="submit">Send it</button></p>
          <p class="fine">Your note goes straight to the shop and nothing else. No newsletters, no spam, no lists.</p>
        </form>
      </div>
      <div class="sidecard">
        <h3>The shop</h3>
        <dl>
          <dt>Address</dt><dd>213 N Main St<br>Cheney, KS 67036 — downtown Cheney, twenty miles west of Wichita</dd>
          <dt>Opening</dt><dd>December 2026 (planned) — hours and the opening-night date announce on Facebook first</dd>
          <dt>Email</dt><dd><a href="mailto:bricknbarrel1898@gmail.com">bricknbarrel1898@gmail.com</a></dd>
          <dt>Find online</dt><dd><a href="https://www.facebook.com/profile.php?id=61594878643068" rel="noopener">Facebook</a></dd>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapframe" style="min-height:420px">''' + MAP_IFRAME + '''</div>
  </div>
</section>
'''

pages["contact.html"] = head(
    "Visit &amp; Contact — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney KS",
    "Contact Brick &amp; Barrel at 213 N Main St, Cheney, KS 67036 — email bricknbarrel1898@gmail.com, follow the shop on Facebook, or send a note with the contact form. Opening December 2026.",
    "/contact",
    "Visit &amp; contact — Brick &amp; Barrel, 213 N Main St, Cheney",
    "213 N Main St, Cheney, KS 67036 — email, Facebook, directions, and a form that goes straight to the shop.",
    [json.dumps({"@context": "https://schema.org", "@type": "ContactPage",
                 "name": "Visit & Contact — Brick & Barrel Sports Bar & Craft Kitchen",
                 "url": ORIGIN + "/contact", "about": PROVIDER}, ensure_ascii=False),
     bld("Visit & Contact", "contact")], main)

# ============================== privacy.html ==============================
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Privacy") + '''
    <h1>Plain-words privacy.</h1>
    <p class="lead">This site belongs to Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, a sports bar and kitchen opening in Cheney, Kansas. It collects as little as it can — here's all of it.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <h2>What the form collects</h2>
        <hr class="goldrule">
        <p>The contact form takes your name and message, plus an optional phone number and email — nothing else. It sends that to the shop so the shop can answer you. The note is kept only as long as it takes to reply and settle the matter, and it isn't added to any list.</p>
        <h2>No trackers</h2>
        <hr class="goldrule">
        <p>No analytics scripts, no advertising pixels, no third-party cookies. The site runs on one stylesheet and nothing that watches you. Nothing is sold, shared, or traded.</p>
        <h2>Questions</h2>
        <hr class="goldrule">
        <p>Write to <a href="mailto:bricknbarrel1898@gmail.com">bricknbarrel1898@gmail.com</a> — a person reads it. If anything here changes, this page and its date change with it.</p>
        <p class="fine">Effective ''' + BUILT + '''.</p>
      </div>
      <div class="sidecard">
        <h3>The short version</h3>
        <p>Name + message (phone/email optional) &rarr; sent to the shop &rarr; kept until answered &rarr; gone. No trackers, no cookies, no lists, nothing sold.</p>
        <a class="btn-ghost" href="/contact">Send a note</a>
      </div>
    </div>
  </div>
</section>
'''

pages["privacy.html"] = head(
    "Privacy Policy — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney KS",
    "Plain-words privacy for the Brick &amp; Barrel website — what the contact form collects, and the fact that no trackers or cookies are set. Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney, Kansas.",
    "/privacy",
    "Privacy Policy — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen",
    "Name + message go to the shop and nowhere else. No trackers, no cookies, nothing sold.",
    [json.dumps({"@context": "https://schema.org", "@type": "WebPage",
                 "name": "Privacy Policy — Brick & Barrel Sports Bar & Craft Kitchen",
                 "url": ORIGIN + "/privacy"}, ensure_ascii=False), bld("Privacy", "privacy")], main)

# ============================== 404 + thanks ==============================
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>That page isn't here.</h1>
    <p>Head back to the home page, look at the opening menu, or write the shop — it reads its email.</p>
    <p class="ctas">
      <a class="btn" href="/">Home</a>
      <a class="btn-ghost" href="/menu">Opening menu</a>
      <a class="btn-ghost" href="/contact">Contact</a>
    </p>
  </div>
</section>
'''
pages["404.html"] = head(
    "Page not found — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney KS",
    "That page isn't here — head back to the Brick &amp; Barrel home page or the opening menu. Sports bar &amp; craft kitchen opening December 2026 in Cheney, Kansas.",
    "/404",
    "Page not found — Brick &amp; Barrel",
    "That page isn't here — head back to the home page or the menu.",
    [], main)

main = '''
<section class="utilband">
  <div class="wrap">
    <h1>Message sent — thank you.</h1>
    <p>Your note is on its way to the shop. Expect a reply as opening approaches — and follow along on Facebook for the opening-night announcement.</p>
    <p class="ctas">
      <a class="btn" href="/">Back to the home page</a>
      <a class="btn-ghost" href="/menu">See the opening menu</a>
    </p>
  </div>
</section>
'''
pages["thanks.html"] = head(
    "Message sent — Brick &amp; Barrel Sports Bar &amp; Craft Kitchen, Cheney KS",
    "Your message is on its way to Brick &amp; Barrel Sports Bar &amp; Craft Kitchen in Cheney, Kansas — opening December 2026 at 213 N Main St.",
    "/thanks",
    "Message sent — Brick &amp; Barrel",
    "Thanks for writing — the shop will get back to you.",
    [], main)

# ============================== emit ==============================
for fname, html in pages.items():
    out = os.path.join(PUB, fname)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", fname, os.path.getsize(out), "B")

loc_paths = ["/", "/menu", "/share-plates", "/draft-bar", "/watch-the-game", "/story", "/contact", "/privacy", "/thanks"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in loc_paths:
    sm += "  <url><loc>" + ORIGIN + p + "</loc><lastmod>" + BUILT + "</lastmod></url>\n"
sm += "</urlset>\n"
open(os.path.join(PUB, "sitemap.xml"), "w").write(sm)
open(os.path.join(PUB, "robots.txt"), "w").write(
    "User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: " + ORIGIN + "/sitemap.xml\n")
print("wrote sitemap.xml + robots.txt")
