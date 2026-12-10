#!/usr/bin/env python3
"""Builds the DSPTCH Design static site into ../site (Netlify-ready) and a preview entry page.

All projects live in PROJECTS below. To add a project: add one entry (and its images in
site/images/work/), then run:  python3 build.py
"""
import html, json, os, shutil, pathlib

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "site"
EMAIL = "hello@dsptchdesign.com"
PHONE = "(773) 270-1730"
PHONE_TEL = "+17732701730"
INSTAGRAM = "https://www.instagram.com/dsptchdesign"

# ---------------------------------------------------------------- projects
# type: "website" or "creative".  basis: "Bespoke engagement" | "DSPTCH package" | "Studio project"
# images: list of filenames in images/work/<slug>/ (first is the cover). Empty = placeholder.
PROJECTS = [
    # ---- Websites: DSPTCH studio sites (live). Shown first.
    dict(slug='alden-mercer', name='Alden & Mercer', hero_full=True, no_pair=True, thumb="thumb.jpg", type="website", label="Law", basis="Studio project", url='https://alden-mercer.netlify.app',
         deliverables="Brand identity, copy, website design and build", color="#D9D5CF", featured=True,
         summary='A boutique business law firm site with an editorial serif voice, a practice-area guide and an insights section.', images=[f"{i:02d}.jpg" for i in range(1, 9)]),
    dict(slug='xenro', name='Xenro', hero_full=True, type="website", label="Logistics", basis="Studio project", url='https://xenro.netlify.app',
         deliverables="Brand identity, copy, website design and build", color="#D9D5CF", featured=True,
         summary='A freight, storage and distribution site with a quick-quote form in the hero and a clear path from first pickup to final handoff.', images=[f"{i:02d}.jpg" for i in range(1, 7)], thumb="thumb.jpg"),
    dict(slug='vela-aesthetics', name='VELA Aesthetics', hero_full=True, thumb="thumb.jpg", type="website", label="Med spa", basis="Studio project", url='https://vela-aesthetics.netlify.app',
         deliverables="Brand identity, copy, website design and build", color="#D9D5CF", featured=True,
         summary='A New York med spa site built around a monumental wordmark, an editorial grid and calm, considered copy.', images=[f"{i:02d}.jpg" for i in range(1, 6)]),
    dict(slug='merrick', name='Merrick Roofing', hero_full=True, thumb="thumb.jpg", no_pair=True, type="website", label="Roofing", basis="Studio project", url='https://merrick-roofing.netlify.app',
         deliverables="Copy, website design and build", color="#D9D5CF", featured=True,
         summary="A family-run North Shore roofing company site built for Chicago weather: proof up front, a clear path to a free inspection, and an estimate form.", images=[f"{i:02d}.jpg" for i in range(1, 8)]),
    dict(slug='arena', name='ARENA', no_pair=True, hero_full=True, thumb="thumb.jpg", type="website", label="Men's health", basis="Studio project", url='https://arena-health.netlify.app',
         deliverables="Brand identity, copy, website design and build", color="#D9D5CF", featured=True,
         summary="A physician-led men's health and longevity clinic site, with photography that carries charge and copy built on restraint.", images=[f"{i:02d}.jpg" for i in range(1, 7)]),
    dict(slug='qubik', name='QUBIK', hero_full=True, thumb="thumb.jpg", no_pair=True, type="website", label="Engineering", basis="Studio project", url='https://qubik-ae.netlify.app',
         deliverables="Brand identity, copy, website design and build", color="#D9D5CF", featured=True,
         summary='An architectural engineering firm site for commercial and industrial building: hard edges and photography-led layouts.', images=[f"{i:02d}.jpg" for i in range(1, 7)]),
    dict(slug='skinlab', name='Skin LAB', hero_full=True, thumb="thumb.jpg", no_pair=True, type="website", label="Medical aesthetics", basis="Studio project", url='https://skinlab-birmingham.netlify.app',
         deliverables="Copy, website design and build", color="#D9D5CF",
         summary='A physician-led medical aesthetics clinic site: a calm editorial voice, treatments matched to concerns, and clear pricing.', images=[f"{i:02d}.jpg" for i in range(1, 7)]),
    dict(slug='davyn', name='DAVYN', hero_full=True, thumb="thumb.jpg", type="website", label="Dental", basis="Studio project", url='https://davyn.netlify.app',
         deliverables="Brand identity, copy, website design and build", color="#D9D5CF",
         summary='A boutique dental studio site with framed photography, frosted navigation and a consultation flow that puts nervous patients at ease.', images=[f"{i:02d}.jpg" for i in range(1, 7)]),
    dict(slug='arlo', name='ARLO Plumbing', hero_full=True, thumb="thumb.jpg", no_pair=True, type="website", label="Plumbing", basis="Studio project", url='https://arlo-plumbing.netlify.app',
         deliverables="Copy, website design and build", color="#D9D5CF",
         summary="A Chicago plumbing team site with flat-rate clarity, 24/7 emergency service front and center, and a quick request flow.", images=[f"{i:02d}.jpg" for i in range(1, 7)]),
    # ---- Creative: brand work for the concept sites (pair = the matching website case study)
    dict(slug="xenro-brand", name="Xenro", type="creative", thumb="thumb.jpg", label="Brand identity", basis="Studio project",
         deliverables="Logo and identity system, color palette, fleet livery, signage, uniforms and merch, packaging, out-of-home, social, app icon",
         color="#D6D3CC", summary="A logistics brand built on one idea: forward motion. The arrow-and-X mark carries through everything, from trailer livery and hi-vis to billboards, social posts and the app icon.",
         images=[f"{i:02d}.jpg" for i in range(1, 12)]),
    dict(slug="alden-mercer-brand", name="Alden & Mercer", type="creative", label="Brand identity", basis="Studio project",
         deliverables="Monogram and wordmark, color palette, business cards, presentation folder, out-of-home, digital display, social",
         color="#D6D3CC", summary="A business law brand built on composure: a precise AM monogram, a classic serif wordmark and a quiet navy-and-mint palette, carried from the business card to the subway platform.",
         images=[f"{i:02d}.jpg" for i in range(1, 11)]),
    dict(slug="vela-brand", name="VELA", type="creative", thumb="thumb.jpg", label="Brand identity", basis="Studio project",
         deliverables="Monogram and wordmark, color palette, signage, stationery, uniforms, packaging and totes, posters, social",
         color="#D6D3CC", summary="A New York med spa brand built on restraint: a fine-line VA monogram, a wide-set wordmark and a deep green and olive palette, carried from the front door to the treatment room.",
         images=[f"{i:02d}.jpg" for i in range(1, 12)]),
    dict(slug="davyn-brand", name="DAVYN", type="creative", thumb="thumb.jpg", label="Brand identity", basis="Studio project",
         deliverables="Icon and wordmark, color palette, exterior signage, stationery, apparel and merch, in-clinic posters, out-of-home",
         color="#D6D3CC", summary="A dental brand designed to calm before the first appointment: a flowing D mark, navy and mint on soft neutrals, and patient-first imagery from the street sign to the waiting room.",
         images=[f"{i:02d}.jpg" for i in range(1, 11)]),
    dict(slug="arena-brand", name="ARENA", type="creative", thumb="thumb.jpg", label="Brand identity", basis="Studio project",
         deliverables="Wordmark, color palette, business cards, signage, product packaging, member ID, apparel, out-of-home",
         color="#D6D3CC", summary="A men's health brand with quiet confidence: a wide-tracked wordmark in black and gold, carried through signage, packaging, member cards, apparel and campaign imagery.",
         images=[f"{i:02d}.jpg" for i in range(1, 10)]),
    dict(slug="qubik-brand", name="QUBIK", type="creative", thumb="thumb.jpg", label="Brand identity", basis="Studio project",
         deliverables="Logo and block mark, color palette, stationery, site hoarding, office and site signage, safety gear",
         color="#D6D3CC", summary="An engineering identity built from the block: a square mark and wide wordmark in black, concrete grey and safety orange, from drawing sets and hoardings to hard hats on site.",
         images=[f"{i:02d}.jpg" for i in range(1, 11)]),
    # ---- Creative: work carried over from the previous dsptchdesign.com (old WordPress slug in `old`)
    dict(slug='bloved', name='Bloved', type="creative", label='Identity · Packaging · Website', basis="Bespoke engagement", old='bloved', upl='2021/06',
         deliverables='Logo identity, style guide, packaging, website', color="#D6D3CC", summary='A refreshed identity for a cannabis wellness brand made for women: a relaxed, natural voice with an upbeat, energetic look.', images=['Bloved_Mockup.jpg', 'Bloved_Logo.jpg', 'Bloved_homepage-u.jpg', 'Bloved_Cans04.jpg', 'Bloved_Cans03.jpg', 'Bloved_Cans02.jpg', 'Bloved_Cans01.jpg', 'bloved_brand-guide_05.jpg', 'bloved_brand-guide_04.jpg', 'bloved_brand-guide_03.jpg', 'bloved_brand-guide_02.jpg', 'bloved_brand-guide_01.jpg']),
    dict(slug='vitalitea', name='Vitalitea', type="creative", label='Packaging · Identity', basis="Bespoke engagement", old='vitalitea', upl='2023/02',
         deliverables='Visual identity and packaging', color="#D6D3CC", summary='Packaging for a CBD hemp beverage: bold type, striking imagery and a science-inspired palette built to earn trust on the shelf.', images=['Vitalitea_Mock-2.jpg', 'Vitalitea_Mock-1.jpg', 'Vitalitea_Mock-3.jpg']),
    dict(slug='rise-cannabis', name='Rise Cannabis', type="creative", label='Identity · Packaging · Website', basis="Bespoke engagement", old='rise-cannabis', upl='2023/02',
         deliverables='Rebrand, packaging, website', color="#D6D3CC", summary='A rebrand and new website for a multi-state cannabis brand, built to keep pace with a market where the rules keep changing.', images=['Rise_Mock-4.jpg', 'Rise_Mock-2.jpg', 'Rise_Mock-1.jpg', 'Rise_Mock-3.jpg', 'Rise_Mock-7.jpg', 'Rise_Mock-6.jpg', 'Rise_Mock-5.jpg']),
    dict(slug='overseas-strategies', name='Overseas Strategies', type="creative", label='Identity · Print · Website', basis="Bespoke engagement", old='overseas', upl='2021/06',
         deliverables='Rebrand, print, website', color="#D6D3CC", summary='A rebrand and aesthetic overhaul for an international business development and training consultancy.', images=['OS_Bizcard_Mock.jpg', 'OS_Identity.png', 'OS_Homepage-u.jpg', 'OS_AboutPage-u.jpg']),
    dict(slug='oneness', name='Oneness', type="creative", label='Identity · Website', basis="Bespoke engagement", old='oneness', upl='2021/06',
         deliverables='Visual identity, website', color="#D6D3CC", summary='A visual identity for a whole-plant hemp water, with a mark that brings together yoga and technology.', images=['Oneness_Mock-4.jpg', 'Oneness_Mock-2.jpg', 'Oneness_Mock-3.jpg', 'Oneness_Mock-1-u.jpg']),
    dict(slug='plus-red-elixir', name='+RED Elixir', type="creative", label='Website', basis="Bespoke engagement", old='plus-red-elixir', upl='2023/02',
         deliverables='Website', color="#D6D3CC", summary='An energetic online presence for a premium energy drink brand five years in development.', images=['iMac-01-Standard-Mockup.jpg', 'iPhone-12-01-Standard-Mockup-1.jpg', 'iPhone-13-scenes-2-1.jpg', 'Red_Homepage-Desktop-u.jpg', 'PRE_Blog-u.jpg']),
    dict(slug='logi-analytics', name='Logi Analytics', type="creative", label='Advertising · Landing pages', basis="Bespoke engagement", old='logi', upl='2021/06',
         deliverables='Brand advertising, landing page', color="#D6D3CC", summary='Brand advertising and landing pages to set a developer-grade analytics company apart from its competitors.', images=['Logi_Ads.jpg', 'LA_BrandAd_4.jpg', 'LA_BrandAd_2.jpg', 'LA_BrandAd_1.jpg', 'LA_BrandAd_3.jpg', 'Logi_LandingPage_u.jpg']),
    dict(slug='exwrks', name='ExWrks', type="creative", label='Identity', basis="Bespoke engagement", old='exwrks', upl='2021/06',
         deliverables='Logo identity', color="#D6D3CC", summary='A logo that balances soft luxury with technical precision for a furniture and home decor brand.', images=['ExWrks_IDmockup01.jpg', 'ExWrks_IDmockup.jpg']),
    dict(slug='art-of-property', name='Art of Property', type="creative", label='Product UI', basis="Bespoke engagement", old='aop', upl='2021/06',
         deliverables='Product UI design', color="#D6D3CC", summary='A modern interface for a real estate platform that connects people with expert advice on demand.', images=['AOP-Mockupe.jpg', 'AOP-Home-u.jpg', 'AOP-Browse-u.jpg']),
]

