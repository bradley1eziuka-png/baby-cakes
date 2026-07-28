#!/usr/bin/env python3
"""
Assembles the static HTML pages from shared chrome plus per-page content.

The OUTPUT is plain static HTML that deploys to Vercel with no build step.
This script exists so the header, footer, and sticky CTA stay identical across
all seven pages. Edit here, re-run `python3 build-pages.py`, commit the HTML.

index.html is written by hand and is deliberately not regenerated here.
"""

from pathlib import Path

SITE = "Baby Cakes by Brit"
EMAIL = "hello@babycakesbybrit.com"        # TODO: replace with real address
TEL_HREF = "+10000000000"                   # TODO: replace with real number
TEL_TEXT = "(000) 000-0000"                 # TODO: replace with real number
INSTAGRAM = "https://www.instagram.com/babycakesbybrit/"
FORMSPREE = "https://formspree.io/f/YOURFORMID"   # TODO: replace with real ID

MARK = '''<svg class="brand__mark" viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3.1" stroke-linecap="round" stroke-linejoin="round">
        <path d="M24 51h16"/><path d="M32 51v-7"/><path d="M16.5 44q15.5 3 31 0"/>
        <rect x="18.5" y="34" width="27" height="10" rx="5"/>
        <rect x="21.5" y="25.5" width="21" height="8.5" rx="4.25"/>
        <rect x="24.5" y="18" width="15" height="7.5" rx="3.75"/>
        <circle cx="32" cy="12.5" r="2.6" fill="currentColor" stroke="none"/>
      </svg>'''

NAV = [
    ("services.html", "Services"),
    ("gallery.html", "Gallery"),
    ("testimonials.html", "Reviews"),
    ("about.html", "About"),
    ("faq.html", "FAQ"),
]

STAR = ('<svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">'
        '<path d="M10 1.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L10 14.9l-5.2 2.7 1-5.8L1.5 7.7l5.9-.9z"/></svg>')


def stars():
    return ('<span class="stars" aria-label="5 out of 5 stars">'
            + "\n                ".join([STAR] * 5) + "</span>")


CUR = ' aria-current="page"'


def header(current):
    links = "\n      ".join(
        '<a class="nav__link" href="%s"%s>%s</a>'
        % (href, CUR if href == current else "", label)
        for href, label in NAV
    )
    mob = "\n    ".join(
        '<a class="mobile-nav__link" href="%s"%s>%s <span class="idx">%02d</span></a>'
        % (href, CUR if href == current else "", label, i)
        for i, (href, label) in enumerate(NAV, start=1)
    )
    book_cur = ' aria-current="page"' if current == "book.html" else ""
    return f'''<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header">
  <div class="shell site-header__inner">
    <a class="brand" href="index.html" aria-label="{SITE}, home">
      {MARK}
      <span class="brand__type">
        <span class="brand__name">Baby Cakes</span>
        <span class="brand__sub">Mobile Event Experiences</span>
      </span>
    </a>

    <nav class="nav" aria-label="Primary">
      {links}
    </nav>

    <a class="btn btn--primary btn--sm header__cta" href="book.html">Get a Quote</a>

    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu">
      <span class="menu-toggle__bars"><span></span><span></span></span>
    </button>
  </div>
</header>

<div class="mobile-nav" id="mobile-nav" data-open="false">
  <nav aria-label="Mobile">
    {mob}
    <a class="mobile-nav__link" href="book.html"{book_cur}>Book Now <span class="idx">06</span></a>
  </nav>
</div>'''


