"""Advanced Brewing Science poster band on the home page, in the slot the Beer for Starters band uses.

It hides the Beer for Starters band below it until UNTIL. After that a date check removes
this band and the Starters band comes back by itself.
"""
import pages_a

UNTIL = "2027-01-01T00:00:00+05:30"  # the December 2026 batch; poster from Ankur, 2 Dec 2026
NAME = "Advanced Brewing Science"
SLUG = "advanced-brewing-science-course.html"
FEE = next(c["price"] for c in pages_a.COURSE_DATA if c["name"] == NAME)  # one source for the fee
ENROL = pages_a.enroll_href(NAME)

HOME_BAND = f"""
<section class="abs-band" aria-label="{NAME}" style="padding-block:0;background:#f7f3ea;border-bottom:1px solid #e3dccb">
  <style>.abs-band:not(.abs-over)+.okt-band{{display:none}}.abs-band.abs-over{{display:none}}</style>
  <script>if(new Date()>=new Date('{UNTIL}'))document.currentScript.parentNode.classList.add('abs-over')</script>
  <div class="wrap" style="display:flex;align-items:center;gap:clamp(1rem,3vw,2.5rem);flex-wrap:wrap;padding-block:clamp(1.4rem,3vw,2.2rem)">
    <a href="{SLUG}" data-cta="home-abs-poster" style="flex:0 1 280px;max-width:100%;display:block">
      <img src="assets/advanced-brewing-science-dec-2026-560.jpg" srcset="assets/advanced-brewing-science-dec-2026-560.jpg 1x, assets/advanced-brewing-science-dec-2026.jpg 2x" width="560" height="560" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:12px;box-shadow:0 14px 30px -14px rgba(17,32,64,.45)"
           alt="Advanced Brewing Science poster: go deeper, brew better. Starts December 2026, live online, 12 hours, for working brewers, Brewing Fundamentals graduates and serious homebrewers"></a>
    <div style="flex:1 1 320px">
      <span class="eyebrow">Live online · starts December 2026</span>
      <h2 style="margin:.3rem 0">{NAME}. Go deeper, brew better.</h2>
      <p style="margin:0">12 hours of live, interactive classes on brewing chemistry, microbiology and fermentation. Built for working brewers, Brewing Fundamentals graduates and serious homebrewers.</p>
      <p style="margin:.8rem 0 0;display:flex;align-items:baseline;gap:.6rem;flex-wrap:wrap"><span style="font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#9a5f08">Course fee</span><span style="font-family:var(--head);font-weight:800;font-size:clamp(2rem,4vw,2.6rem);line-height:1;color:#2b1a0c">{FEE}</span></p>
    </div>
    <div style="display:flex;flex-direction:column;gap:.6rem">
      <a href="{ENROL}" class="btn btn-amber" data-cta="home-abs">Book your seat [[arrow-right]]</a>
      <a href="{SLUG}" class="link-arrow" data-cta="home-abs-syllabus">Full syllabus</a>
    </div>
  </div>
</section>
"""