# Images for the homepage Services accordion: put files in images/services/ with these names.
SERVICE_IMAGES = {"websites": "websites.jpg", "design": "design-support.jpg", "visibility": "visibility.jpg"}

PACKAGES = [
    dict(name="Refresh", price="$3,500", pages="Up to 5 pages", cta="Choose Refresh",
         summary="A sharp, professional site for businesses with straightforward content.",
         short=["One established design direction", "Responsive build + contact form", "Basic technical setup", "One revision round"],
         full=["Up to 5 standard pages", "Client-approved copy", "One established design direction", "Responsive implementation",
               "Standard contact form", "Basic technical setup", "One consolidated revision round"]),
    dict(name="Elevate", price="$5,500", pages="Up to 10 pages", cta="Choose Elevate",
         summary="More pages and a more refined design treatment.",
         short=["More refined design treatment", "Light copy editing", "Core technical SEO setup", "Two revision rounds"],
         full=["Up to 10 standard pages", "More refined design treatment", "Light copy editing", "Responsive implementation",
               "Core technical SEO setup", "Two consolidated revision rounds"]),
    dict(name="Accelerate", price="$9,500", pages="Up to 15 pages", cta="Discuss Accelerate",
         summary="Messaging, copy and customization for a bigger step forward.",
         short=["Focused messaging workshop", "Selected copywriting", "Additional layout customization", "Analytics + search-readiness review"],
         full=["Up to 15 standard pages", "Focused messaging workshop", "Selected copywriting", "Additional layout customization",
               "Analytics setup", "Initial search-readiness review"]),
]

PLANS = [
    dict(name="Starter", price="$5,000", hours="50 hours / month", cta="Discuss Starter",
         summary="Steady support for everyday brand and marketing needs."),
    dict(name="Growth", price="$8,000", hours="80 hours / month", cta="Discuss Growth",
         summary="More capacity for active campaigns and content calendars."),
    dict(name="Pro", price="$12,000", hours="120 hours / month", cta="Discuss Pro",
         summary="A dedicated level of output for high-volume teams."),
]

NAV = [("websites.html", "Websites"), ("design-support.html", "Design Support"), ("work.html", "Work"), ("about.html", "About")]

LOGO_PATH = (HERE / "logo-path.txt").read_text().strip()

e = html.escape


# ---------------------------------------------------------------- partials
ORG_LD = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "DSPTCH Design",
    "url": "https://dsptchdesign.com/", "email": EMAIL, "telephone": PHONE_TEL, "sameAs": [INSTAGRAM],
    "description": "Premium, fixed-scope websites and on-demand creative support."})


# Google Tag Manager. Paste the container ID (GTM-XXXXXXX) here to turn tracking on site-wide.
# The Meta Pixel and its "lead" event are configured inside GTM, not in this code.
GTM_ID = "GTM-PWD64Z9H"


def gtm_head():
    if not GTM_ID:
        return ""
    return f"""<script>window.dataLayer=window.dataLayer||[];(function(w,d,s,l,i){{w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>
"""


def gtm_body():
    if not GTM_ID:
        return ""
    return f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'


def lead_event(source):
    """Fires a 'lead' event into the dataLayer on a thank-you page, for the Meta Pixel / ads conversion."""
    return f"<script>window.dataLayer=window.dataLayer||[];window.dataLayer.push({{event:'lead',lead_source:'{source}'}});</script>"


def head(title, desc, full=True):
    meta = f"""<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300..700&display=swap">
<link rel="stylesheet" href="styles.css">"""
    if not full:
        return meta + "\n"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{meta}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<script type="application/ld+json">{ORG_LD}</script>
{gtm_head()}</head>
<body>
{gtm_body()}"""


SPRITE = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="logo" viewBox="0 0 742.27 131.612"><path fill="currentColor" d="{LOGO_PATH}"/></symbol></svg>\n'


def nav(active="", minimal=False):
    if minimal:
        return f"""<nav class="nav" aria-label="Main">
      <a href="index.html" aria-label="DSPTCH Design home"><svg class="logo"><use href="#logo"/></svg></a>
      <a class="btn or" href="#get-started">Get My Free Design</a>
    </nav>"""
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == active else ""}>{t}</a>' for h, t in NAV)
    links += '<a class="m" href="start.html">Start a Project</a>'
    return f"""<nav class="nav" aria-label="Main">
      <a href="index.html" aria-label="DSPTCH Design home"><svg class="logo"><use href="#logo"/></svg></a>
      <div class="links" id="site-links">{links}</div>
      <div class="navr"><a class="btn or" href="start.html">Start a Project</a><button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-links">Menu</button></div>
    </nav>"""


def page_hero(active, eyebrow, h1, sub=None, ctas="", extra="", plain=False, video=None, bg=None):
    bot = ""
    if sub or ctas:
        bot = f'<div class="hero-bot">{f"<p>{sub}</p>" if sub else ""}{f"<div class=ctas>{ctas}</div>" if ctas else ""}</div>'
    vid = ""
    if video:
        vid = (f'<video class="hero-video" autoplay muted loop playsinline preload="auto" poster="images/video/{video}.jpg" aria-hidden="true">'
               f'<source src="images/video/{video}.mp4" type="video/mp4"></video><div class="hero-shade" aria-hidden="true"></div>')
    if bg:
        vid += '<div class="hero-shade" aria-hidden="true"></div>'
    style = f' style="background-image:url(\'{bg}\')"' if bg else ""
    return f"""<div class="top{' plain' if plain else ''}{' has-video' if video else ''}{' has-bg' if bg else ''}"{style}>
  {vid}
  <div class="wrap">
    {nav(active)}
    <header class="phero">
      <span class="dot">{eyebrow}</span>
      <h1>{h1}</h1>
      {bot}
    </header>
    {extra}
  </div>