FOOTER = f'''<footer class="site-footer">
  <div class="shell">
    <div class="footer__grid">
      <div>
        <a class="brand" href="index.html" aria-label="{SITE}, home">
          {MARK}
          <span class="brand__type">
            <span class="brand__name">Baby Cakes</span>
            <span class="brand__sub">Mobile Event Experiences</span>
          </span>
        </a>
        <p class="footer__contact" style="margin-top:var(--sp-5)">
          Rochester Hills, Michigan<br>
          Serving Metro Detroit and statewide<br>
          <!-- TODO: swap the placeholder email and phone for real contact details. -->
          <a href="mailto:{EMAIL}">{EMAIL}</a><br>
          <a href="tel:{TEL_HREF}">{TEL_TEXT}</a>
        </p>

        <!-- Social: flex row. TikTok and Facebook drop in as sibling <li> items. -->
        <ul class="social-row">
          <li>
            <a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer" aria-label="{SITE} on Instagram">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <rect x="2.5" y="2.5" width="19" height="19" rx="5.2"/>
                <circle cx="12" cy="12" r="4.2"/>
                <circle cx="17.6" cy="6.4" r="1.1" fill="currentColor" stroke="none"/>
              </svg>
            </a>
          </li>
        </ul>
      </div>

      <div>
        <h2 class="footer__title">Explore</h2>
        <ul class="footer__list">
          <li><a href="services.html">Services</a></li>
          <li><a href="gallery.html">Gallery</a></li>
          <li><a href="testimonials.html">Reviews</a></li>
          <li><a href="about.html">About Brit</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="book.html">Book Now</a></li>
        </ul>
      </div>

      <div>
        <h2 class="footer__title">The Bars</h2>
        <ul class="footer__list">
          <li><a href="services.html#pancake-bar">Pancake Bar</a></li>
          <li><a href="services.html#ramen-bar">Ramen Bar</a></li>
          <li><a href="services.html#flower-bar">Flower Bar</a></li>
          <li><a href="services.html#mimosa-cart">Mimosa Cart</a></li>
        </ul>
      </div>
    </div>

    <div class="footer__bottom">
      <span>&copy; <span data-year>2026</span> {SITE}. Rochester Hills, MI.</span>
      <span>Mobile dessert catering &amp; event bar rental in Michigan</span>
    </div>
  </div>
</footer>

<div class="sticky-cta">
  <a class="btn btn--primary btn--sm" href="book.html">Get a Quote</a>
  <!-- TODO: replace the placeholder number. -->
  <a class="sticky-cta__call" href="tel:{TEL_HREF}" aria-label="Call {SITE}">
    <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M21 16.9v2.8a1.9 1.9 0 0 1-2.1 1.9 18.6 18.6 0 0 1-8.1-2.9 18.3 18.3 0 0 1-5.6-5.6A18.6 18.6 0 0 1 2.3 5a1.9 1.9 0 0 1 1.9-2.1H7a1.9 1.9 0 0 1 1.9 1.6c.1 1 .3 1.9.6 2.8a1.9 1.9 0 0 1-.4 2L7.9 10.5a15 15 0 0 0 5.6 5.6l1.2-1.2a1.9 1.9 0 0 1 2-.4c.9.3 1.8.5 2.8.6A1.9 1.9 0 0 1 21 16.9Z"/>
    </svg>
  </a>
</div>

<script src="js/site.js" defer></script>'''


CTA_BAND = '''<section class="cta-band">
    <div class="shell shell--narrow">
      <p class="eyebrow eyebrow--center">Book Baby Cakes</p>
      <h2 class="h2">Tell us about your event</h2>
      <p class="lead">Send your date, guest count, and location. Quotes vary by guest count, travel, dietary needs, and add-ons, so the more you tell us, the closer the first number lands.</p>
      <div class="btn-row">
        <a class="btn btn--primary" href="book.html">Get a Quote</a>
        <!-- TODO: replace the placeholder number. -->
        <a class="btn btn--ghost" href="tel:''' + TEL_HREF + '''">Call ''' + TEL_TEXT + '''</a>
      </div>
    </div>
  </section>'''


