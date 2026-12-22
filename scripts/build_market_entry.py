#!/usr/bin/env python3
"""Build the English campaign overview using the shared visual style."""
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parents[1]
aff = (root / "affiliate.html").read_text(encoding="utf-8")



# Design: the font face + the two style blocks of affiliate.html, unchanged.
css = re.search(r'(<link rel="preload" href="/assets/fonts/schibsted-grotesk\.woff2"[\s\S]*?</style>\s*<style>[\s\S]*?</style>)', aff).group(1)
logo = re.search(r'(<svg viewBox="0 0 400 435" aria-hidden="true">[\s\S]*?</svg>)', aff).group(1)
BOOK = "https://calendar.app.google/8vFghCDtFN2itfJU8"

faq = [
    ("How do we get a quote?", "Send us your brief. We will propose creators, timings and a total fee for your approval."),
    ("Why these three kinds of creators?",
     "Each layer does one job. The two biggest creators give a brand nobody in Sweden knows yet its credibility. "
     "The three large creators carry the launch to the widest audience. The five mid-size creators make sure the same buyers "
     "see you again, from someone else, in the same weeks."),
    ("Are the videos in Swedish?",
     "Yes. Swedish creators make the videos on their own TikTok accounts, in Swedish, for their Swedish audience. "
     "That is the point: it is how a Swedish buyer meets your brand from someone they already follow."),
    ("Can we choose the creators?",
     "Yes. We propose the ten creators with their numbers and why each fits your product, and you approve before anything is locked. "
     "You also approve every script and every finished video before it is published."),
    ("What if one of the biggest creators is booked?",
     "We propose an alternative and confirm the updated fee before you decide."),
    ("Is the reach guaranteed?",
     "We set a campaign floor using each creator’s median views across their last 20 videos. "
     "If the campaign does not reach the floor, we add an extra video from one of our smaller creators at no cost. We can promise it because "
     "we measure every account every night."),
    ("Are the videos marked as advertising?",
     "Yes. Swedish law requires advertising to be clearly marked from the start. Every creator gets a ready caption with the ad marking, "
     "TikTok's branded-content toggle is switched on, and we check both before a video counts as delivered."),
    ("Can we run the videos as ads?",
     "Yes, with Spark Ads as an add-on. You buy the rights after publication, when you have seen what each video did organically, and run them "
     "from your own TikTok ad account. We quote usage rights separately."),
]
faq_html = "\n".join(f'''    <details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>''' for i, (q, a) in enumerate(faq))
schema = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" href="/assets/luminate-icon-96.png" sizes="96x96">
<link rel="icon" type="image/png" href="/assets/luminate-icon-192.png" sizes="192x192">
<link rel="icon" type="image/svg+xml" href="/assets/luminate-icon.svg">
<link rel="apple-touch-icon" href="/assets/luminate-icon-180.png">
<title>Swedish Market Entry — launch in Sweden with 10 Swedish TikTok creators — Luminate Media</title>
<meta name="description" content="Launch in Sweden with ten Swedish TikTok creators. Contact Luminate for a tailored proposal.">
<link rel="canonical" href="https://www.luminatemedia.se/market-entry.html">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:site_name" content="Luminate Media">
<meta property="og:url" content="https://www.luminatemedia.se/market-entry.html">
<meta property="og:title" content="Swedish Market Entry: launch in Sweden with 10 Swedish TikTok creators">
<meta property="og:description" content="Plan your Swedish launch with ten local TikTok creators.">
<meta property="og:image" content="https://www.luminatemedia.se/assets/og-share.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=1)}
</script>
{css}
<style>
.why{{color:var(--muted);margin-top:10px}}
.why b{{color:var(--txt)}}
.tier .t-role{{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--rose);margin-bottom:6px}}
.sec .after{{margin-top:18px;color:var(--muted);max-width:760px}}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<nav aria-label="Main menu">
  <a class="nav-brand" href="/" aria-label="Luminate Media — home">
    {logo}
    <b>Luminate</b>
  </a>
  <div class="nav-links">
    <a href="#package">Package</a>
    <a href="#faq">FAQ</a>
    <a class="nav-cta" href="{BOOK}" target="_blank" rel="noopener">Book 15 min</a>
  </div>
</nav>

<header class="hero">
  <div class="hero-in">
    <span class="eyebrow"><i></i>Swedish Market Entry</span>
    <h1>Launch in Sweden with <span class="g">10 Swedish TikTok creators.</span></h1>
    <p class="hero-sub">One campaign built for a brand Sweden has not met yet: two of the country's biggest creators for credibility, three large ones for reach and five mid-size creators so the same buyers keep seeing you. You send the product. We do the rest.</p>
    <div class="ctas">
      <a class="book" href="{BOOK}" target="_blank" rel="noopener">Book 15 min</a>
    </div>
    <ul class="facts">
      <li><span><b>10</b> videos</span></li>
      <li><span><b>10</b> creators</span></li>
    </ul>
  </div>