</div>
"""


def footer(close_h="It's time for an upgrade.", close_cta=("start.html", "Start Your Website"), show_close=True):
    close = ""
    if show_close:
        close = f"""<div class="close">
    <h2>{close_h}</h2>
    <a class="btn or" href="{close_cta[0]}">{close_cta[1]}</a>
  </div>"""
    return f"""<section class="wrap">
  {close}
  <footer class="foot">
    <span class="contact"><span class="mail">{EMAIL}</span><a class="tel" href="tel:{PHONE_TEL}">{PHONE}</a><a class="ig" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="DSPTCH Design on Instagram"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg><span>Instagram</span></a></span>
    <ul><li><a href="websites.html">Websites</a></li><li><a href="packages.html">Packages</a></li><li><a href="design-support.html">Design Support</a></li><li><a href="work.html">Work</a></li><li><a href="about.html">About</a></li><li><a href="blog.html">Blog</a></li><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li></ul>
  </footer>
  <svg class="logo giant" aria-hidden="true"><use href="#logo"/></svg>
  <div class="end"></div>
</section>
"""


def tail(full=True):
    s = '<script src="site.js"></script>\n'
    return s + ("</body>\n</html>\n" if full else "")


def have(path):
    return (HERE / "images" / path).exists()


def img_block(p, i=0, ph="Project image"):
    imgs = [x for x in (p.get("images") or []) if have(f"work/{p['slug']}/{x}")]
    if i < len(imgs):
        return f'<img src="images/work/{p["slug"]}/{imgs[i]}" alt="{e(p["name"])}" loading="lazy">'
    return f'<i style="background:{p["color"]}"></i><span class="ph">{ph}</span>'


def svc_img(key, fallback):
    f = SERVICE_IMAGES[key]
    if have(f"services/{f}"):
        return f'<div class="img"><img src="images/services/{f}" alt="" loading="lazy"></div>'
    return f'<div class="img"><i style="background:{fallback}"></i></div>'


def card(p):
    tag = '<span class="tag">Website</span>' if p["type"] == "website" else ""
    if p.get("placeholder"):
        return (f'<div class="card" data-type="{p["type"]}"><div class="img">{img_block(p, 0, "New website example")}{tag}</div>'
                f'<div class="cap"><b>{e(p["name"])}</b><span>{e(p["label"])}</span></div></div>')
    t = p.get("thumb")
    cover = (f'<img class="thumb" src="images/work/{p["slug"]}/{t}" alt="{e(p["name"])}" loading="lazy">'
             if t and have(f"work/{p['slug']}/{t}") else img_block(p))
    return (f'<a class="card" href="project-{p["slug"]}.html" data-type="{p["type"]}"><div class="img">{cover}{tag}</div>'
            f'<div class="cap"><b>{e(p["name"])}</b><span>{e(p["label"])}</span></div></a>')


def pk_cards(full=False, link_all=True):
    out = []
    for i, p in enumerate(PACKAGES):
        items = p["full"] if full else p["short"]
        sum_ = f'<p class="sum">{p["summary"]}</p>' if full else ""
        cls = "btn or" if i == 1 else "btn ghost"
        out.append(f'<article class="pkc{" hl" if i == 1 else ""}"><div class="t"><h3>{p["name"]}</h3><span>{p["pages"]}</span></div>'
                   f'<div class="price">{p["price"]}</div>{sum_}<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>'
                   f'<a class="{cls}" href="start.html?package={p["name"].lower()}">{p["cta"]}</a></article>')
    return '<div class="pk">' + "".join(out) + "</div>"


def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


FAQ = {
    "own": ("Who owns the finished site?", "You own the agreed website assets and your domain. Hosting, third-party licenses and code handoff terms are defined in your agreement."),
    "edit": ("Can we update the website ourselves?", "Yes. Add our Content Editing setup for a one-time $499. We connect a simple editor to the parts of the site you'll change most, like text, images, team members and blog posts, and walk you through it. The layout and design stay protected, so nothing breaks. Prefer to hand it off? Ask about ongoing support instead."),
    "content": ("What happens to our current content?", "We review it with you during scoping. Packages assume client-approved copy; extensive content migration is scoped separately."),
    "pages": ("What if we need additional pages?", "Additional pages and functionality are scoped and priced separately, before any work on them begins."),
    "rank": ("Will my site rank in Google or AI search?", "We build on sound technical foundations, but no provider can guarantee rankings or AI recommendations."),
    "rev": ("How do revisions work?", "Each package includes a defined number of consolidated feedback rounds. Additional changes are quoted separately."),
    "custom": ("What if I need custom strategy?", "We'll recommend a custom engagement when your needs go beyond a fixed package."),
    "time": ("How long will it take?", "We confirm a timeline with your scope. The schedule starts once content, access and approvals are in."),
    "need": ("What will you need from me?", "Accurate content, brand assets, domain access, timely approvals and one decision-maker for feedback."),
    "incl": ("What is included?", "Design direction, responsive layouts, an agreed page count, standard forms, basic technical SEO setup, QA and handoff. Final inclusions vary by package."),
}

pages = {}


# ---------------------------------------------------------------- home
def home(full=True):
    feat = [p for p in PROJECTS if p.get("featured")][:6]
    return head("DSPTCH Design — Exceptional websites", "Premium, fixed-scope websites and on-demand creative support from DSPTCH Design.", full) + SPRITE + f"""<div class="top">
  <div class="wrap">
    {nav()}
    <header class="hero">
      <span class="dot">Websites + Creative Support</span>
      <h1>Exceptional websites. <span>Without the agency complexity.</span></h1>
      <div class="hero-bot">
        <p>Polished, professional websites with thoughtful design, straightforward pricing, and a streamlined process.</p>
        <div class="ctas"><a class="btn or" href="websites.html">Explore Websites</a><a class="btn ghost" href="work.html">See Our Work</a></div>
      </div>
    </header>
    <section class="about">
      <span class="dot">About DSPTCH</span>
      <h2>A better website changes how people see your business. <span>Experienced creative direction, clear deliverables, and a process designed to reduce friction.</span></h2>
    </section>
  </div>
</div>

<section class="wrap sec" id="work">
  <div class="head"><h2>Selected work</h2><a class="btn ghost" href="work.html">View all work</a></div>
  <div class="grid">{"".join(card(p) for p in feat)}</div>
</section>

<section class="dark">
  <div class="wrap sec">
    <div class="head"><h2>Services</h2><span class="dot">Two ways to work with us</span></div>
    <div class="rows">
      <details class="row" open>
        <summary><h3>Websites</h3><span class="plus" aria-hidden="true">+</span></summary>
        <div class="body">
          <div><p>Premium websites, built a smarter way. Experienced design judgment and efficient production, without a traditional agency engagement.</p><a class="btn or" href="packages.html">View Packages</a></div>
          {svc_img("websites", "radial-gradient(60% 70% at 70% 30%,rgba(232,0,90,.55),transparent 70%),#1A1A1A")}
          <ul class="checks"><li>Design direction</li><li>Responsive layouts</li><li>Forms and lead capture</li><li>Technical SEO setup</li><li>QA and handoff</li></ul>
        </div>
      </details>
      <details class="row">
        <summary><h3>Design Support</h3><span class="plus" aria-hidden="true">+</span></summary>
        <div class="body">
          <div><p>Your design team, on demand. Flexible creative support for campaigns, presentations, social content and everyday brand needs.</p><a class="btn or" href="design-support.html">Explore Plans</a></div>
          {svc_img("design", "radial-gradient(60% 70% at 30% 40%,rgba(110,60,200,.5),transparent 70%),#1A1A1A")}
          <ul class="checks"><li>Marketing materials</li><li>Presentations</li><li>Social creative</li><li>Campaign assets</li><li>Packaging</li></ul>
        </div>
      </details>
      <details class="row">
        <summary><h3>Search &amp; Visibility</h3><span class="plus" aria-hidden="true">+</span></summary>
        <div class="body">
          <div><p>A beautiful website is the starting point. Ask about search-ready foundations and ongoing content and visibility support.</p><a class="btn or" href="start.html">Ask About It</a></div>
          {svc_img("visibility", "radial-gradient(50% 60% at 60% 60%,rgba(255,60,60,.4),transparent 70%),#1A1A1A")}
          <ul class="checks"><li>Visibility audit</li><li>Content opportunities</li><li>Technical recommendations</li><li>Optional reporting</li></ul>
        </div>
      </details>
    </div>
  </div>
</section>

<section class="wrap sec">
  <div class="head"><h2>Website packages</h2><span class="dot">Clear scope, clear price</span></div>
  {pk_cards()}
  <p class="fine">Final scope is confirmed before work begins. E-commerce, complex integrations, photography, video and extensive content migration are scoped separately. <a class="tl" href="packages.html">Compare packages</a></p>
</section>

{footer()}""" + tail(full)


# ---------------------------------------------------------------- websites
def websites():
    web = [p for p in PROJECTS if p["type"] == "website"][:3]
    return head("Websites — DSPTCH Design", "Premium websites, built a smarter way. Fixed-scope packages from $3,500.") + SPRITE + page_hero(
        "websites.html", "Websites", "Premium websites. <span>A smarter way to build.</span>",
        "We combine experienced design judgment with efficient production to create modern websites without a traditional agency engagement.",
        '<a class="btn or" href="packages.html">View Packages</a><a class="btn ghost" href="website-work.html">See Website Work</a>',
        extra="""<section class="about">
      <span class="dot">The problem</span>
      <h2>Your business has evolved. Your website hasn't. <span>We help you build a digital presence that reflects the quality of what you do.</span></h2>
    </section>""") + f"""
<section class="wrap sec">
  <div class="cols3">
    <div><span class="dot">Designed to impress</span><h3>Refined typography, composition and hierarchy.</h3><p>Every page is art directed, so your site looks considered rather than assembled.</p></div>
    <div><span class="dot">Simple to navigate</span><h3>A clearly defined process and scope.</h3><p>You know what you're getting, what it costs and what we need from you before work starts.</p></div>
    <div><span class="dot">Ready to work</span><h3>Responsive pages, lead capture and technical foundations.</h3><p>Built to look right on every screen and to turn visits into inquiries.</p></div>
  </div>
