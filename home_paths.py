"""Home page step 2, "Which course fits?": one card per main visitor, each with its courses and fees.

The three visitors and the order of the home page come from the agreed user journeys (2 Dec 2026):
arrive (hero), choose a path (this), check proof (stories), understand the cost (fee board), act (Contact Us).
Fees come from the course records, so a card can never show a different fee from the course page.
"""
import pages_a
import starters_page
import home_brew_page

_BY_NAME = {c["name"]: c for c in pages_a.COURSE_DATA}
_EXTRA = {starters_page.NAME: (starters_page.SLUG, starters_page.FEE),
          home_brew_page.NAME: (home_brew_page.SLUG, home_brew_page.FEE)}

PATHS = [
    ("beer", "Beer lovers", "I want to know what is in my glass",
     "Taste with a method, name what you smell and buy better beer and whisky.",
     ["Beer for Starters", "Sensory Evaluation", "Whisky Appreciation"]),
    ("flask", "Future brewers", "I want to brew, at home or for a living",
     "Learn the science and the brew day, then go deeper into fermentation and quality.",
     ["Brewing Fundamentals", "Advanced Brewing Science", "1 Month Home Brewing Course"]),
    ("briefcase", "Drinks businesses", "I run or plan a brewery, or train a team",
     "Plan, brand and run a brewery, or bring a course to your company.",
     ["Brewery Business Management", "Beer Branding &amp; Packaging", "Digital Marketing for Breweries"]),
]


def _course(name):
    if name in _EXTRA:
        slug, fee = _EXTRA[name]
        return slug, fee
    c = _BY_NAME[name]
    return pages_a.course_href(name), c["price"]


def _amount(fee):
    digits = "".join(ch for ch in fee if ch.isdigit())
    return int(digits) if digits else 0


def section():
    cards = []
    for icon, who, need, line, names in PATHS:
        rows = [(n, *_course(n)) for n in names]
        lowest = min((r for r in rows if _amount(r[2])), key=lambda r: _amount(r[2]))[2]
        links = "".join(f'<li><a href="{href}" data-cta="home-path-course">{n}</a><b>{fee}</b></li>' for n, href, fee in rows)
        cards.append(f"""<article class="path-card reveal">
      <span class="ic">[[{icon}]]</span>
      <span class="eyebrow">{who}</span>
      <h3>{need}</h3>
      <p>{line}</p>
      <ul class="path-list">{links}</ul>
      <p class="path-from">From <b>{lowest}</b></p>
      <a href="{pages_a.enroll_href(names[0].replace("&amp;", "&"))}" class="btn btn-amber" data-cta="home-path-book">Book a seat [[arrow-right]]</a>
    </article>""")
    return f"""<section class="home-paths" id="paths">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Find your course</span><h2>What do you need?</h2>
      <p class="lead">Pick the line that sounds like you. Every course shows its fee before you ask.</p></div>
    <div class="grid-3">{"".join(cards)}</div>
    <div style="margin-top:1.6rem"><a href="#fees" class="link-arrow" data-cta="home-paths-fees">See every course fee</a></div>
  </div>
</section>"""