def page(slug, title, desc, body, extra_head=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FAF7F2">
<link rel="icon" href="images/logo-mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="images/logo-mark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="css/site.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="images/pancake-flight-1000.webp">
<!-- TODO: add <link rel="canonical"> and absolute og:url + og:image once the domain is connected in Vercel. -->
{extra_head}</head>
<body>

{header(slug)}

<main id="main">
{body}
</main>

{FOOTER}
</body>
</html>
'''


# ---------------------------------------------------------------- SERVICES

PANCAKE_MENU = [
    ("Berry Boujee", "Strawberries, banana, Nutella drizzle, powdered sugar, whipped cream"),
    ("S'mores Situation", "Graham cracker crumble, chocolate drizzle, toasted marshmallows"),
    ("Cookies &amp; Cream", "Crushed Oreos, white chocolate drizzle, powdered sugar, whipped cream"),
    ("Biscoff Bliss", "Biscoff cookie butter drizzle, Biscoff crumbs, powdered sugar, whipped cream"),
    ("Fruity Fantasy", "Fruity Pebbles, sweet leche drizzle"),
    ("Strawberry Slay", "Strawberries, strawberry shortcake crumble, sweet leche drizzle, powdered sugar, whipped cream"),
    ("Dubai Chocolate Strawberry", "Dubai chocolate drizzle, fresh strawberries, knafeh crumble, pistachio drizzle"),
    ("Chocolate &Eacute;clair", "Creamy custard filling, milk chocolate drizzle, powdered sugar, whipped cream"),
    ("Banana Pudding", "Creamy custard, fresh bananas, vanilla wafers, powdered sugar, whipped cream"),
]

TOPPINGS = ["Fruity Pebbles", "Cinnamon crunch", "Crushed Oreos", "Graham cracker crumble",
            "Marshmallows", "Biscoff crumble", "Sprinkles", "Chocolate chips", "Fruit",
            "Mini M&amp;Ms", "Pecans", "Walnuts", "Strawberry shortcake crumble"]

DRIZZLES = ["Chocolate", "Hazelnut", "White hazelnut", "Caramel", "Leche", "White chocolate",
            "Biscoff cookie butter", "Strawberry", "Pistachio", "Powdered sugar",
            "Whipped cream", "Assorted syrups"]

MIMOSA_INCLUDES = ["Mimosa flutes", "Champagne bucket", "Elegant pitchers", "Four flavors of juice",
                   "Fresh fruit", "Full cart setup", "Cart attendant"]

# name, one-line description, anchor id (empty string for no anchor).
# Flower Bar keeps the "flower-bar" id so the homepage card and footer link
# (both href="services.html#flower-bar") still land on something real now
# that it no longer has a full detail section of its own.
MORE_BARS = [
    ("Flower Bar", "Guests build fresh bouquets to take home.", "flower-bar"),
    ("Acai Bar", "Build-your-own bowls with fresh fruit and toppings.", ""),
    ("Walking Taco Bar", "Customizable taco bags, no plates needed.", ""),
    ("Yogurt Parfait Bar", "Layered parfaits, guest's choice of toppings.", ""),
    ("Popcorn Bar", "Flavored popcorn station with mix-in toppings.", ""),
    ("Candy Bar", "Self-serve sweets station.", ""),
]

DIET_CALLOUT = '''<div class="diet">
            <div class="diet__badges">
              <span class="diet__badge"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21c0-6 3-10 8-11-1 6-3.5 9.5-8 11Z"/><path d="M12 21C12 15 9 11 4 10c1 6 3.5 9.5 8 11Z"/><path d="M12 21v-4"/></svg>Gluten-free</span>
              <span class="diet__badge"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20C4 11 10 5 20 4c-1 10-7 16-16 16Z"/><path d="M4 20c3.5-3.5 6.8-6 11-8"/></svg>Vegan</span>
            </div>
            <p>We offer gluten-free and vegan pancakes on request for your events, plus gluten-free and vegan toppings. Everyone should get to enjoy the Baby Cakes experience, because the best moments are shared.</p>
          </div>'''


def srcset(slug, native_w):
    """Only list variants build-images.mjs actually produced for this source."""
    widths = [x for x in (640, 1000, 1600) if x <= native_w * 1.2]
    return ", ".join(f"images/{slug}-{x}.webp {x}w" for x in widths) or f"images/{slug}-640.webp 640w"


def more_bars_html():
    cards = []
    for name, desc, anchor in MORE_BARS:
        id_attr = ' id="%s"' % anchor if anchor else ""
        cards.append(
            '<div class="more-bars__item"%s data-reveal>\n'
            '          <h3>%s</h3>\n'
            '          <p>%s</p>\n'
            '        </div>' % (id_attr, name, desc)
        )
    return "\n        ".join(cards)


def pills(items):
    return '<ul class="pills">' + "".join(f'<li class="pill">{i}</li>' for i in items) + "</ul>"


services_body = f'''  <section class="page-head">
    <div class="shell">
      <p class="eyebrow">Four mobile bars</p>
      <h1 class="page-head__title">Services</h1>
      <p class="lead page-head__lead">Pancake bars, ramen bars, flower bars, and mimosa carts for weddings, showers, graduation parties, and private events across Metro Detroit and Michigan. Every bar arrives styled, staffed, and stocked.</p>
    </div>
  </section>

  <section class="shell">

    <!-- PANCAKE BAR -->
    <article class="service" id="pancake-bar">
      <div class="service__grid">
        <div class="service__media img-treat" data-reveal>
          <picture>
            <source type="image/webp" srcset="images/pancake-detail-640.webp 640w, images/pancake-detail-1000.webp 1000w, images/pancake-detail-1600.webp 1600w" sizes="(min-width: 940px) 44vw, 92vw">
            <img class="crop-detail-hero" src="images/pancake-detail.jpg" width="1000" height="1333" alt="A loaded mini pancake boat with pistachio drizzle, fresh strawberries, knafeh crumble, and whipped cream." loading="lazy" decoding="async">
          </picture>
        </div>
        <div data-reveal>
          <span class="service__num">01</span>
          <h2 class="service__title">Pancake Bar</h2>
          <p class="service__tagline">Fully loaded mini pancakes, built to order.</p>
          <p>The bar that started Baby Cakes. Guests pick a flavor, we build it fresh at the cart, and the toppings keep coming until they say stop. Nine signature flavors, or let guests design their own from the full topping and drizzle spread.</p>

          <h3 class="subhead">Signature flavors</h3>
          <ul class="menu-list">
            {"".join(f'<li class="menu-item"><div class="menu-item__name">{n}</div><p class="menu-item__desc">{d}</p></li>' for n, d in PANCAKE_MENU)}
          </ul>

          <h3 class="subhead">Toppings</h3>
          {pills(TOPPINGS)}

          <h3 class="subhead">Drizzles &amp; sauces</h3>
          {pills(DRIZZLES)}

          {DIET_CALLOUT}

          <div class="btn-row" style="margin-top:var(--sp-6)">
            <a class="btn btn--primary" href="book.html">Get a Quote</a>
          </div>
        </div>
      </div>
    </article>

    <!-- RAMEN BAR -->
    <article class="service service--flip" id="ramen-bar">
      <div class="service__grid">
        <div class="service__media img-treat" data-reveal>
          <picture>
            <source type="image/webp" srcset="images/ramen-bowl-640.webp 640w, images/ramen-bowl-1000.webp 1000w, images/ramen-bowl-1600.webp 1600w" sizes="(min-width: 940px) 44vw, 92vw">
            <img src="images/ramen-bowl.jpg" width="1000" height="1333" alt="A guest holding a ramen bowl topped with chicken, corn, scallions, cilantro, and chili sauce." loading="lazy" decoding="async">
          </picture>
        </div>
        <div data-reveal>
          <span class="service__num">02</span>
          <h2 class="service__title">Ramen Bar</h2>
          <p class="service__tagline">Build It. Top It. Love It. Custom ramen, your way.</p>
          <p>Guests start with a bowl, choose their noodles, then work down the toppings bar and dial the heat wherever they want it. Built for parties, events, guests, and the memories that come out of them.</p>

          <h3 class="subhead">What's included</h3>
          <ul class="include-list">
            <li><strong>Bowl &amp; noodles</strong> &mdash; your perfect base</li>
            <li><strong>Toppings bar</strong> &mdash; fresh and flavorful options</li>
            <li><strong>Spices &amp; sauces</strong> &mdash; mild to bold, your call</li>
            <li><strong>Fresh limes &amp; more</strong> &mdash; the perfect finishing touch</li>
          </ul>

          <div class="btn-row" style="margin-top:var(--sp-6)">
            <a class="btn btn--primary" href="book.html">Get a Quote</a>
          </div>
        </div>
      </div>
    </article>

    <!-- MIMOSA CART -->
    <article class="service" id="mimosa-cart">
      <div class="service__grid">
        <div class="service__media img-treat" data-reveal>
          <picture>
            <source type="image/webp" srcset="images/mimosa-cart-640.webp 640w, images/mimosa-cart-1000.webp 1000w, images/mimosa-cart-1600.webp 1600w" sizes="(min-width: 940px) 44vw, 92vw">
            <img src="images/mimosa-cart.jpg" width="1000" height="1333" alt="The Pinkies Up mimosa cart with juice pitchers, syrups, fresh fruit, and a finished mimosa garnished with strawberry and lime." loading="lazy" decoding="async">
          </picture>
        </div>
        <div data-reveal>
          <span class="service__num">03</span>
          <h2 class="service__title">Mimosa Cart</h2>
          <p class="service__tagline">Pinkies Up. Level up your brunch game with our mimosa cart!</p>
          <p>A styled cart, an attendant to run it, and four juices so every guest builds the mimosa they actually want. You provide the champagne, we handle the rest.</p>

          <h3 class="subhead">What's included</h3>
          {pills(MIMOSA_INCLUDES)}

          <div class="btn-row" style="margin-top:var(--sp-6)">
            <a class="btn btn--primary" href="book.html">Get a Quote</a>
          </div>
        </div>
      </div>
    </article>

  </section>

  <section class="section section--elev">
    <div class="shell">
      <div data-reveal>
        <p class="eyebrow">Building something else?</p>
        <h2 class="h2">More Ways to Build Your Bar</h2>
      </div>

      <div class="more-bars__grid">
        {more_bars_html()}
      </div>

      <p class="more-bars__note" data-reveal>Don't see what you're picturing? Tell us in <a href="book.html">your inquiry</a> &mdash; we build custom bars too.</p>
    </div>
  </section>

  {CTA_BAND}'''


# ------------------------------------------------------------- TESTIMONIALS

TESTIMONIALS = [
    ("Baby Cakes by Brit is beyond delicious! Brittnay the owner and her crew were so professional at my cousins son's communion. I love her display I truly believe it's all about the presentation and aesthetics of the cart especially the little details she customizes to make every experience feel special! Berry Bougie will always be my all time favorite item on her menu, but truly everything is AMAZING 10/10!!",
     "Mary Zakaria", "Communion &middot; Google review", True),
    ("Baby Cakes was the perfect addition to our party. The set up is personalized &amp; beautiful! All of our guests loved their baby cakes flavors &amp; toppings. Baby Cakes By Brit did not miss a detail, on time, professional, and delivered the best dessert for our guests! Thank you!",
     "Kristie Parks", "Private party &middot; Google review", True),
    ("Have had time to circulate with my guests and everybody was so thrilled with your service and your team's work ethic!! Thank you so much for being a part of Emry's graduation party it was a significant event for her! My mom and I thank you from the bottom of our hearts!!",
     "Ted (last name)", "Graduation party &middot; Wayne State", False),
    ("Hi Brittnay! You are by far the most professional vendor I have worked with, I'm super impressed and VERY excited!",
     "Michelle Piegon", "Wedding &middot; Lexington, MI", False),
    ("You were incredible!!!! Best part of the party!!! Thank you so much!",
     "Kelli Regner", "Graduation party &middot; Facebook", False),
    ("Very good customer service, very good set up, and the food was amazing",
     "Jake Uptain", "Google review", True),
    ("thank you so so much for coming today! you made the party!!! we loved it!!",
     "Debbie Licavoli", "Private party", False),
    ("It's not only how incredibly delicious everything. It's the fact that it's done that's grace and fun and with you and your family bring to it. Thank you. 'Elsa' looks like beautiful princess",
     "Penny Passman", "Private party", False),
]


def quote_card(text, name, tag, five, delay=0):
    d = f' data-reveal-delay="{delay}"' if delay else ""
    star_block = f'\n              {stars()}' if five else ""
    return f'''<figure class="quote" data-reveal{d}>
          <div class="quote__mark" aria-hidden="true">&ldquo;</div>
          <blockquote class="quote__text">{text}</blockquote>
          <figcaption class="quote__foot">
            <div class="quote__name">{name}</div>
            <div class="quote__tag">{star_block}
              <span>{tag}</span>
            </div>
          </figcaption>
        </figure>'''


testimonials_body = f'''  <section class="page-head">
    <div class="shell">
      <p class="eyebrow">In their words</p>
      <h1 class="page-head__title">Reviews</h1>
      <p class="lead page-head__lead">Weddings, showers, graduation parties, and communions across Michigan. Every review below is published exactly as it was written.</p>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="carousel" data-carousel-wrap>
        <div class="quotes quotes--3" data-carousel>
          {"".join(quote_card(t, n, g, f, (i % 3) * 80) for i, (t, n, g, f) in enumerate(TESTIMONIALS))}
        </div>
        <div class="carousel__controls">
          <button class="carousel__btn" type="button" data-carousel-prev aria-label="Previous review">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>
          </button>
          <button class="carousel__btn" type="button" data-carousel-next aria-label="Next review">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>
          </button>
        </div>
      </div>
    </div>
  </section>

  {CTA_BAND}'''


# ------------------------------------------------------------------ GALLERY

GALLERY = [
    ("cart-outdoor", 1000, 1333, "The Baby Cakes pancake cart styled outdoors under a fringed cream umbrella with fresh florals.", "Pancake bar setup", ""),
    ("pancake-flight", 1000, 1333, "Five kraft paper boats of loaded mini pancakes with strawberries, Oreos, banana, and Biscoff crumble.", "Signature flavors", ""),
    ("ramen-setup", 1000, 750, "The ramen bar under a garden gazebo with broth urns, noodle baskets, toppings, and sauces.", "Ramen bar, backyard event", "wide"),
    ("pancake-detail", 1000, 1333, "A pancake boat with pistachio drizzle, fresh strawberries, knafeh crumble, and whipped cream.", "Dubai Chocolate Strawberry", ""),
    ("cart-indoor", 1000, 1333, "The pancake cart set up indoors at a venue with guests lining up alongside.", "Indoor venue setup", ""),
    ("mimosa-cart", 1000, 1333, "The mimosa cart with juice pitchers, syrups, fresh fruit, and a finished mimosa.", "Pinkies Up mimosa cart", ""),
    ("ramen-bowl", 1000, 1333, "A ramen bowl topped with chicken, corn, scallions, cilantro, and chili sauce.", "Build your own bowl", ""),
    ("guest-outdoor", 1000, 1333, "A guest holding a wrapped treat from the cart at a sunny outdoor event.", "Summer event", ""),
    ("team-duo", 747, 835, "Two Baby Cakes team members in branded tees beside a neon dessert sign.", "Behind the bar", ""),
]

gallery_body = f'''  <section class="page-head">
    <div class="shell">
      <p class="eyebrow">Real events, real setups</p>
      <h1 class="page-head__title">Gallery</h1>
      <p class="lead page-head__lead">Photography from Michigan weddings, graduation parties, showers, and private events. Every image is from an actual Baby Cakes setup.</p>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="gallery">
        {"".join(f"""<figure class="{m}" data-reveal{f' data-reveal-delay="{(i % 4) * 70}"' if i % 4 else ''}>
          <picture>
            <source type="image/webp" srcset="{srcset(s, w)}" sizes="{'(min-width: 760px) 48vw, 92vw' if m else '(min-width: 1100px) 24vw, (min-width: 760px) 32vw, 46vw'}">
            <img src="images/{s}.jpg" width="{w}" height="{h}" alt="{a}" loading="lazy" decoding="async">
          </picture>
          <figcaption>{c}</figcaption>
        </figure>""" for i, (s, w, h, a, c, m) in enumerate(GALLERY))}
      </div>
    </div>
  </section>

  {CTA_BAND}'''


# -------------------------------------------------------------------- ABOUT

about_body = f'''  <section class="page-head">
    <div class="shell">
      <p class="eyebrow">The girl behind Baby Cakes</p>
      <h1 class="page-head__title">Hi, I'm Brittnay</h1>
      <p class="lead page-head__lead">Married mama of 4, coffee obsessed, professional over-thinker, and the girl behind Baby Cakes.</p>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="about__grid">
        <div class="about__portrait img-treat" data-reveal>
          <img src="images/brittnay.jpg" width="476" height="716" alt="Brittnay, founder of Baby Cakes by Brit, standing behind her cart in a black branded long-sleeve tee." loading="lazy" decoding="async">
        </div>
        <div class="about__copy" data-reveal>
          <p class="lead">I grew up in the restaurant world. My husband's family has owned and operated The Gallery Restaurant for over 50 years, and being surrounded by food, people, and community is truly all I've ever known.</p>
          <p>Somewhere between hosting parties, creating cute setups, and hearing "you should turn this into a business" about a hundred times, one little idea turned into a vision, that vision turned into reality, and boom, Baby Cakes was born.</p>
          <p>What started as fully loaded mini pancakes quickly became so much more than pancakes. I absolutely love creating experiences and bringing people's ideas to life.</p>
          <p class="about__pull">If you can dream it, we'll find a way to make it happen.</p>
          <div class="btn-row" style="margin-top:var(--sp-6)">
            <a class="btn btn--primary" href="book.html">Get a Quote</a>
            <a class="btn btn--ghost" href="services.html">See the Four Bars</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--elev">
    <div class="shell">
      <div class="about__team">
        <div data-reveal>
          <p class="eyebrow">The crew</p>
          <h2 class="h2">A family operation</h2>
          <p class="lead" style="margin-top:var(--sp-4)">Baby Cakes runs on a small team that sets up, serves, and packs out together. You'll see the same faces at your event that you see on the cart.</p>
        </div>
        <figure class="about__team-photo img-treat" data-reveal data-reveal-delay="80">
          <picture>
            <source type="image/webp" srcset="images/team-crew-640.webp 640w, images/team-crew-1000.webp 1000w, images/team-crew-1600.webp 1600w" sizes="(min-width: 940px) 52vw, 92vw">
            <img src="images/team-crew.jpg" width="1000" height="750" alt="The Baby Cakes crew in branded black tees with arms around each other, facing their event setup." loading="lazy" decoding="async">
          </picture>
        </figure>
      </div>
    </div>
  </section>

  {CTA_BAND}'''


# ---------------------------------------------------------------------- FAQ

FAQS = [
    ("How does pricing work?",
     "Every event is quoted individually. We price around guest count, travel, dietary needs, and any add-ons you want, which is why you won't find a price list on this site. Send the inquiry form and we'll come back with a number built for your event."),
    ("What do I need to send to get a quote?",
     "Your date, guest count, location, and which bars you're considering. Dietary needs and anything specific you're picturing help us get closer on the first pass. The form takes about a minute."),
    ("Where do you travel?",
     "Anywhere within 25 miles of Rochester Hills carries no travel fee, which covers most of Metro Detroit. We serve the rest of Michigan too, with a travel fee quoted case by case based on distance."),
    ("Can you accommodate gluten-free and vegan guests?",
     "Yes. We offer gluten-free and vegan pancakes on request for your events, and gluten-free and vegan toppings are available too. Flag it in your inquiry so we build it into the quote. We want everyone to be able to enjoy the Baby Cakes experience, because the best moments are shared."),
    ("What do you need from me on event day?",
     "Space for the cart and a spot for our team to work. We'll confirm the exact setup footprint, power, and timing with you before the day, since it changes depending on which bars you book and whether you're indoors or outside."),
    ("How far in advance should I book?",
     "As early as you can. Spring graduation season and summer weekends fill first. If your date is close, ask anyway, since we sometimes have room."),
    ("Can I book more than one bar for the same event?",
     "Yes, and plenty of hosts do. A pancake bar plus a mimosa cart is a common brunch pairing, and a flower bar alongside either one gives guests something to take home. Select everything you're considering on the inquiry form and we'll quote the combination."),
    ("Do you run the bar, or just drop it off?",
     "We run it. Our team arrives early, styles the setup, serves your guests through the event, and packs out clean. The mimosa cart includes a cart attendant."),
]

faq_schema = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in FAQS
    ],
}

import json

faq_body = f'''  <section class="page-head">
    <div class="shell shell--narrow">
      <p class="eyebrow">Good questions</p>
      <h1 class="page-head__title">FAQ</h1>
      <p class="lead page-head__lead">Pricing, travel, dietary needs, setup, and booking timelines. If your question isn't here, send it with your inquiry.</p>
    </div>
  </section>

  <section class="section">
    <div class="shell shell--narrow">
      <div class="faq">
        {"".join(f"""<details class="faq__item">
          <summary class="faq__q">{q}<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a"><p>{a}</p></div>
        </details>""" for q, a in FAQS)}
      </div>
    </div>
  </section>

  {CTA_BAND}'''


# --------------------------------------------------------------------- BOOK

book_body = f'''  <section class="page-head">
    <div class="shell shell--narrow">
      <p class="eyebrow">Inquiry to quote</p>
      <h1 class="page-head__title">Book Baby Cakes</h1>
      <p class="lead page-head__lead">Tell us about your event and we'll come back with a quote. Eight fields, about a minute.</p>
    </div>
  </section>

  <section class="section">
    <div class="shell shell--narrow">
      <div class="form-wrap" data-reveal>
        <!-- TODO: replace YOURFORMID with the real Formspree endpoint before launch.
             Formspree setup: create a form, copy its endpoint, paste it into the action below. -->
        <form class="quote-form" action="{FORMSPREE}" method="POST" data-quote-form>

          <div class="form-grid">
            <div class="field">
              <label for="name">Name</label>
              <input type="text" id="name" name="name" autocomplete="name" required>
            </div>

            <div class="field">
              <label for="email">Email</label>
              <input type="email" id="email" name="email" autocomplete="email" required>
            </div>

            <div class="field">
              <label for="phone">Phone</label>
              <input type="tel" id="phone" name="phone" autocomplete="tel" required>
            </div>

            <div class="field">
              <label for="event-date">Event date</label>
              <input type="date" id="event-date" name="event date" required>
            </div>

            <div class="field">
              <label for="guests">Guest count</label>
              <input type="number" id="guests" name="guest count" min="1" step="1" inputmode="numeric" placeholder="Approximate is fine" required>
            </div>

            <div class="field">
              <label for="location">Event location</label>
              <input type="text" id="location" name="location" placeholder="City, or venue name" required>
            </div>

            <fieldset class="fieldset field--full" data-service-group>
              <legend class="fieldset__legend">Which bars are you considering? <span class="opt">Pick any</span></legend>
              <div class="checks">
                <label class="check"><input type="checkbox" name="services" value="Pancake Bar"> Pancake Bar</label>
                <label class="check"><input type="checkbox" name="services" value="Ramen Bar"> Ramen Bar</label>
                <label class="check"><input type="checkbox" name="services" value="Flower Bar"> Flower Bar</label>
                <label class="check"><input type="checkbox" name="services" value="Mimosa Cart"> Mimosa Cart</label>
              </div>
            </fieldset>

            <div class="field field--full">
              <label for="dietary">Dietary needs <span class="opt">optional</span></label>
              <input type="text" id="dietary" name="dietary needs" placeholder="Gluten-free, vegan, allergies">
            </div>

            <div class="field field--full">
              <label for="message">Anything else? <span class="opt">optional</span></label>
              <textarea id="message" name="message" placeholder="Event type, timing, flavors you have your eye on, or what you're picturing."></textarea>
            </div>
          </div>

          <!-- Honeypot: bots fill hidden fields, people don't. -->
          <div class="hp" aria-hidden="true">
            <label for="company">Company</label>
            <input type="text" id="company" name="_gotcha" tabindex="-1" autocomplete="off">
          </div>

          <div class="form-note">
            <p>Quotes vary by guest count, travel, dietary needs, and add-ons. The more detail you send, the closer the first number lands.</p>
          </div>

          <div class="form-actions">
            <button class="btn btn--primary" type="submit">Send My Inquiry</button>
            <p class="small muted" data-form-status role="status" aria-live="polite" style="margin:0"></p>
          </div>
        </form>
      </div>

      <div class="book__aside" data-reveal>
        <div>
          <h2 class="footer__title">Prefer to talk?</h2>
          <!-- TODO: replace the placeholder contact details. -->
          <p class="footer__contact"><a href="tel:{TEL_HREF}">{TEL_TEXT}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <div>
          <h2 class="footer__title">Service area</h2>
          <p class="small muted">Free travel within 25 miles of Rochester Hills. Statewide Michigan available, travel quoted case by case.</p>
        </div>
        <div>
          <h2 class="footer__title">What happens next</h2>
          <p class="small muted">We read every inquiry and reply with a quote. If your date is already booked, we'll tell you straight away.</p>
        </div>
      </div>
    </div>
  </section>'''


# ------------------------------------------------------------------- WRITE

PAGES = [
    ("services.html",
     "Pancake, Ramen, Flower Bar &amp; Mimosa Cart Catering MI",
     "Pancake bar, ramen bar, flower bar, and mimosa cart catering for Michigan events. Full menus, toppings, and what is included in each mobile bar.",
     services_body, ""),
    ("gallery.html",
     "Gallery | Mobile Dessert Bar Catering Photos, Michigan",
     "Photos from real Baby Cakes by Brit events across Michigan: pancake bar setups, ramen bars, mimosa carts, and dessert stations at weddings and parties.",
     gallery_body, ""),
    ("testimonials.html",
     "Reviews | Baby Cakes by Brit, Michigan Catering",
     "Reviews from Michigan weddings, showers, graduation parties, and communions catered by Baby Cakes by Brit. Published verbatim.",
     testimonials_body, ""),
    ("about.html",
     "About Brit | Mobile Event Catering, Rochester Hills MI",
     "Meet Brittnay, the founder of Baby Cakes by Brit. From a mini pancake pop-up to four mobile event bars serving Metro Detroit and Michigan.",
     about_body, ""),
    ("faq.html",
     "FAQ | Pricing, Travel &amp; Booking | Baby Cakes by Brit",
     "How quotes work, where we travel in Michigan, gluten-free and vegan options, setup requirements, and how far ahead to book your event.",
     faq_body,
     '<script type="application/ld+json">\n'
     + json.dumps(faq_schema, indent=2) + '\n</script>\n'),
    ("book.html",
     "Book Now | Request a Quote | Baby Cakes by Brit",
     "Request a quote for pancake bar, ramen bar, flower bar, or mimosa cart catering in Metro Detroit and across Michigan. Send your date and guest count.",
     book_body, ""),
]

for slug, title, desc, body, extra in PAGES:
    Path(slug).write_text(page(slug, title, desc, body, extra), encoding="utf-8")
    print(f"wrote {slug}")