</section>

<section class="dark">
  <div class="wrap sec">
    <div class="split">
      <span class="dot">What's included</span>
      <div class="body">
        <h2 class="h2s">Everything a professional website needs.</h2>
        <ul class="tags"><li>Design direction</li><li>Responsive layouts</li><li>Agreed page count</li><li>Standard forms</li><li>Basic technical SEO setup</li><li>QA and handoff</li></ul>
        <p class="mute">Final inclusions vary by package.</p>
      </div>
    </div>
  </div>
</section>

<section class="wrap sec">
  <div class="head"><h2>See what better<br>can look like</h2><a class="btn ghost" href="website-work.html">See Website Work</a></div>
  <div class="grid">{"".join(card(p) for p in web)}</div>
</section>

<section class="dark">
  <div class="wrap sec">
    <div class="head"><h2>How it works</h2><span class="dot">Four steps to launch</span></div>
    <ol class="steps">
      <li><h3>Align on scope and assets</h3><p>We confirm the package, page list and everything we need from you.</p></li>
      <li><h3>Build the agreed pages</h3><p>Design direction first, then responsive pages built to that direction.</p></li>
      <li><h3>Review through consolidated feedback</h3><p>One clear round of notes at a time, from one decision-maker.</p></li>
      <li><h3>Test and launch</h3><p>Checked on every screen size, then launched and handed off.</p></li>
    </ol>
  </div>
</section>

<section class="wrap sec">
  <div class="head"><h2>Three ways<br>to get started</h2><span class="dot">Transparent deliverables, clear boundaries</span></div>
  {pk_cards()}
  <p class="fine"><a class="tl" href="packages.html">Compare packages in detail</a></p>
</section>

<section class="wrap sec tight">
  <div class="split">
    <span class="dot">Questions</span>
    {faq([FAQ["edit"], FAQ["content"], FAQ["own"], FAQ["pages"]])}
  </div>
</section>

{footer("Let's build something your business can be proud of.")}""" + tail()


# ---------------------------------------------------------------- packages
def packages():
    return head("Website Packages — DSPTCH Design", "Refresh, Elevate and Accelerate: fixed-scope website packages from $3,500.") + SPRITE + page_hero(
        "websites.html", "Website Packages", "A better website. <span>A clear starting point.</span>",
        "Choose the level of support that fits your business. We confirm the final scope before work begins.") + f"""
<section class="wrap sec">
  {pk_cards(full=True)}
</section>

<section class="wrap">
  <div class="split">
    <span class="dot">Scope transparency</span>
    <div class="body">
      <h2 class="h2s">Not included unless separately scoped.</h2>
      <ul class="tags"><li>E-commerce</li><li>Complex integrations</li><li>Custom applications</li><li>Extensive content migration</li><li>Major copywriting</li><li>Photography</li><li>Video</li><li>Legal compliance audits</li><li>Maintenance</li><li>Additional revisions</li></ul>
    </div>
  </div>
  <div class="split">
    <span class="dot">Add-on</span>
    <div class="body">
      <h2 class="h2s">Content Editing, $499.</h2>
      <p class="lede mute">Update your own text, images, team and blog posts through a simple editor. We set it up, protect the design and show you how it works. One-time fee, added to any package.</p>
    </div>
  </div>
  <div class="split">
    <span class="dot">Timing</span>
    <div class="body">
      <h2 class="h2s">Your schedule starts when your content does.</h2>
      <p class="lede mute">Delivery windows begin once content, access and approvals are received. We confirm your timeline as part of scoping.</p>
    </div>
  </div>
</section>

<section class="wrap sec">
  <div class="split">
    <span class="dot">Questions</span>
    {faq([FAQ["rev"], FAQ["pages"], FAQ["own"], FAQ["rank"], FAQ["custom"]])}
  </div>
</section>

{footer("Not sure where you fit?", ("start.html", "Get a Recommendation"))}""" + tail()


# ---------------------------------------------------------------- work pages
def work():
    return head("Work — DSPTCH Design", "Selected websites, identities, campaigns and creative systems.") + SPRITE + page_hero(
        "work.html", "Our Work", "Work that makes <span>an impression.</span>",
        "Selected projects across websites, identities, campaigns and creative systems.") + f"""
<section class="wrap sec">
  <div class="head">
    <div class="filters" role="group" aria-label="Filter work">
      <button type="button" data-filter="website" aria-pressed="true">Websites</button>
      <button type="button" data-filter="creative" aria-pressed="false">Creative</button>
      <button type="button" data-filter="all" aria-pressed="false">All</button>
    </div>
    <span class="dot" data-count>{len(real())} projects</span>
  </div>
  <div class="grid" data-grid>{"".join(card(p).replace('class="card"', 'class="card" hidden', 1) if p["type"] != "website" else card(p) for p in PROJECTS)}</div>
</section>

{footer("Have something in mind?", ("start.html", "Start a Project"))}""" + tail()


def website_work():
    web = [p for p in PROJECTS if p["type"] == "website"]
    return head("Website Work — DSPTCH Design", "Websites shaped by thoughtful design and a clear purpose.") + SPRITE + page_hero(
        "work.html", "Website Work", "Websites worth <span>a closer look.</span>",
        "A selection of digital experiences shaped by thoughtful design and a clear purpose.",
        '<a class="btn or" href="packages.html">Explore Packages</a>') + f"""
<section class="wrap sec">
  <div class="grid">{"".join(card(p) for p in web)}</div>
</section>

<section class="dark">
  <div class="wrap sec">
    <div class="head"><h2>A stronger<br>first impression</h2><span class="dot">Before and after</span></div>
    <div class="ba">
      <div class="img" style="background:#1A1A1A"><span class="lbl">Before</span></div>
      <div class="img" style="background:#2A1420"><span class="lbl">After</span></div>
    </div>
    <p class="fine" style="color:var(--dark-mute)">Real before-and-after redesigns, shown with permission.</p>
  </div>
</section>

{footer("See what your website could become.", ("packages.html", "Explore Packages"))}""" + tail()


def gallery(p):
    """Every image after the cover, at its natural shape. Landscape images run full width; tall ones sit in pairs."""
    from PIL import Image
    imgs = [x for x in (p.get("images") or []) if have(f"work/{p['slug']}/{x}")][1:]
    if not imgs:
        return ('<div class="gallery"><div class="wide"><div class="img">' + img_block(p, 9, "Project image") +
                '</div></div><div><div class="img">' + img_block(p, 9, "Project image") + '</div></div><div><div class="img">' +
                img_block(p, 9, "Project image") + '</div></div></div>')
    info = []
    for x in imgs:
        w, h = Image.open(HERE / "images" / "work" / p["slug"] / x).size
        info.append((x, w, h, h > w * 1.05))
    # keep tall images side by side: pair each tall image with the next tall one
    talls = [] if p.get("no_pair") else [i for i in info if i[3]]
    order, used = [], set()
    for it in info:
        if it[0] in used: continue
        if it[3]:
            mate = next((t for t in talls if t[0] not in used and t[0] != it[0]), None)
            order.append((it, "g-tall" if mate else "g-solo")); used.add(it[0])
            if mate: order.append((mate, "g-tall")); used.add(mate[0])
        else:
            order.append((it, "g-wide")); used.add(it[0])
    out = [f'<figure class="{c}"><img src="images/work/{p["slug"]}/{x}" alt="{e(p["name"])}" width="{w}" height="{h}" loading="lazy"></figure>'
           for (x, w, h, _), c in order]
    return '<div class="gal">' + "".join(out) + "</div>"


def pair_block(p):
    """Cross-link a concept website and its brand case study."""
    q = next((x for x in PROJECTS if x["slug"] == p.get("pair")), None)
    if not q:
        return ""
    if q["type"] == "creative":
        kicker, line = "Beyond the website", f"We also designed the {e(q['name'])} brand: the identity system, fleet, signage, campaign and social."
        cta = "Explore the brand"
    else:
        kicker, line = "Built to work together", f"See how the {e(q['name'])} identity comes to life online, from the first click to the quote form."
        cta = "See the website"
    return f"""<section class="wrap sec tight">
  <a class="pair" href="project-{q['slug']}.html">
    <div class="img">{img_block(q)}</div>
    <div class="pair-txt"><span class="dot">{kicker}</span><h2 class="h2s">{line}</h2><span class="btn or" style="align-self:flex-start">{cta}</span></div>
  </a>
</section>
"""


def real():
    return [p for p in PROJECTS if not p.get("placeholder")]


def project(p, i):
    R = real(); n = len(R)
    prev, nxt = R[(i - 1) % n], R[(i + 1) % n]
    cta = ("packages.html", "Explore Website Packages") if p["type"] == "website" else ("design-support.html", "Explore Design Support")
    summary = p.get("summary") or "One concise sentence about the challenge and approach."
    story = p.get("story") or {}
    def sec(key, title, default):
        txt = story.get(key)
        body = f"<p class='lede'>{txt}</p>" if txt else f"<p class='lede mute'>{default}</p>"
        return f'<div class="split"><span class="dot">{title}</span><div class="body">{body}</div></div>'
    return head(f"{p['name']} — DSPTCH Design", summary) + SPRITE + page_hero(
        "work.html", e(p["label"]), e(p["name"]), e(summary),
        f'<a class="btn ghost" href="{p["url"]}" target="_blank" rel="noopener">Visit the live site</a>' if p.get("url") else "",
        bg=f"images/work/{p['slug']}/bg.jpg" if have(f"work/{p['slug']}/bg.jpg") else None) + f"""