</header>

<main id="main">

<section class="sec alt" id="package" aria-labelledby="h-pack">
  <span class="label reveal">The package</span>
  <h2 id="h-pack" class="reveal">Three layers. <span class="g">Each one has a job.</span></h2>
  <p class="lead reveal">A new brand has three problems in a new market: nobody trusts it yet, nobody has seen it yet, and the people who saw it once have forgotten it by the time they shop. The package answers them in that order.</p>
  <div class="tiers">
    <div class="tier reveal">
      <span class="t-role">Credibility</span>
      <span class="t-name">2 × Biggest</span>
      <span class="t-vol">190–300K followers</span>
      <p class="why">Nobody in Sweden has heard of you yet. When one of the country's <b>biggest creators</b> shows your product to her own audience, Swedish buyers see that someone they already trust has chosen you. That first signal is what the rest of the campaign builds on.</p>
    </div>
    <div class="tier reveal">
      <span class="t-role">Reach</span>
      <span class="t-name">3 × Large</span>
      <span class="t-vol">60–90K followers</span>
      <p class="why">Three large creators introduce your product to a broader audience during launch week.</p>
    </div>
    <div class="tier reveal">
      <span class="t-role">Repeat exposure</span>
      <span class="t-name">5 × Mid-size</span>
      <span class="t-vol">20–60K followers</span>
      <p class="why">People rarely buy a brand the first time they see it. Five <b>mid-size creators</b>, each with her own loyal audience, make sure the same buyers meet you again from someone else — that is what turns "never heard of it" into "I keep seeing it everywhere".</p>
    </div>
  </div>
  <p class="after reveal">Each creator publishes one video in Swedish on their own TikTok account.</p>
</section>

<section class="sec alt" id="how" aria-labelledby="h-how">
  <span class="label reveal">How it works</span>
  <h2 id="h-how" class="reveal">Four steps. <span class="g">We run it.</span></h2>
  <ol class="steps">
    <li class="step reveal"><span class="step-n">1</span><h3>Book 15 minutes</h3><p>Tell us what you sell, who buys it and when you launch in Sweden.</p></li>
    <li class="step reveal"><span class="step-n">2</span><h3>Approve the creators</h3><p>You get a proposal of ten creators with their numbers and why each fits, within 48 hours. Nothing is locked until you approve it.</p></li>
    <li class="step reveal"><span class="step-n">3</span><h3>Send the product</h3><p>We brief every creator, write the scripts with them and send them to you for approval. You approve each finished video before it goes live.</p></li>
    <li class="step reveal"><span class="step-n">4</span><h3>See the results</h3><p>Views, engagement and every creator against her own normal level, measured every night, with a report on day 7 and day 30.</p></li>
  </ol>
</section>

<section class="sec" id="faq" aria-labelledby="h-faq">
  <span class="label reveal">FAQ</span>
  <h2 id="h-faq" class="reveal">What brands usually ask</h2>
  <div class="faq reveal">
{faq_html}
  </div>
</section>

<section class="contact" aria-labelledby="h-cta">
  <span class="label">Get started</span>
  <h2 id="h-cta">Launching in Sweden? <span>Let's plan the first weeks.</span></h2>
  <p>Book 15 minutes and we'll propose the ten creators for your product. Or email <a href="mailto:hello@luminatemedia.se">hello@luminatemedia.se</a>.</p>
  <div class="ctas">
    <a class="book" href="{BOOK}" target="_blank" rel="noopener">Book 15 min →</a>
  </div>
</section>

</main>

<footer>
  {logo}
  <div class="fl">
    <a href="/">Home (Swedish)</a>
    <a href="/affiliate">Affiliate</a>
    <a href="/integritet.html">Privacy and cookies</a>
  </div>
  <div class="fl">
    <span>© 2026 Luminate Media · Org.nr 969804-5599</span>
    <span>Raketgatan 12 · Lund — Sweden</span>
  </div>
</footer>

<script>
(() => {{
const rv = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {{
  const io = new IntersectionObserver(es => es.forEach(x => {{ if (x.isIntersecting) {{ x.target.classList.add("in"); io.unobserve(x.target); }} }}), {{ rootMargin: "0px 0px -8% 0px" }});
  rv.forEach(n => io.observe(n));
}} else rv.forEach(n => n.classList.add("in"));
}})();
</script>
</body>
</html>
'''

(root / "market-entry.html").write_text(html, encoding="utf-8")
print("Built market-entry.html")
