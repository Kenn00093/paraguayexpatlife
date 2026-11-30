"""Home page, section hubs, About and Privacy text for ParaguayExpatLife.com."""

SITE_NAME = "Paraguay Expat Life"

HOME_IMG_DATA = {"title": "Villa Morra skyline 082223.jpg", "license": "CC BY-SA 4.0", "artist": "Cmasi",
                 "w": 1280, "h": 688, "alt": "The Villa Morra skyline in Asunción, Paraguay"}

HOME_TITLE = "Paraguay Expat Life: Residency, Cost of Living and Moving to Paraguay"
HOME_DESC = ("A practical guide to moving to Paraguay: temporary and permanent residency under Law 6984/2022, the cédula, "
             "cost of living in Asunción, health insurance, banking and where to live, with every rule and fee checked and dated.")

HOME_HTML = """
<section class="hero">
  <div class="wrap hero-inner">
    <p class="kicker">Moving to Paraguay</p>
    <h1>Paraguay, explained step by step</h1>
    <p class="lead">Residency rules, the cédula, rents, health cover and banking, written for people from North America, Europe and beyond who are thinking of moving to Paraguay. Every rule and price is checked against official or named sources and dated.</p>
    {figure}
  </div>
</section>
<section class="wrap answer" aria-labelledby="quick-title">
  <h2 id="quick-title">Paraguay in one paragraph</h2>
  <p>Paraguay is a landlocked country between Argentina, Brazil and Bolivia, with Asunción as its capital. Most Western passport holders enter visa-free for 90 days. Since Law 6984/2022, foreigners usually start with temporary residency for up to two years and then convert to permanent residency, which is when proof of solvency is required. With residency you get a cédula, the ID card you need for a bank account. Living costs are among the lowest in South America, but most foreigners pay for private health care. Asunción, Encarnación and San Bernardino are where most expats settle.</p>
</section>
<section class="wrap" style="margin-top:44px;padding-bottom:56px" aria-labelledby="guides-title">
  <h2 id="guides-title">Guides</h2>
  <ul class="cards">{cards}</ul>
</section>
"""

HUBS = {
    "/start-here/": ("Start here", "Moving to Paraguay: Where to Start | " + SITE_NAME,
        "The first steps for moving to Paraguay: entry rules, documents to gather at home, residency and what to do in your first months.",
        "<p>New to the idea? Read <a href=\"/start-here/moving-to-paraguay/\">moving to Paraguay: the steps in order</a> first.</p>",
        ("start-here",)),
    "/residency/": ("Residency in Paraguay", "Paraguay Residency: Temporary, Permanent and the Cédula | " + SITE_NAME,
        "Paraguay residency under Law 6984/2022: temporary residency, converting to permanent residency, proof of solvency and the cédula.",
        "<p>Most foreigners start with <a href=\"/residency/temporary-residency/\">temporary residency</a>, convert to <a href=\"/residency/permanent-residency/\">permanent residency</a>, and get a <a href=\"/residency/cedula/\">cédula</a> along the way.</p>",
        ("residency",)),
    "/cost-of-living/": ("Cost of living in Paraguay", "Cost of Living in Paraguay: Rents and Budgets | " + SITE_NAME,
        "What it costs to live in Paraguay: rents in Asunción and other cities, typical monthly budgets and bills.",
        "<p>Rents, bills and realistic monthly budgets, with dates on every figure.</p>",
        ("cost-of-living",)),
    "/healthcare/": ("Healthcare in Paraguay", "Healthcare in Paraguay for Expats | " + SITE_NAME,
        "How foreign residents get health care in Paraguay: IPS, private clinics, local plans and international insurance.",
        "<p>Start with <a href=\"/healthcare/health-insurance/\">health insurance in Paraguay</a>.</p>",
        ("healthcare",)),
    "/money/": ("Money and banking", "Banking and Money Transfers in Paraguay | " + SITE_NAME,
        "Opening a bank account in Paraguay as a foreigner, and moving money into the country.",
        "<p>Start with <a href=\"/money/banking-and-money-transfers/\">banking and money transfers</a>.</p>",
        ("money",)),
    "/where-to-live/": ("Where to live in Paraguay", "Where to Live in Paraguay: Asunción, Encarnación and More | " + SITE_NAME,
        "Where expats live in Paraguay: Asunción's neighbourhoods, Encarnación on the Paraná River, and lake and border towns.",
        "<p>Compare the main options in <a href=\"/where-to-live/best-places-to-live/\">best places to live in Paraguay</a>.</p>",
        ("where-to-live",)),
}

ABOUT = """
<p>Paraguay Expat Life is a practical guide for people moving to or living in Paraguay, published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>. Our sister site <a href="https://panamaexpatlife.com/" rel="noopener" target="_blank">Panama Expat Life</a> covers Panama.</p>
<h2 id="standards">How we keep it accurate</h2>
<ul>
  <li>Residency rules come from Paraguay's migration authority (DNM), the government news agency and the laws and resolutions themselves, and each page lists its sources.</li>
  <li>Every page shows the date its facts were last checked. Paraguay changed its residency rules twice in 2026, so check the date.</li>
  <li>We are not lawyers. For your own case, especially permanent residency, use a qualified Paraguayan immigration lawyer.</li>
</ul>
<h2 id="disclosure">Disclosure</h2>
<p>Some links on this site are affiliate links to services such as insurance, money transfer and language learning. If you buy through them we may earn a commission, at no extra cost to you. Partners never pay to change what a guide says.</p>
"""

PRIVACY = """
<p>This site does not use cookies or advertising networks.</p>
<h2 id="analytics">Visitor statistics</h2>
<p>We use Cloudflare Web Analytics to count page views and see which guides are read. It does not use cookies and does not track you across other sites.</p>
<h2 id="logs">Server logs</h2>
<p>Our hosting provider, Cloudflare, may keep standard technical logs (such as IP addresses) for security and performance.</p>
<h2 id="photos">Photos</h2>
<p>Photos on our guides are freely licensed images from Wikimedia Commons, credited under each photo. They load from Wikimedia's servers, which may log standard technical data such as your IP address under the <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy" rel="noopener" target="_blank">Wikimedia privacy policy</a>.</p>
<h2 id="links">Links to other sites</h2>
<p>Partners and other external sites have their own privacy policies.</p>
"""