<section class="wrap sec tight cs-hero {p['type']}{' full' if p.get('hero_full') else ''}"{f' style="--hero-pos:{p["hero_pos"]}"' if p.get("hero_pos") else ""}>
  <div class="img">{img_block(p, 0, "Cover image")}</div>
  <dl class="facts">
    <div><dt>Client</dt><dd>{e(p["name"])}</dd></div>
    <div><dt>Deliverables</dt><dd>{e(p["deliverables"])}</dd></div>
    <div><dt>Type</dt><dd>{"Website" if p["type"] == "website" else "Creative"}</dd></div>
    <div><dt>Engagement</dt><dd>{e(p["basis"])}</dd></div>
  </dl>
</section>

<section class="wrap sec tight">
  {gallery(p)}
</section>

<section class="wrap sec tight">
  <nav class="pager" aria-label="More projects">
    <a href="project-{prev['slug']}.html"><span>Previous</span><b>{e(prev['name'])}</b></a>
    <a href="project-{nxt['slug']}.html"><span>Next</span><b>{e(nxt['name'])}</b></a>
  </nav>
</section>

{footer("Want results like this?", cta)}""" + tail()


# ---------------------------------------------------------------- design support
def creative_examples():
    picks = [p for p in PROJECTS if p["slug"] in ("xenro-brand", "alden-mercer-brand", "vela-brand")]
    return f"""<section class="wrap sec" style="padding-top:0">
  <div class="head"><h2>Creative work</h2><a class="btn ghost" href="work.html#creative">See all creative</a></div>
  <div class="grid">{"".join(card(p) for p in picks)}</div>
</section>
"""


INTRO_MONTH = """<section class="wrap sec tight">
  <div class="intro">
    <div>
      <span class="dot">Try it first</span>
      <h2 class="h2s">Intro Month, $2,500.</h2>
      <p class="lede mute">One month of design support with a scope we agree on up front. See how we work, how fast we turn requests around and how it fits your team, then choose a plan.</p>
      <p class="pm">Project management is included in every scope.</p>
    </div>
    <a class="btn or" href="start.html?intent=design&plan=intro">Start an Intro Month</a>
  </div>
</section>
"""


def design_support():
    return head("Design Support — DSPTCH Design", "Your design team, on demand. Monthly creative support plans.") + SPRITE + page_hero(
        "design-support.html", "Design on Demand", "Your design team, <span>on demand.</span>",
        "Reliable creative support for the work that keeps your business moving, without growing your in-house team.",
        '<a class="btn or" href="design-plans.html">Explore Plans</a><a class="btn ghost" href="work.html">See Our Work</a>') + """
<section class="wrap sec">
  <div class="split">
    <span class="dot">Capabilities</span>
    <div class="body">
      <h2 class="h2s">The everyday design work your business runs on.</h2>
      <ul class="tags"><li>Marketing materials</li><li>Presentations</li><li>Social creative</li><li>Campaign assets</li><li>Packaging</li><li>Digital design</li></ul>
      <p class="mute">Final inclusions depend on your plan.</p>
    </div>
  </div>
</section>

""" + creative_examples() + """
<section class="dark">
  <div class="wrap sec">
    <div class="cols3">
      <div><span class="dot">A consistent team</span><h3>The same designers who know your brand.</h3><p class="mute">No re-briefing a new freelancer every time.</p></div>
      <div><span class="dot">A simpler request process</span><h3>Submit prioritized requests in one place.</h3><p class="mute">Clear queues, clear turnaround, fewer emails.</p></div>
      <div><span class="dot">Flexible capacity</span><h3>Design hours scaled to your needs.</h3><p class="mute">Choose the plan that matches your workload.</p></div>
    </div>
  </div>
</section>

<section class="wrap sec">
  <div class="head"><h2>How it works</h2><span class="dot">From request to final files</span></div>
  <ol class="steps">
    <li><h3>Choose your plan</h3><p>Pick the monthly capacity that fits your workload.</p></li>
    <li><h3>Submit prioritized requests</h3><p>Tell us what matters most this week.</p></li>
    <li><h3>Collaborate through clear feedback</h3><p>Consolidated notes keep work moving.</p></li>
    <li><h3>Receive production-ready files</h3><p>Final files, ready for print, web or social.</p></li>
  </ol>
</section>

""" + INTRO_MONTH + """
<section class="wrap">
  <div class="note">
    <span class="dot">Already launched with DSPTCH?</span>
    <h3>Keep the momentum going with ongoing creative support.</h3>
    <p>Website clients can add a design plan for campaigns, social and everything that comes after launch.</p>
  </div>
</section>
<div class="sec tight"></div>

""" + footer("Less juggling. Better design.", ("design-plans.html", "Find Your Plan")) + tail()


def design_plans():
    cards = []
    for i, p in enumerate(PLANS):
        cls = "btn or" if i == 1 else "btn ghost"
        cards.append(f'<article class="pkc{" hl" if i == 1 else ""}"><div class="t"><h3>{p["name"]}</h3><span>{p["hours"]}</span></div>'
                     f'<div class="price">{p["price"]}<small>/ month</small></div><p class="sum">{p["summary"]}</p>'
                     f'<ul><li>{p["hours"].replace(" / month", "")} of design capacity</li><li>Project management included</li><li>Prioritized request queue</li><li>Production-ready files</li></ul>'
                     f'<a class="{cls}" href="start.html?intent=design&plan={p["name"].lower()}">{p["cta"]}</a></article>')
    return head("Design Plans — DSPTCH Design", "Monthly design support plans: Starter, Growth and Pro.") + SPRITE + page_hero(
        "design-support.html", "Design Plans", "Creative support that fits <span>your workload.</span>",
        "Choose the amount of ongoing design capacity your business needs.") + f"""
<section class="wrap sec">
  <div class="pk">{"".join(cards)}</div>
  <p class="fine">Project management is included in every plan. Plan details are confirmed during your consultation, including monthly hours, request queue, simultaneous tasks, turnaround targets, unused hours, revisions, cancellation, file ownership and exclusions.</p>
</section>

{INTRO_MONTH}
{footer("Less juggling. Better design.", ("start.html?intent=design", "Discuss a Plan"))}""" + tail()


# ---------------------------------------------------------------- about
def about():
    return head("About — DSPTCH Design", "A sharper way to work: experienced creative thinking, modern tools and a simpler process.") + SPRITE + page_hero(
        "about.html", "About", "A sharper way <span>to work.</span>",
        "DSPTCH combines experienced creative thinking, modern tools and a simpler way to get excellent work made.", video="about-hero") + """
<section class="wrap sec">
  <div class="split">
    <span class="dot">Philosophy</span>
    <div class="body">
      <h2 class="h2s">Good design should be intentional. Getting it made should be straightforward.</h2>
      <p class="lede mute">We focus on clarity, quality and a process that respects your time.</p>
    </div>
  </div>
  <div class="split">
    <span class="dot">How we're different</span>
    <div class="cols3" style="grid-column:auto">
      <div><h3>Experienced creative direction</h3><p>Every project is art directed by designers with years of brand and web work behind them.</p></div>
      <div><h3>Clear deliverables</h3><p>Fixed scopes and plain-language packages, so nothing is a surprise.</p></div>
      <div><h3>Fewer meetings</h3><p>A process built to reduce friction and keep the work moving.</p></div>
    </div>
  </div>
</section>

<section class="dark">
  <div class="wrap sec">
    <div class="head"><h2>Team</h2><span class="dot">The people behind the work</span></div>
    <div class="grid team">
      <div class="card"><div class="img"><img src="images/team/isidro-hurtado.jpg" alt="Isidro Hurtado" loading="lazy"></div><div class="cap"><b>Isidro Hurtado</b><span class="mute">Executive Creative Director</span></div></div>
      <div class="card"><div class="img"><img src="images/team/keith-boutwell.jpg" alt="Keith Boutwell" loading="lazy"></div><div class="cap"><b>Keith Boutwell</b><span class="mute">Marketing Director, AEO Strategist</span></div></div>
    </div>
  </div>
</section>
<div class="sec tight"></div>

""" + footer("Great work starts with a clear conversation.", ("start.html", "Start a Project")) + tail()


# ---------------------------------------------------------------- start / thanks / offer
BUDGET_WEB = ["Under $3,500", "$3,500 – $5,500", "$5,500 – $9,500", "$9,500+", "Not sure yet"]
BUDGET_DES = ["Under $5,000 / month", "$5,000 – $8,000 / month", "$8,000 – $12,000 / month", "$12,000+ / month", "Not sure yet"]


def opts(xs):
    return '<option value="">Select…</option>' + "".join(f"<option>{x}</option>" for x in xs)


# A domain-like value (yourbusiness.com, https://www.site.com/page). Rejects "none", "N/A", "no website".
URL_PATTERN = r"[^\s@]*[^\s.@]\.[A-Za-z]{2,}[^\s@]*"


def field(id_, label, kind="input", type_="text", req=False, full=False, options=None, ph="", pattern="", title=""):
    r = " required" if req else ""
    if pattern:
        r += f' pattern="{pattern}"'
    if title:
        r += f' title="{title}"'
    if kind == "select":
        ctl = f'<select id="{id_}" name="{id_}"{r}>{opts(options)}</select>'
    elif kind == "textarea":
        ctl = f'<textarea id="{id_}" name="{id_}" placeholder="{ph}"{r}></textarea>'
    else:
        extra = ""
        if type_ == "url":  # plain text so "yourbusiness.com" is accepted without https://
            type_, extra = "text", ' inputmode="url" autocomplete="url"'
        ctl = f'<input id="{id_}" name="{id_}" type="{type_}" placeholder="{ph}"{extra}{r}>'
    return f'<div class="field{" full" if full else ""}"><label for="{id_}">{label}{" *" if req else ""}</label>{ctl}</div>'


def start():
    return head("Start a Project — DSPTCH Design", "Tell us what you're building and we'll recommend the right next step.") + SPRITE + page_hero(
        "", "Start a Project", "Tell us what <span>you're building.</span>",
        "A few details will help us recommend the right next step.", plain=True) + f"""
<section class="wrap sec">
  <form class="form" name="start" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="company-website" data-intent-form>
    <input type="hidden" name="form-name" value="start">
    <input type="hidden" name="package" id="package">
    <input type="hidden" name="source" id="source">
      <input type="hidden" name="utm_source" data-track="utm_source">
      <input type="hidden" name="utm_medium" data-track="utm_medium">
      <input type="hidden" name="utm_campaign" data-track="utm_campaign">
      <input type="hidden" name="utm_content" data-track="utm_content">
      <input type="hidden" name="utm_term" data-track="utm_term">
    <p class="hp"><label>Leave this empty <input name="company-website"></label></p>

    <fieldset class="fs">
      <legend>What do you need?</legend>
      <div class="choice">
        <label><input type="radio" name="intent" value="website" required checked><b>A website</b><span>New site or redesign</span></label>
        <label><input type="radio" name="intent" value="design"><b>Ongoing design support</b><span>Monthly creative capacity</span></label>
        <label><input type="radio" name="intent" value="unsure"><b>I'm not sure</b><span>We'll help you decide</span></label>
      </div>
    </fieldset>

    <fieldset class="fs" data-for="website unsure">
      <legend>About your website<small>Approximate answers are fine.</small></legend>
      <div class="fgrid">
        {field("current-url", "Current website", type_="url", ph="yourbusiness.com")}
        {field("business-type", "Type of business")}
        {field("project-type", "New site or redesign", "select", options=["New website", "Redesign", "Not sure"])}
        {field("page-count", "Approximate page count", "select", options=["1–5", "6–10", "11–15", "More than 15", "Not sure"])}
        {field("content-ready", "Is your content ready?", "select", options=["Yes, copy and images are ready", "Partly", "Not yet"])}
        {field("launch-window", "Preferred launch window", "select", options=["Within 1 month", "1–3 months", "3+ months", "Flexible"])}
        {field("functionality", "Anything it needs to do?", "textarea", full=True, ph="Forms, booking, integrations, online store…")}
        {field("budget-website", "Budget", "select", options=BUDGET_WEB)}
      </div>
    </fieldset>

    <fieldset class="fs" data-for="design" hidden>
      <legend>About your design needs</legend>
      <div class="fgrid">
        {field("design-type", "Type of design work", full=True, ph="Social, presentations, campaigns, packaging…")}
        {field("monthly-volume", "Estimated monthly volume", "select", options=["A few requests", "Steady weekly requests", "High volume", "Not sure"])}
        {field("start-date", "Desired start date", "select", options=["As soon as possible", "Next month", "Later this year", "Flexible"])}
        {field("budget-design", "Budget", "select", options=BUDGET_DES)}
      </div>
    </fieldset>

    <fieldset class="fs">
      <legend>How can we reach you?</legend>
      <div class="fgrid">
        {field("name", "Name", req=True)}
        {field("email", "Work email", type_="email", req=True)}
        {field("notes", "Anything else?", "textarea", full=True)}
      </div>
    </fieldset>

    <div class="submit">
      <button class="btn or" type="submit">Get My Recommendation</button>
      <p class="talk">Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <span class="mail">{EMAIL}</span>.</p>
      <p>We'll review your details and follow up with the next step. Submitting an inquiry does not reserve a launch date.</p>
    </div>
  </form>
</section>

{footer(show_close=False)}""" + tail()


def thanks():
    return head("Thank You — DSPTCH Design", "We've received your project details.") + lead_event("start") + SPRITE + page_hero(
        "", "Thank you", "Thanks. We've received <span>your project details.</span>",
        "Our team will review your request and follow up with the most relevant next step. If we need clarification about your site or timeline, we'll reach out.",
        '<a class="btn or" href="work.html">Explore Our Work</a><a class="btn ghost" href="index.html">Back to Home</a>') + footer(show_close=False) + tail()


INDUSTRY = ["Home services / trades", "Legal", "Health, wellness or fitness", "Professional services", "Other"]


def noindex(h):
    return h.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)


def new_website():
    by = {p["slug"]: p for p in PROJECTS}
    web = [by[s] for s in ("merrick", "alden-mercer", "skinlab")]
    def ba(slug, name, before_alt, after_alt):
        return f"""<figure class="ba-pair">
        <div class="cmp" style="--pos:50%">
          <picture><source media="(max-width:720px)" srcset="images/offer/m-{slug}.jpg"><img src="images/offer/{slug}.jpg" alt="{after_alt}" loading="lazy"></picture>
          <picture class="before"><source media="(max-width:720px)" srcset="images/offer/m-{slug}-before.jpg"><img src="images/offer/{slug}-before.jpg" alt="{before_alt}" loading="lazy"></picture>
          <span class="lbl l">Before</span><span class="lbl r">After</span>
          <span class="bar" aria-hidden="true"><span class="knob"></span></span>
          <input type="range" min="0" max="100" value="50" aria-label="Drag to compare the old and new {name} websites">
        </div>
        <div class="ba-m" aria-hidden="true">
          <div><span class="lbl">Before</span><img src="images/offer/m-{slug}-before.jpg" alt="" loading="lazy"></div>
          <div><span class="lbl">After</span><img src="images/offer/m-{slug}.jpg" alt="" loading="lazy"></div>
        </div>
        <figcaption>{name}<span class="drag"> · drag to compare</span></figcaption>
      </figure>"""
    return noindex(head("Free Homepage Design — DSPTCH Design", "See your new homepage before you spend a dollar. A free, no-obligation homepage design for Chicagoland service businesses.")) + SPRITE + f"""<div class="top">
  <div class="wrap">
    {nav(minimal=True)}
    <header class="phero lp-hero">
      <div class="lp-copy">
        <span class="dot">Free homepage design · Built for every screen</span>
        <h1>See your new homepage <span>before you spend a dollar.</span></h1>
        <p>We'll design a custom homepage for your business, free, in 3 business days, then walk you through it on a 15-minute call. Love it? We'll build the rest at a fixed price. If not, no obligation.</p>
        <div class="ctas"><a class="btn ghost" href="#get-started">Claim My Free Homepage Design</a></div>
      </div>
      <figure class="hero-shot" role="img" aria-label="Homepages designed by DSPTCH (Skin LAB, ARLO Plumbing, Alden &amp; Mercer and Merrick Roofing) on desktop and phone">
        <div class="browser"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><div class="reel" aria-hidden="true"><img src="images/offer/reel/skinlab.jpg" alt="" width="1800" height="1125" decoding="async"><img src="images/offer/reel/arlo.jpg" alt="" width="1800" height="1125" decoding="async"><img src="images/offer/reel/alden-mercer.jpg" alt="" width="1800" height="1125" decoding="async"><img src="images/offer/reel/merrick.jpg" alt="" width="1800" height="1125" decoding="async"></div></div>
        <div class="phone"><div class="reel" aria-hidden="true"><img src="images/offer/reel/m-skinlab.jpg" alt="" width="780" height="1600" decoding="async"><img src="images/offer/reel/m-arlo.jpg" alt="" width="780" height="1600" decoding="async"><img src="images/offer/reel/m-alden-mercer.jpg" alt="" width="780" height="1600" decoding="async"><img src="images/offer/reel/m-merrick.jpg" alt="" width="780" height="1600" decoding="async"></div></div>
      </figure>
    </header>
  </div>
</div>

<section class="wrap sec">
  <div class="head"><h2>Same business.<br>A sharper first impression.</h2><span class="dot">Before and after</span></div>
  <div class="ba-list">
    {ba("merrick", "Merrick Roofing", "Merrick Roofing's dated website", "Merrick Roofing's redesigned homepage")}
    {ba("arlo", "ARLO Plumbing", "ARLO Plumbing's dated website", "ARLO Plumbing's redesigned homepage")}
  </div>
</section>

<section class="wrap sec">
  <div class="head"><h2>What a better homepage does</h2><span class="dot">On every screen</span></div>
  <ol class="steps n3">
    <li><h3>Says what you do, fast</h3><p>Visitors understand your services and who you serve in the first few seconds, without hunting.</p></li>
    <li><h3>Gives reasons to trust you</h3><p>Your work, reviews and credentials are easy to find, so customers feel confident choosing you.</p></li>
    <li><h3>Makes contact effortless</h3><p>Calling, booking or requesting a quote takes one tap, especially on a phone, where most of your customers find you.</p></li>
  </ol>
</section>

<section class="dark">
  <div class="wrap sec">
    <div class="head"><h2>How it works</h2><span class="dot">Three simple steps</span></div>
    <ol class="steps n3">
      <li><h3>Tell us about your business</h3><p>One minute. Your name, business and current website are all we need to start.</p></li>
      <li><h3>We design your homepage</h3><p>Our creative team designs a custom homepage for your business, desktop and mobile, within 3 business days.</p></li>
      <li><h3>Review it together</h3><p>We walk you through it on a 15-minute call. If you love it, we'll quote the full site at a fixed price. If not, no hard feelings.</p></li>
    </ol>
  </div>
</section>



<section class="wrap sec">
  <div class="split">
    <span class="dot">Who this is for</span>
    <div class="body"><h2 class="h2s">Chicagoland service businesses whose website no longer matches the quality of their work.</h2>
      <ul class="tags"><li>Roofing and HVAC</li><li>Plumbing</li><li>Home services</li><li>Law firms</li><li>Physical therapy and fitness</li><li>Clinics and med spas</li></ul></div>
  </div>
</section>

<section class="wrap sec" id="get-started">
  <div class="split">
    <span class="dot">Claim your free homepage design</span>
    <form class="form" name="free-homepage" method="POST" action="thanks-free-homepage.html" data-netlify="true" netlify-honeypot="company-website">
      <input type="hidden" name="form-name" value="free-homepage">
      <input type="hidden" name="source" id="source">
      <input type="hidden" name="utm_source" data-track="utm_source">
      <input type="hidden" name="utm_medium" data-track="utm_medium">
      <input type="hidden" name="utm_campaign" data-track="utm_campaign">
      <input type="hidden" name="utm_content" data-track="utm_content">
      <input type="hidden" name="utm_term" data-track="utm_term">
      <p class="hp"><label>Leave this empty <input name="company-website"></label></p>
      <div class="fgrid">
        {field("fh-name", "Name", req=True)}
        {field("fh-email", "Work email", type_="email", req=True)}
        {field("fh-business", "Business name", req=True)}
        {field("fh-url", "Current website", type_="url", req=True, ph="yourbusiness.com", pattern=URL_PATTERN, title="Enter your website address, like yourbusiness.com (not an email address)")}
        {field("fh-phone", "Phone (optional)", type_="tel")}
      </div>
      <div class="submit"><button class="btn or" type="submit">Claim My Free Homepage Design</button>
        <p class="talk">No payment, no contract. Your design is ready in 3 business days. Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p></div>
    </form>
  </div>
</section>

<section class="wrap sec">
  <div class="split">
    <span class="dot">Questions</span>
    {faq([
        ("Is it really free?", "Yes. The homepage design costs nothing, and there's no obligation to move forward."),
        ("What's the catch?", "There isn't one. Most businesses that see their new homepage want the full site, so we're happy to design it first and let the work speak for itself."),
        ("What do I get?", "A custom homepage design for desktop and mobile, delivered within 3 business days and presented on a 15-minute call."),
        ("What if I want the full website?", "We'll recommend the right package with a fixed price. Website packages start at $3,500."),
        ("What do you need from me?", "Just your current website. We'll take your services and branding from there, and if a logo or photos would help, we'll ask by email after you submit."),
    ])}
  </div>
</section>

<section class="wrap sec">
  <div class="head"><h2>Recent websites</h2><a class="dot" href="website-work.html">See all work</a></div>
  <div class="grid">{"".join(card(p) for p in web)}</div>
</section>


{footer(show_close=False)}""" + tail()


def thanks_free():
    return noindex(head("Thank You — DSPTCH Design", "We've received your free homepage design request.")) + lead_event("free-homepage") + SPRITE + page_hero(
        "", "Thank you", "You're in. <span>We'll be in touch soon.</span>",
        "Thanks for requesting your free homepage design. We'll reach out within one business day to confirm a few details and get started.",
        '<a class="btn or" href="website-work.html">See Recent Websites</a><a class="btn ghost" href="index.html">Visit Our Site</a>', plain=True) + footer(show_close=False) + tail()


# ---------------------------------------------------------------- legal + 404
LEGAL_UPDATED = "November 30, 2026"

PRIVACY = """
<p class="mute">Last updated """ + LEGAL_UPDATED + """</p>
<p>This policy explains what information DSPTCH Design ("DSPTCH," "we," "us") collects when you visit dsptchdesign.com or contact us through it, how we use that information and the choices you have.</p>

<h2>Information you give us</h2>
<p>When you fill out a form on this site, such as Start a Project or a free homepage design request, we collect the details you choose to share. That may include:</p>
<ul>
<li>Your name, work email address and, if you choose, your phone number</li>
<li>Your company, current website and type of business</li>
<li>Project details such as page count, timing, budget range and the kind of design work you need</li>
<li>Anything else you write in a message field</li>
</ul>
<p>If you email us directly, we receive your email address and whatever you include in your message.</p>

<h2>Information collected automatically</h2>
<p>Like most websites, our hosting provider automatically records basic technical information when you visit, such as your IP address, browser type, the pages you request and the time of your visit. This is used to keep the site running, secure and fast.</p>
<p>When you arrive from an ad or a link with tracking tags, the Start a Project form may record that source (for example, the campaign name) along with your submission, so we know which channels bring people to us.</p>
<h2>Cookies, analytics and advertising</h2>
<p>We use Google Tag Manager to manage measurement and advertising tags on this site. Through it, we use the Meta Pixel, and may use similar tools from Google, to understand how people find and use the site and to measure and improve our advertising. These tools may set cookies or similar technologies and collect information such as the pages you visit, the ad you came from, your browser and device and whether you submitted a form.</p>
<p>Meta and Google receive this information directly and handle it under their own privacy policies. It may be used to show you our ads on their platforms and to measure how those ads perform.</p>
<p>You can limit this tracking by blocking or clearing cookies in your browser, by adjusting your <a href="https://www.facebook.com/adpreferences/ad_settings">Meta ad settings</a> and your <a href="https://myadcenter.google.com/">Google ad settings</a>, or by using a browser extension that blocks trackers. The site still works if you do.</p>

<h2>How we use your information</h2>
<ul>
<li>To respond to your inquiry and recommend a next step</li>
<li>To prepare proposals and deliver services you engage us for</li>
<li>To keep records of our conversations and agreements</li>
<li>To understand which pages and channels are working, in aggregate</li>
<li>To protect the site against spam and abuse</li>
</ul>
<p>We do not sell your personal information. Apart from the advertising tools described above, we do not share it for other companies' marketing.</p>

<h2>Service providers we rely on</h2>
<p>We use a small number of trusted providers to run this website:</p>
<ul>
<li><strong>Netlify</strong> hosts the website and processes form submissions on our behalf.</li>
<li><strong>Google Tag Manager, Meta and Google</strong> provide the measurement and advertising tools described above.</li>
<li><strong>Google Fonts</strong> delivers the typeface used on the site. Your browser requests the font files from Google, which receives your IP address as part of that request.</li>
<li><strong>Email and business tools</strong> we use to communicate with you and manage projects.</li>
</ul>
<p>These providers may only use your information to provide their services to us.</p>

<h2>How long we keep information</h2>
<p>We keep inquiry details for as long as needed to respond and to follow up on a potential project, and project records for as long as needed for the engagement and our legal and accounting obligations. You can ask us to delete your inquiry at any time.</p>

<h2>Your choices</h2>
<p>You can ask to see, correct or delete the personal information we hold about you, or ask us to stop contacting you. Email us and we will respond within a reasonable time. Depending on where you live, you may have additional rights under local privacy laws.</p>

<h2>Security</h2>
<p>The site is served over an encrypted connection, and we limit access to inquiry information to the people who need it. No method of transmission or storage is completely secure, so please don't send sensitive information such as passwords or financial details through our forms.</p>

<h2>Children</h2>
<p>This site is intended for businesses and is not directed to children under 13. We do not knowingly collect information from children.</p>

<h2>Changes to this policy</h2>
<p>We may update this policy as our site or services change. The date at the top shows when it was last revised.</p>

<h2>Contact</h2>
<p>Questions about this policy or your information: <span class="mail">""" + EMAIL + """</span></p>
"""

TERMS = """
<p class="mute">Last updated """ + LEGAL_UPDATED + """</p>
<p>These terms govern your use of dsptchdesign.com (the "site"), operated by DSPTCH Design ("DSPTCH," "we," "us"). By using the site, you agree to them. If you don't agree, please don't use the site.</p>

<h2>Project work is covered separately</h2>
<p>These terms cover the website only. Any design, website or support work we do for you is governed by a separate written proposal or agreement, which sets out the scope, price, timeline, revisions, ownership and payment terms for that engagement. If that agreement conflicts with these terms, the agreement wins.</p>

<h2>Pricing and packages</h2>
<p>Prices, packages and plans shown on the site describe our standard offers. They are not a binding offer or contract. Final scope, price and timeline are confirmed in writing before work begins, and we may update our pricing at any time. Delivery timelines depend on receiving content, access and approvals.</p>

<h2>Submitting an inquiry</h2>
<p>Submitting a form does not create a client relationship or reserve a start or launch date. Please make sure the information you send is accurate and that you have the right to share it.</p>

<h2>Our work and content</h2>
<p>The design, text, graphics, logos and other content on this site belong to DSPTCH Design or are used with permission. You may view and share links to the site for personal and business reference. You may not copy, reproduce, resell or use our content, designs or case studies for other purposes without written permission.</p>
<p>Client names, logos and project images remain the property of their owners and are shown with permission.</p>

<h2>Concept work</h2>
<p>Some projects in our portfolio are concepts created by DSPTCH Design to demonstrate our approach. The businesses, people and details shown in concept projects are fictional, and any resemblance to real organizations is unintended.</p>

<h2>Articles and guidance</h2>
<p>Blog articles and other information on the site are general guidance, not professional, legal or financial advice for your specific situation. We can't guarantee search rankings, AI recommendations, traffic or business results.</p>

<h2>Links to other sites</h2>
<p>The site may link to other websites, including live sites we designed. We aren't responsible for their content or practices.</p>

<h2>Acceptable use</h2>
<p>Please don't misuse the site. That includes attempting to disrupt it, gain unauthorized access, submit spam or malicious code through forms, or scrape content at scale.</p>

<h2>No warranties</h2>
<p>The site is provided "as is." We work to keep it accurate and available, but we don't promise it will always be error-free, complete or uninterrupted.</p>

<h2>Limitation of liability</h2>
<p>To the extent the law allows, DSPTCH Design is not liable for indirect, incidental or consequential damages arising from your use of the site.</p>

<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Illinois, without regard to conflict-of-law rules.</p>

<h2>Changes</h2>
<p>We may update these terms from time to time. The date at the top shows when they were last revised, and continued use of the site means you accept the current version.</p>

<h2>Contact</h2>
<p><span class="mail">""" + EMAIL + """</span></p>
"""


def legal(kind):
    if kind == "privacy":
        t, h1, body = "Privacy Policy", "Privacy <span>policy.</span>", PRIVACY
    else:
        t, h1, body = "Terms of Use", "Terms <span>of use.</span>", TERMS
    return head(f"{t} — DSPTCH Design", t) + SPRITE + page_hero("", "Legal", h1, plain=True) + f"""
<section class="wrap sec"><div class="prose">{body}</div></section>
{footer(show_close=False)}""" + tail()


def notfound():
    return head("Page Not Found — DSPTCH Design", "Page not found.") + SPRITE + page_hero(
        "", "404", "This page <span>isn't here.</span>", "It may have moved when we rebuilt the site.",
        '<a class="btn or" href="index.html">Go to Home</a><a class="btn ghost" href="work.html">See Our Work</a>') + footer(show_close=False) + tail()



# ---------------------------------------------------------------- blog
# Articles live in posts/*.md (front matter + Markdown). Remove "status: draft" to publish.
import datetime, yaml, markdown as md_lib


def load_posts():
    out = []
    for f in sorted((HERE / "posts").glob("*.md")):
        raw = f.read_text()
        _, fm, body = raw.split("---", 2)
        meta = yaml.safe_load(fm)
        meta["html"] = md_lib.markdown(body.strip(), extensions=["extra"])
        meta["date"] = meta["date"] if isinstance(meta["date"], datetime.date) else datetime.date.fromisoformat(str(meta["date"]))
        words = len(body.split()) + len(meta.get("answer", "").split())
        meta["mins"] = max(1, round(words / 220))
        out.append(meta)
    return sorted(out, key=lambda m: m["date"], reverse=True)


POSTS = load_posts()


def fdate(d):
    return d.strftime("%B %-d, %Y")


def draft_chip(p):
    return '<span class="ph-note">Draft</span>' if p.get("status") == "draft" else ""


def blog_cover(p, big=False):
    f = p.get("image")
    if f and have(f"blog/{f}"):
        return f'<div class="img"><img src="images/blog/{f}" alt="" loading="lazy"></div>'
    return '<div class="img bcover"><i></i></div>'


def blog_index():
    lead, rest = POSTS[0], POSTS[1:]
    rows = "".join(f"""<a class="bcard" href="blog-{p['slug']}.html">
      {blog_cover(p)}
      <span class="bmeta">{p['category']} · {fdate(p['date'])} · {p['mins']} min {draft_chip(p)}</span>
      <span class="btitle">{e(p['title'])}</span>
      <span class="bex">{e(p['excerpt'])}</span>
    </a>""" for p in rest)
    return head("Blog — DSPTCH Design", "Notes on websites, design and visibility from DSPTCH Design.") + SPRITE + page_hero(
        "", "Blog", "Notes on websites, <span>design and visibility.</span>",
        "Plain answers to the questions businesses ask us most.") + f"""
<section class="wrap sec">
  <a class="blead" href="blog-{lead['slug']}.html">
    {blog_cover(lead, True)}
    <div class="blead-txt">
      <span class="bmeta">{lead['category']} · {fdate(lead['date'])} · {lead['mins']} min read {draft_chip(lead)}</span>
      <h2>{e(lead['title'])}</h2>
      <p class="lede mute">{e(lead['excerpt'])}</p>
      <span class="tl" style="align-self:flex-start">Read article</span>
    </div>
  </a>
</section>

<section class="wrap">
  <div class="head"><h2 class="h2s">All articles</h2><span class="dot">{len(POSTS)} articles</span></div>
  <div class="bgrid">{rows}</div>
</section>
<div class="sec tight"></div>

{footer("Have a question we haven't answered?", ("start.html", "Ask Us"))}""" + tail()


def blog_post(p):
    i = POSTS.index(p)
    others = [x for x in POSTS if x is not p][:2]
    faq_items = p.get("faq") or []
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BlogPosting", "headline": p["title"], "description": p["excerpt"],
             "datePublished": p["date"].isoformat(), "author": {"@type": "Organization", "name": "DSPTCH Design"},
             "publisher": {"@type": "Organization", "name": "DSPTCH Design"},
             "mainEntityOfPage": f"https://dsptchdesign.com/blog-{p['slug']}"},
        ] + ([{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"],
              "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq_items]}] if faq_items else []),
    }
    related = "".join(f"""<a class="brow" href="blog-{x['slug']}.html">
      <span class="bmeta">{fdate(x['date'])}</span><span class="btitle">{e(x['title'])}</span>
      <span class="bex">{e(x['excerpt'])}</span><span class="bmeta">{x['category']} · {x['mins']} min</span></a>""" for x in others)
    return head(f"{p['title']} — DSPTCH Design", p["excerpt"]) + SPRITE + \
        f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' + f"""<div class="top">
  <div class="wrap">
    {nav()}
    <header class="phero art-hero">
      <span class="dot">{p['category']} · {fdate(p['date'])} · {p['mins']} min read</span>
      <h1>{e(p['title'])}</h1>
    </header>
  </div>
</div>

<article class="wrap sec art">
  <div class="art-side">
    <a class="tl" href="blog.html">All articles</a>
    {draft_chip(p)}
  </div>
  <div class="art-body">
    <div class="art-cover">{blog_cover(p)}</div>
    <div class="answer"><span class="dot">Short answer</span><p>{e(p.get('answer', ''))}</p></div>
    <div class="prose art-prose">{p['html']}</div>
    {('<h2 class="art-faq-h">Frequently asked questions</h2>' + faq([(f['q'], f['a']) for f in faq_items])) if faq_items else ''}
    <div class="art-cta">
      <div><h3>Need a better website?</h3><p class="mute">Fixed-scope packages from $3,500.</p></div>
      <a class="btn or" href="packages.html">View Packages</a>
    </div>
  </div>
</article>

<section class="wrap">
  <div class="split">
    <span class="dot">Keep reading</span>
    <div class="blist">{related}</div>
  </div>
</section>
<div class="sec tight"></div>

{footer()}""" + tail()


# ---------------------------------------------------------------- write
def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(HERE / "images", OUT / "images")
    for f in ["styles.css", "site.js"]:
        shutil.copy(HERE / f, OUT / f)
    (OUT / "favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -45 224 224"><rect x="-10" y="-45" width="224" height="224" rx="36" fill="#0E0E0E"/><path fill="#fff" d="{LOGO_PATH}"/></svg>')

    out = {
        "index.html": home(), "websites.html": websites(), "packages.html": packages(), "work.html": work(),
        "website-work.html": website_work(), "design-support.html": design_support(), "design-plans.html": design_plans(),
        "about.html": about(), "start.html": start(), "thanks.html": thanks(), "new-website.html": new_website(), "thanks-free-homepage.html": thanks_free(),
        "privacy.html": legal("privacy"), "terms.html": legal("terms"), "404.html": notfound(),
    }
    for i, p in enumerate(real()):
        out[f"project-{p['slug']}.html"] = project(p, i)
    out["blog.html"] = blog_index()
    for post in POSTS:
        out[f"blog-{post['slug']}.html"] = blog_post(post)
    for name, s in out.items():
        (OUT / name).write_text(s)

    # redirects from the old WordPress site + clean URLs from the strategy doc
    red = ["# Old WordPress addresses", "/portfolio/  /work  301", "/portfolio  /work  301",
           "/our-services/  /websites  301", "/our-services  /websites  301",
           "/leave-us-a-note/  /start  301", "/leave-us-a-note  /start  301",
           "/portfolio-category/web-design/*  /website-work  301", "/portfolio-category/*  /work  301"]
    for p in PROJECTS:
        if p.get("old"):
            red.append(f"/portfolio-item/{p['old']}/  /project-{p['slug']}  301")
            red.append(f"/portfolio-item/{p['old']}  /project-{p['slug']}  301")
    red += ["/portfolio-item/*  /work  301", "", "# Routes from the strategy doc",
            "/websites/pricing  /packages  301", "/work/websites  /website-work  301",
            "/design-support/pricing  /design-plans  301",
            "", "# Ad landing page", "/website-offer  /new-website  301", "/website-offer.html  /new-website  301"]
    (OUT / "_redirects").write_text("\n".join(red) + "\n")
    urls = ["" if n == "index.html" else n[:-5] for n in out if n not in ("404.html", "thanks.html", "new-website.html", "thanks-free-homepage.html")]
    sm = "".join(f"<url><loc>https://dsptchdesign.com/{u}</loc></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://dsptchdesign.com/sitemap.xml\n")
    (OUT / "netlify.toml").write_text('[build]\n  publish = "."\n')

    # preview entry (body-only home page for the Artifact preview)
    (HERE.parent / "preview-index.html").write_text(home(full=False))
    print("built", len(out), "pages ->", OUT)


if __name__ == "__main__":
    build()
