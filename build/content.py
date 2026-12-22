"""Page content for ParaguayExpatLife.com (information site with affiliate links; no paid guide).

Each page: path, title, h1, kicker, description, lead, facts, body (HTML), faq [(q, a)],
sources [(name, url)], related [paths], checked (ISO date facts were last checked).

House rules: British/Canadian spelling. One disclosure line (in the template); no "(affiliate
link)" tags. No investment or crypto content: the investor residency route is mentioned only
as existing. Every rule, fee and price comes from a source listed on the page, checked on the
date shown. tracking.py adds per-page sub-IDs (pyel-<page>) at build time.
"""

from urllib.parse import quote

AFF = 'rel="sponsored nofollow noopener" target="_blank"'
CHECKED = "2026-11-29"

# Travelpayouts (project Paraguayexpatlife, trs 613350). Brand: (campaign_id, p).
# tracking.py sets each link's sub_id to pyel-<page>-<brand> at build time.
TP_TRS = 613350
TP = {"airalo": (541, 8310), "saily": (629, 8979), "yesim": (224, 5998), "welcomepickups": (627, 8919),
      "gettransfer": (147, 4439), "qeeq": (172, 4845), "economybookings": (10, 2018), "aviasales": (100, 4114),
      "kiwi": (111, 4136)}


def tp(brand, url, label):
    c, p = TP[brand]
    return (f'<a href="https://tp.media/r?campaign_id={c}&marker=796656&p={p}&trs={TP_TRS}'
            f'&u={quote(url, safe="")}" {AFF}>{label}</a>')


FLIGHTS = (f'<p class="book">{tp("aviasales", "https://www.aviasales.com/", "Search flights to Asunción on Aviasales")} &middot; '
           f'{tp("kiwi", "https://www.kiwi.com/en/", "on Kiwi.com")}</p>')
ESIM = (f'<p class="book">{tp("airalo", "https://www.airalo.com/paraguay-esim", "Paraguay eSIMs on Airalo")} &middot; '
        f'{tp("saily", "https://saily.com/esim-paraguay/", "on Saily")} &middot; {tp("yesim", "https://yesim.app/", "on Yesim")}</p>')
TRANSFER = (f'<p class="book">{tp("welcomepickups", "https://www.welcomepickups.com/asuncion/airport-taxi/", "Asunción airport transfers on Welcome Pickups")} &middot; '
            f'{tp("gettransfer", "https://gettransfer.com/", "on GetTransfer")}</p>')

WISE = f'<a href="https://wise.prf.hn/click/camref:1011l6uLWU" {AFF}>Wise</a>'
SAFETYWING = f'<a href="https://safetywing.com/nomad-insurance?referenceID=26645558&utm_source=26645558&utm_medium=Ambassador" {AFF}>SafetyWing</a>'
GENKI_TRAVELER = f'<a href="https://genki.world/products/traveler?with=panamaexpatlife" {AFF}>Genki Traveler</a>'
GENKI_NATIVE = f'<a href="https://genki.world/products/native?with=panamaexpatlife" {AFF}>Genki Native</a>'
ICI = f'<a href="https://www.internationalinsurance.com/quote/global-health-plans/?utm_medium=cpl&utm_source=paraguayexpatlife&a_bid=dedbdc12" {AFF}>International Citizens Insurance</a>'
PREPLY = f'<a href="https://preply.sjv.io/c/8337838/1987575/24422" {AFF}>Preply</a>'
ITALKI = f'<a href="https://www.italki.com/affshare?ref=af34599678" {AFF}>italki</a>'
ROCKET = f'<a href="https://www.jdoqocy.com/click-101955743-12142566" {AFF}>Rocket Spanish</a>'
CARS = f'<a href="https://www.discovercars.com/?a_aid=panamaexpatlife" {AFF}>Discover Cars</a>'
CARS_BOX = (f'<p class="book"><a href="https://www.discovercars.com/?a_aid=panamaexpatlife" {AFF}>Compare car rental on Discover Cars</a> &middot; '
            f'{tp("qeeq", "https://www.qeeq.com/", "on QEEQ")} &middot; {tp("economybookings", "https://www.economybookings.com/", "on EconomyBookings")}</p>')
MAIL = f'<a href="https://travelingmailbox.com/?ref=3957" {AFF}>Traveling Mailbox</a>'

SRC_DNM_TEMP = ("Agencia IP (government news agency): Migraciones details temporary residency requirements, 4 May 2026", "https://www.ip.gov.py/ip/2026/05/04/the-paraguayan-migration-authority-details-requirements-and-procedures-for-temporary-residency/")
SRC_DNM_TEMP_ES = ("Agencia IP: Migraciones detalla requisitos para la residencia temporal (Spanish)", "https://www.ip.gov.py/ip/2026/05/04/migraciones-detalla-requisitos-y-procedimientos-para-la-residencia-temporal-en-paraguay/")
SRC_LAW = ("MercoPress: Paraguay enacts new immigration law (Law 6984/2022)", "https://en.mercopress.com/2022/10/21/paraguay-enacts-new-immigration-law")
SRC_RIO_RES = ("The Rio Times: Paraguay visas and residency", "https://www.riotimesonline.com/paraguay-visa-residency/")
SRC_407 = ("Go Paraguay: permanent residency and Resolution DNM 407/2026", "https://goparaguay.co/en/blog/paraguay-permanent-residency-guide-2026")
SRC_SOLVENCY = ("IMI Daily: Paraguay ties long-term residency to income", "https://www.imidaily.com/?p=139463")
SRC_081 = ("ExpatSettle: Paraguay residency 2026 (DNM 081/2026)", "https://expatsettle.com/paraguay-residency")
SRC_APOSTILLE = ("Destination Paraguay: temporary residency documents, apostilles and translations", "https://destination-paraguay.com/paraguay-temporary-residency/")
SRC_NATIONALITY = ("Wikipedia: Paraguayan nationality law", "https://en.wikipedia.org/wiki/Paraguayan_nationality_law")
SRC_CEDULA_FEE = ("Última Hora: first cédula free, renewal G. 8,500", "https://www.ultimahora.com/identificaciones-solicita-que-se-retiren-cedulas-y-pasaportes-n3032109")
SRC_CEDULA_GUIDE = ("EC Paraguay: Paraguayan ID card for foreigners (2026)", "https://ecparaguay.com/en/guides/paraguayan-id-card-for-foreigners")
SRC_CHIP = ("Última Hora: chip ID cards start", "https://www.ultimahora.com/inicia-implementacion-de-cedulas-con-chip-en-medio-de-largas-filas")
SRC_VISA = ("Fragomen: visa waiver for Australia, Canada, New Zealand and US nationals extended", "https://www.fragomen.com/insights/paraguay-visa-waiver-for-nationals-of-australia-canada-new-zealand-and-the-united-states-extended.html")
SRC_VISA_US = ("The Rio Times: Paraguay travel advice for US visitors (31 Oct 2026)", "https://www.riotimesonline.com/paraguay-travel-advice-us-visitors-visa-free-2026/")
SRC_RENT = ("The Rio Times: cost of living in Asunción, 12 Sept 2026 (Numbeo data)", "https://www.riotimesonline.com/cost-of-living-asuncion-expats-2026/")
SRC_RENT_HOOD = ("The Rio Times: Asunción rents by neighbourhood, 4 Nov 2026", "https://www.riotimesonline.com/asuncion-rents-by-neighborhood/")
SRC_BUDGET = ("The Rio Times: Paraguay cost of living guide for expats 2026", "https://www.riotimesonline.com/paraguay-cost-of-living-guide-for-expats-2026/")
SRC_CITYCOST = ("CityCost: cost of living in Asunción", "https://citycost.org/asuncion/")
SRC_IPS = ("The Rio Times: healthcare in Paraguay for expats (updated 21 Oct 2026)", "https://www.riotimesonline.com/healthcare-paraguay-expats-2026/")
SRC_HEALTH_COST = ("Global Citizen Solutions: living in Paraguay 2026", "https://www.globalcitizensolutions.com/living-in-paraguay/")
SRC_HEALTH_LOCAL = ("Expat Exchange: health insurance in Paraguay", "https://expatexchange.com/article/21622/Healthcare-in-Paraguay-Health-Insurance-for-Expats-in-Paraguay")
SRC_BANK = ("The Rio Times: bank accounts in Paraguay for foreigners (Sept 2026)", "https://www.riotimesonline.com/bank-account-paraguay-foreigners-2026/")
SRC_WISE_PY = ("Wise: send money to Paraguay", "https://wise.com/gb/send-money/send-money-to-paraguay")
SRC_WISE_CA = ("Wise Canada: Paraguay transfers", "https://wise.com/fr-ca/send-money/send-money-to-paraguay")
SRC_MOVING = ("The Rio Times: moving to Paraguay in 2026", "https://www.riotimesonline.com/moving-to-paraguay-2026/")
SRC_BEST = ("The Rio Times: best places to live in Paraguay for expats 2026", "https://www.riotimesonline.com/?p=760452")
SRC_ENC = ("The Asunción Times: exploring Encarnación", "https://asunciontimes.com/?p=15268")
SRC_ENC2 = ("Expat Exchange: places to see on a look-see trip to Paraguay", "https://expatexchange.com/article/27765/Moving-to-Paraguay-Best-Places-to-See-While-on-a-Look-See-Trip-to-Paraguay-(Plus,-Itineraries)")
SRC_FLIGHTS = ("FlightConnections: non-stop flights from Asunción (ASU)", "https://www.FlightConnections.com/flights-from-asunci%C3%B3n-asu")
SRC_COPA = ("Copa Airlines: flights to Asunción", "https://www.copaair.com/en-us/flights-to-asuncion")
SRC_GOL = ("ch-aviation: GOL to launch Asunción to Miami", "https://www.ch-aviation.com/news/163870")
SRC_WP_ASU = ("Welcome Pickups: Asunción Airport taxi fares", "https://www.welcomepickups.com/asuncion/airport-taxi/")
SRC_ASU_GUIDE = ("Secret Flying: Asunción airport guide", "https://www.secretflying.com/?p=695608")
SRC_ASU_NIGHT = ("Airport Transfer Portal: late-night arrivals at Asunción (July 2026)", "https://www.airporttransferportal.com/ar/airport-guides/asu/late-night")
SRC_SIM_ROAFLY = ("Roafly: Paraguay SIM cards (prices checked 11 Sept 2026)", "https://www.roafly.com/blog/paraguay-sim-card")
SRC_SIM_TTT = ("Traveltomtom: buying a SIM card in Paraguay", "https://www.traveltomtom.net/destinations/south-america/paraguay/sim-card-paraguay")
SRC_5G = ("Saily: SIM cards in Paraguay and the 5G roll-out (Spanish)", "https://saily.com/es-419/blog/tarjeta-sim-paraguay/")
SRC_EMERGENCY = ("EntryBrief: Paraguay entry requirements for US passport holders", "https://www.entrybrief.com/us-passport/py/")

PAGES = [
# ------------------------------------------------------------------ START HERE
{
"path": "/start-here/moving-to-paraguay/",
"title": "Moving to Paraguay in 2026: Step-by-Step Guide for Americans, Canadians and Europeans",
"h1": "Moving to Paraguay: the steps in order",
"kicker": "Start here",
"description": "How to move to Paraguay in 2026: gather apostilled documents before you leave, enter visa-free, apply for temporary residency under Law 6984/2022, get your cédula, then open a bank account and arrange health cover.",
"lead": "Most people moving to Paraguay follow the same order: collect and apostille their documents at home, enter Paraguay visa-free, apply for temporary residency in person, get a Paraguayan ID card (cédula), and only then open a bank account. Getting the documents right before you leave saves the most time.",
"checked": CHECKED,
"facts": [
    ("Entry", "Visa-free up to 90 days for US, Canada, UK, EU, Australia, NZ"),
    ("First residency", "Temporary, up to 2 years (Law 6984/2022)"),
    ("ID card", "Cédula, from the National Police after residency"),
    ("Bank account", "Usually needs a cédula"),
],
"body": """
<h2 id="before">1. Before you leave home</h2>
<p>Order the documents Paraguay's migration authority (DNM) asks for and have them apostilled: your birth certificate, a criminal record certificate from your country of origin or residence (for US citizens, the FBI Identity History Summary), and your marriage or divorce certificate if you are applying with a spouse. Foreign documents must then be translated into Spanish by a public translator registered in Paraguay. See <a href="/residency/temporary-residency/">temporary residency</a> for the full list.</p>
<p>If you will keep a home address for banks and mail, a mail-scanning service such as {MAIL} gives you a US address and scans your post.</p>
<h2 id="arrive">2. Arrive and get settled</h2>
<p>Citizens of the US, Canada, Australia and New Zealand currently enter without a visa for up to 90 days under a waiver that runs until 13 August 2027; UK and most EU citizens are also visa-free for 90 days. See <a href="/start-here/entry-requirements/">entry requirements</a>. Keep the entry stamp or entry record, because the residency application asks for proof of entry. For flights, the airport and getting a local SIM, see <a href="/start-here/arriving-in-paraguay/">arriving in Paraguay</a>.</p>
<p>Until you have local cover, travel medical insurance such as {SAFETYWING} or {GENKI_TRAVELER} covers you on a scouting trip and the first months.</p>
<p>Expect several long-haul flights in your first year? An annual <a href="https://airhelp.tpx.lu/Vkv6omGd" rel="sponsored nofollow noopener" target="_blank">AirHelp+ or TravelPass membership</a> pays set amounts for covered flight disruptions and lowers or removes AirHelp's fee on airline compensation claims. Most plans don't include medical cover, so keep your travel medical insurance too.</p>
<h2 id="residency">3. Apply for temporary residency</h2>
<p>Under Law 6984/2022, most foreigners start with temporary residency of up to two years, applied for in person at the DNM. In Paraguay you also need an Interpol certificate and a criminal record certificate for foreigners, both from the National Police.</p>
<h2 id="cedula">4. Get your cédula</h2>
<p>Once residency is granted, apply for your Paraguayan identity card at the National Police's Identificaciones department. Paraguayans carry the cédula everywhere, and you need it for most of what follows. See <a href="/residency/cedula/">the cédula for foreigners</a>.</p>
<h2 id="bank">5. Banking, health cover and a home</h2>
<p>With a cédula you can open a <a href="/money/banking-and-money-transfers/">bank account</a>, sign longer leases and take out <a href="/healthcare/health-insurance/">local health insurance</a>. Most newcomers rent in Asunción first; see <a href="/where-to-live/best-places-to-live/">where to live</a>.</p>
<h2 id="spanish">Learn some Spanish</h2>
<p>Spanish and Guaraní are both official languages. Outside a few expat circles you will need Spanish for paperwork, landlords and doctors. Online tutors on {PREPLY} or {ITALKI} let you start before you arrive. To study on your own, {ROCKET} is a self-paced Latin American Spanish course you pay for once.</p>
<p>Comparing Paraguay with Panama? Our sister site <a href="https://panamaexpatlife.com/" rel="noopener" target="_blank">Panama Expat Life</a> covers moving to Panama.</p>
""",
"faq": [
    ("Can I move to Paraguay without a job?", "Temporary residency does not require a job offer, but you declare the activity you will carry out, and converting to permanent residency later requires proof of solvency that matches it."),
    ("Do I need a visa to move to Paraguay?", "Not to enter for most Western passports: you arrive visa-free and apply for temporary residency from inside the country."),
    ("Can I open a Paraguayan bank account as a tourist?", "Rarely. Most banks require a cédula, which you can only get after residency is granted."),
],
"sources": [SRC_DNM_TEMP, SRC_APOSTILLE, SRC_VISA, SRC_BANK, SRC_CEDULA_GUIDE],
"related": ["/residency/temporary-residency/", "/start-here/arriving-in-paraguay/", "/cost-of-living/cost-of-living-in-paraguay/", "/where-to-live/best-places-to-live/"],
},
{
"path": "/start-here/entry-requirements/",
"title": "Paraguay Entry Requirements 2026: Visa-Free for US, Canadian, UK and EU Citizens",
"h1": "Paraguay entry requirements",
"kicker": "Start here",
"description": "Do you need a visa for Paraguay? US, Canadian, Australian and New Zealand citizens enter visa-free for up to 90 days until 13 August 2027; UK and most EU citizens are visa-free for 90 days.",
"lead": "Citizens of the United States, Canada, Australia and New Zealand can enter Paraguay without a visa for up to 90 days under a waiver that currently runs until 13 August 2027. UK and most EU citizens are also visa-free for stays of up to 90 days.",
"checked": CHECKED,
"facts": [
    ("US, Canada, Aus, NZ", "Visa waiver, up to 90 days (to 13 Aug 2027)"),
    ("UK and most EU", "Visa-free, up to 90 days"),
    ("Mercosur citizens", "Can enter with a national ID card"),
    ("Emergency number", "911"),
],
"body": """
<h2 id="waiver">The visa waiver</h2>
<p>Paraguay used to charge US, Canadian, Australian and New Zealand citizens a visa on arrival. A temporary waiver, first enacted in August 2024 under Law 7314, now lets them enter for tourism or business for up to 90 days, and it has been extended until 13 August 2027. Some official pages still list the old visa-on-arrival fee, so confirm with the airline or a consulate before you fly if your trip falls near that date.</p>
<h2 id="others">UK, EU and Mercosur</h2>
<p>UK and most EU citizens are visa-free for up to 90 days. Citizens of Mercosur countries can enter with their national identity card.</p>
<h2 id="documents">What to carry</h2>
<p>Bring a passport valid for at least six months and proof of onward or return travel. See <a href="/start-here/arriving-in-paraguay/#flights">flights to Asunción</a>. Make sure your entry is recorded: the stamp or entry record is one of the documents you need if you later apply for residency.</p>
<h2 id="staying">Staying longer</h2>
<p>To live in Paraguay, apply for <a href="/residency/temporary-residency/">temporary residency</a> from inside the country before your 90 days run out.</p>
""",
"faq": [
    ("Do Americans need a visa for Paraguay?", "No, for tourism or business stays of up to 90 days, under a waiver valid until 13 August 2027."),
    ("Do Canadians need a visa for Paraguay?", "No. Canadians are covered by the same waiver as US citizens, for up to 90 days."),
],
"sources": [SRC_VISA, SRC_VISA_US, SRC_EMERGENCY],
"related": ["/start-here/moving-to-paraguay/", "/start-here/arriving-in-paraguay/", "/residency/temporary-residency/"],
},
{
"path": "/start-here/arriving-in-paraguay/",
"title": "Arriving in Paraguay: Flights to Asunción, Airport Transfers and a SIM Card",
"h1": "Arriving in Paraguay: flights, the airport and your phone",
"kicker": "Start here",
"description": "Your first days in Paraguay: flights into Asunción's Silvio Pettirossi airport, taxis, Uber, Bolt and buses into the city, and getting a Tigo, Personal or Claro SIM or an eSIM.",
"lead": "Almost everyone moving to Paraguay arrives at Silvio Pettirossi International Airport (ASU) in Luque, about 15 km from central Asunción. A taxi or ride-hailing car takes around 20 to 30 minutes to the centre. For your phone, Paraguay's three mobile networks are Tigo, Personal and Claro, and you need your passport to register a local SIM.",
"checked": "2026-12-07",
"facts": [
    ("Airport", "Silvio Pettirossi (ASU), Luque"),
    ("To the centre", "About 15 km; 20 to 30 min by car"),
    ("Mobile networks", "Tigo, Personal, Claro"),
    ("Local SIM", "Passport needed to register"),
],
"body": """
<h2 id="flights">Flights to Asunción</h2>
<p>There are few long-haul non-stops, so most people connect. Copa flies non-stop to Panama City, the usual connection from North America; LATAM flies to São Paulo, Santiago and Lima, Gol to São Paulo and Rio, Avianca to Bogotá, and Air Europa to Madrid. Gol announced four weekly non-stop flights to Miami from June 2026. If you are entering on a one-way ticket, check what your airline asks for: Paraguay can ask for proof of onward or return travel (see <a href="/start-here/entry-requirements/">entry requirements</a>).</p>
{FLIGHTS}
<h2 id="airport">From the airport into Asunción</h2>
<p>Airport taxis wait outside arrivals and charge set fares to the centre. When we checked, Welcome Pickups listed the taxi fare as about ₲103,000 by day and ₲135,000 at night and on Sundays, paid to the driver in cash in guaraníes; other guides quote more, so agree the price before you get in. Uber and Bolt both operate in Asunción, with a pick-up area outside arrivals, but cars are harder to find late at night. The cheapest option is city bus 30-A "Aeropuerto", which takes around 50 minutes and does not run late.</p>
<p>Landing late, with family or with a lot of luggage? A pre-booked transfer has a driver waiting with your name and a fixed price.</p>
{TRANSFER}
<h2 id="sim">A SIM card or an eSIM</h2>
<p>Paraguay's three mobile networks are Tigo, Personal and Claro. Tigo is widely recommended for coverage outside the cities. To buy a prepaid SIM you show your passport, and the shop registers the number in your name; operator stores in Asunción can do this, and it is worth asking staff to confirm the starter pack and data bundle before you pay. 5G is arriving: spectrum went to Claro and Nubicom in August 2025, and to Tigo and Personal in August 2026.</p>
<p>A travel eSIM is the easy option for the first days, before you get to a store: you install it before you fly and it connects when you land. Your phone needs to be unlocked and support eSIM. Once you have a local number, you will want it for banks, delivery apps and WhatsApp with landlords.</p>
{ESIM}
<h2 id="car">Renting a car</h2>
<p>You don't need a car in Asunción, where ride-hailing is cheap, but one helps on a scouting trip to <a href="/where-to-live/encarnacion/">Encarnación</a> or San Bernardino. Rental desks are at the airport.</p>
{CARS_BOX}
""",
"faq": [
    ("How far is Asunción airport from the city centre?", "About 15 km. A taxi or Uber takes around 20 to 30 minutes, longer at rush hour."),
    ("Do Uber and Bolt work in Asunción?", "Yes. Both operate, including from the airport, though cars can be scarce late at night."),
    ("Can foreigners buy a SIM card in Paraguay?", "Yes. Tigo, Personal and Claro sell prepaid SIMs; you show your passport and the number is registered in your name."),
],
"sources": [SRC_FLIGHTS, SRC_COPA, SRC_GOL, SRC_WP_ASU, SRC_ASU_GUIDE, SRC_ASU_NIGHT, SRC_SIM_ROAFLY, SRC_SIM_TTT, SRC_5G],
"related": ["/start-here/moving-to-paraguay/", "/start-here/entry-requirements/", "/where-to-live/asuncion/"],
},
# ------------------------------------------------------------------ RESIDENCY
{
"path": "/residency/temporary-residency/",
"title": "Paraguay Temporary Residency 2026: Requirements, Documents and Process (Law 6984)",
"h1": "Paraguay temporary residency",
"kicker": "Residency",
"description": "Paraguay temporary residency under Law 6984/2022: up to two years, extendable once; the documents DNM asks for, apostille and translation rules, and the Interpol and police certificates you get in Paraguay.",
"lead": "Since Law 6984/2022 took effect on 18 October 2022, most foreigners start with temporary residency, granted for up to two years and extendable once for the same period. You apply in person with the Dirección Nacional de Migraciones (DNM), using apostilled and translated home-country documents plus two certificates issued in Paraguay.",
"checked": CHECKED,
"facts": [
    ("Law", "Law 6984/2022 on Migration (in force 18 Oct 2022)"),
    ("Length", "Up to 2 years; extendable once"),
    ("Apply", "In person at DNM (office or MigraMóvil)"),
    ("Next step", "Permanent residency"),
],
"body": """
<h2 id="change">What changed in 2022</h2>
<p>Under the old law, many foreigners went straight to permanent residency, often with a bank deposit. Law 6984/2022 replaced it: the standard route is now temporary residency first, then a change of category to permanent residency. (There is a separate investor route handled through SUACE; this guide covers the standard route.)</p>
<h2 id="documents">Documents</h2>
<p>The DNM's requirements, as described by the government news agency in May 2026, are:</p>
<ul>
<li>A valid identity document from your country of origin (passport, or national ID for Mercosur citizens).</li>
<li>Your birth certificate.</li>
<li>A criminal or police record certificate from your country of origin or residence.</li>
<li>Proof of entry into Paraguay.</li>
<li>A marital status certificate, where it applies.</li>
<li>An Interpol certificate and a criminal record certificate for foreigners, both issued in Paraguay by the National Police.</li>
<li>Sworn statements committing to obey Paraguay's laws and declaring the activity you will carry out and your address in Paraguay.</li>
</ul>
<p>Minors need additional documents from their parents or guardians.</p>
<h2 id="apostille">Apostilles and translations</h2>
<p>Foreign civil-status and criminal-record documents must be apostilled (or legalised if your country is not in the Hague Convention). Documents not in Spanish need a translation by a public translator registered in Paraguay, or a foreign translation that is itself apostilled. Documents in Portuguese issued in Brazil are exempt from translation.</p>
<h2 id="activity">Choose your declared activity carefully</h2>
<p>The activity you declare now matters later: when you apply for permanent residency, your proof of solvency is assessed against it unless you show it has changed. See <a href="/residency/permanent-residency/">permanent residency</a>.</p>
<h2 id="time-abroad">Time spent abroad</h2>
<p>Under DNM Resolution 081/2026 (January 2026), a temporary resident whose migration record shows more than a year abroad must extend temporary residency for the same period rather than switch to permanent.</p>
<h2 id="after">After approval</h2>
<p>With your residency card, apply for your <a href="/residency/cedula/">cédula</a>. Fees are set by the DNM and change; check the current amounts when you apply. Many people use a local lawyer or relocation service, but you can apply yourself.</p>
""",
"faq": [
    ("How long is Paraguay temporary residency?", "Up to two years. It can be extended once for the same period, or converted to permanent residency."),
    ("Do I need to prove income for temporary residency?", "Not at the temporary stage. Proof of solvency is required when you convert to permanent residency."),
    ("Do my documents need an apostille?", "Yes. Foreign civil-status and criminal-record documents must be apostilled or legalised, and translated into Spanish by an approved translator."),
],
"sources": [SRC_DNM_TEMP, SRC_DNM_TEMP_ES, SRC_LAW, SRC_RIO_RES, SRC_APOSTILLE, SRC_081, SRC_407],
"related": ["/residency/permanent-residency/", "/residency/cedula/", "/start-here/moving-to-paraguay/"],
},
{
"path": "/residency/permanent-residency/",
"title": "Paraguay Permanent Residency 2026: Converting from Temporary, Solvency and Citizenship",
"h1": "Paraguay permanent residency",
"kicker": "Residency",
"description": "How to get Paraguay permanent residency: convert from temporary residency before your card expires, prove solvency under DNM Resolution 407/2026, and the path to citizenship after three years.",
"lead": "Permanent residency in Paraguay is now a change of category from temporary residency, which you request in the months before your temporary card expires. This is the stage where you must prove economic solvency, matched to the activity you declared, under DNM Resolution 407/2026. Permanent residency is valid for 10 years.",
"checked": CHECKED,
"facts": [
    ("Who", "Temporary residents at the end of their term"),
    ("When to apply", "In the months before the temporary card expires"),
    ("Key requirement", "Proof of solvency (DNM Res. 407/2026)"),
    ("Validity", "10 years"),
],
"body": """
<h2 id="convert">Converting from temporary</h2>
<p>Under Law 6984/2022, the usual route is to hold temporary residency first, then apply to change category to permanent residency before the temporary card expires. Expect to show your current cédula, your temporary residence card and proof of any change in your circumstances.</p>
<h2 id="solvency">Proof of solvency</h2>
<p>DNM Resolution 407/2026 made proof of solvency an admissibility requirement at the permanent stage; it does not apply to temporary residency. The documents you need depend on your category (for example, employment, a pension or other income), and they are assessed against the occupation you declared when you applied for temporary residency, unless you prove a change. Students need proof of enrolment throughout the two years plus their own income or family support.</p>
<h2 id="abroad">If you spent long periods abroad</h2>
<p>If your migration record shows more than a year outside Paraguay during temporary residency, DNM Resolution 081/2026 requires you to extend temporary residency for the same period instead of converting.</p>
<h2 id="citizenship">Path to citizenship</h2>
<p>Foreigners can apply for naturalisation after holding temporary residence for two years and then permanent residence for three. Paraguay allows dual nationality only on a reciprocal basis, so check whether your own country's rules allow you to keep both.</p>
<p>Rules at this stage are detailed and have changed twice in 2026. A local immigration lawyer can check your file before you submit it.</p>
""",
"faq": [
    ("When can I apply for permanent residency in Paraguay?", "Near the end of your temporary residency, in the months before the temporary card expires."),
    ("Is the $5,000 bank deposit still a route to permanent residency?", "No. The 2022 migration law removed it; the standard route is temporary residency first."),
    ("How long until Paraguayan citizenship?", "You can apply after two years of temporary and three years of permanent residence; the court process takes extra time."),
],
"sources": [SRC_407, SRC_SOLVENCY, SRC_081, SRC_LAW, SRC_NATIONALITY, SRC_RIO_RES],
"related": ["/residency/temporary-residency/", "/residency/cedula/", "/money/banking-and-money-transfers/"],
},
{
"path": "/residency/cedula/",
"title": "Paraguayan Cédula for Foreigners: How to Get Your ID Card After Residency",
"h1": "The cédula for foreigners",
"kicker": "Residency",
"description": "How foreign residents get a Paraguayan cédula (ID card) from the National Police's Identificaciones department after residency is granted. The first card is free; renewals cost G. 8,500.",
"lead": "The cédula de identidad is Paraguay's national ID card, and foreign residents get one too. You apply at the National Police's Identificaciones department once the DNM has granted your residency. The first cédula is free and a renewal costs G. 8,500.",
"checked": CHECKED,
"facts": [
    ("Issued by", "Policía Nacional, Departamento de Identificaciones"),
    ("When", "After DNM grants residency"),
    ("First card", "Free"),
    ("Renewal", "G. 8,500"),
],
"body": """
<h2 id="why">Why you need it</h2>
<p>Paraguayan law requires nationals to carry a cédula, and in practice foreign residents use theirs for almost everything: opening a <a href="/money/banking-and-money-transfers/">bank account</a>, signing contracts, phone plans and getting a driving licence. Most banks will not open a personal account without one.</p>
<h2 id="how">How to apply</h2>
<p>Residency comes first, from the DNM; the cédula is then issued by Identificaciones, part of the National Police. Bring your residency documents and the certificates the office asks for, and check the current requirements for "expedición de cédula a extranjeros por primera vez" before you go. Identificaciones offices accept card and QR payments.</p>
<h2 id="cost">Cost</h2>
<p>The first cédula costs nothing; a renewal costs G. 8,500. Police record certificates cost G. 24,500.</p>
<h2 id="chip">The new chip card</h2>
<p>Identificaciones began issuing cédulas with a chip, together with electronic passports, in 2026, which caused long queues at first. Go early in the day or use the evening hours.</p>
""",
"faq": [
    ("Can foreigners get a Paraguayan cédula?", "Yes, once they hold temporary or permanent residency."),
    ("How much does a cédula cost in Paraguay?", "The first card is free; a renewal costs G. 8,500."),
],
"sources": [SRC_CEDULA_GUIDE, SRC_CEDULA_FEE, SRC_CHIP, ("Última Hora: Identificaciones accepts card and QR payments", "https://www.ultimahora.com/gestion-para-cedulas-o-pasaportes-en-identificaciones-ya-se-admitiran-pagos-con-tarjetas-o-qr"), SRC_BANK],
"related": ["/residency/temporary-residency/", "/money/banking-and-money-transfers/"],
},
# ------------------------------------------------------------------ COST OF LIVING
{
"path": "/cost-of-living/cost-of-living-in-paraguay/",
"title": "Cost of Living in Paraguay 2026: Rent, Budgets and Prices in Asunción",
"h1": "Cost of living in Paraguay",
"kicker": "Cost of living",
"description": "What it costs to live in Paraguay in 2026: a one-bedroom in central Asunción averages about G. 3.65 million (about US$606) a month, and a single expat can live comfortably on about US$900 to US$1,400.",
"lead": "Paraguay is one of the cheapest countries in South America for foreigners. In September 2026 a one-bedroom flat in central Asunción averaged about G. 3.65 million a month (about US$606), and about G. 2.21 million (US$367) outside the centre. A single expat can live comfortably on roughly US$900 to US$1,400 a month.",
"checked": CHECKED,
"facts": [
    ("1-bed, central Asunción", "About G. 3.65 m (US$606) a month"),
    ("1-bed, outside centre", "About G. 2.21 m (US$367)"),
    ("Single expat budget", "About US$900 to US$1,400 a month"),
    ("Exchange rate", "About G. 6,060 per US$ (4 Nov 2026)"),
],
"body": """
<h2 id="rent">Rent</h2>
<p>Numbeo's Asunción figures, refreshed in September 2026, put a central one-bedroom at about G. 3.65 million (about US$606) a month and a three-bedroom at about G. 6.13 million (about US$1,019). In the expat-favoured neighbourhoods, asking rents for a one-bedroom ran from about US$575 to US$825 in November 2026, with Mburucuyá at the top end. Many landlords quote in US dollars, so the exchange rate matters.</p>
<p>Outside Asunción, rents in Encarnación and smaller towns are lower. See <a href="/where-to-live/best-places-to-live/">where to live</a>.</p>
<h2 id="budget">A monthly budget</h2>
<p>A single person living comfortably in Asunción, including rent, food and some eating out, spends about US$900 to US$1,400 a month; a family of four with international schooling and private health care, about US$2,000 to US$3,000. Imported goods, cars and electronics are where Paraguay stops being cheap.</p>
<h2 id="bills">Bills</h2>
<p>Utilities for two people in an 85 m² flat run to about US$49 a month, and a mobile plan with 10 GB or more of data about US$17. Air conditioning in the long, hot summer is the bill that grows.</p>
<h2 id="health">Health care</h2>
<p>Budget for private health insurance, as most foreign residents cannot join the public IPS scheme for health cover. See <a href="/healthcare/health-insurance/">health insurance in Paraguay</a>. If you are 55 or younger, {GENKI_NATIVE} is an international plan to price alongside the local ones.</p>
<h2 id="money">Moving money</h2>
<p>If your income is abroad, the transfer fees and exchange rate you get add up over a year. {WISE} sends to Paraguayan bank accounts in guaraníes from many countries. See <a href="/money/banking-and-money-transfers/">banking and money transfers</a>.</p>
""",
"faq": [
    ("How much do you need to live in Paraguay?", "A single expat can live comfortably in Asunción on about US$900 to US$1,400 a month including rent; a family of four with international schooling, about US$2,000 to US$3,000."),
    ("How much is rent in Asunción?", "About G. 3.65 million (about US$606) a month for a central one-bedroom in September 2026; expat neighbourhoods asked about US$575 to US$825 in November 2026."),
],
"sources": [SRC_RENT, SRC_RENT_HOOD, SRC_BUDGET, SRC_CITYCOST, SRC_IPS],
"related": ["/where-to-live/asuncion/", "/healthcare/health-insurance/", "/money/banking-and-money-transfers/"],
},
# ------------------------------------------------------------------ HEALTHCARE
{
"path": "/healthcare/health-insurance/",
"title": "Health Insurance in Paraguay for Expats: IPS, Local Plans and International Cover",
"h1": "Health insurance in Paraguay",
"kicker": "Healthcare",
"description": "Health care in Paraguay for foreigners: why most expats cannot use IPS, what local prepaid plans cost (about US$30 to US$75 a month), when international health insurance makes sense, and what to do on arrival.",
"lead": "Paraguay's public health service is open to everyone but strained, and the IPS social security scheme covers health care mainly for employees: self-employed people who join pay into retirement only. So most foreign residents use private hospitals, with a local prepaid plan, an international health policy, or both.",
"checked": CHECKED,
"facts": [
    ("IPS", "Health cover tied to employment"),
    ("Local plans", "About US$30 to US$75 a month"),
    ("Private consultation", "About US$20 to US$80"),
    ("Emergencies", "Call 911"),
],
"body": """
<h2 id="ips">Why IPS usually is not an option</h2>
<p>The Instituto de Previsión Social (IPS) provides health insurance to private-sector employees and their dependants. IPS states that independent workers who enrol contribute only for retirement and do not receive IPS health cover until they retire. That leaves remote workers and retirees without access to it as a health plan.</p>
<h2 id="local">Local prepaid plans</h2>
<p>Private prepaid medicine companies sell plans that cover care at their own or partner clinics, mostly in and around Asunción. Plans start from roughly US$30 to US$75 a month, and private consultations cost about US$20 to US$80 without insurance. Read the exclusions, waiting periods and age limits closely: local plans are cheap but can be thin for serious illness, and the best hospitals are in the capital.</p>
<h2 id="international">International health insurance</h2>
<p>An international policy covers you in Paraguay and abroad, including treatment in São Paulo or back home, which matters for complex care. It costs more and depends on your age and medical history. {ICI} compares international plans from several insurers and can quote for Paraguay. If you are 55 or younger, {GENKI_NATIVE} is an international plan you can apply for online, even once you have arrived; it has no fixed end date and lets you use any doctor or hospital.</p>
<h2 id="medicare">For Americans: Medicare</h2>
<p>US Medicare does not pay for care in Paraguay. Some retirees keep Medicare for trips home and buy separate cover locally.</p>
<h2 id="arrival">Your first months</h2>
<p>Local plans often want your cédula before you can sign up. For a scouting trip and the months before your paperwork is done, travel medical insurance such as {SAFETYWING} or {GENKI_TRAVELER} fills the gap. Genki Traveler is a monthly subscription for people up to 69 and covers up to 12 months.</p>
""",
"faq": [
    ("Can foreigners use IPS in Paraguay?", "Only through employment, in practice. Self-employed people who enrol pay into retirement only and do not get IPS health cover until they retire."),
    ("How much is health insurance in Paraguay?", "Local prepaid plans start at roughly US$30 to US$75 a month; international plans cost more and depend on age."),
    ("Is health insurance required for residency in Paraguay?", "It is not legally required to live there, but it is strongly recommended."),
],
"sources": [SRC_IPS, SRC_HEALTH_COST, SRC_HEALTH_LOCAL, SRC_EMERGENCY, ("Expatriate Healthcare: health insurance in Paraguay", "https://www.expatriatehealthcare.com/expat-country-guides/health-insurance-paraguay")],
"related": ["/cost-of-living/cost-of-living-in-paraguay/", "/where-to-live/asuncion/", "/start-here/moving-to-paraguay/"],
},
# ------------------------------------------------------------------ MONEY
{
"path": "/money/banking-and-money-transfers/",
"title": "Banking in Paraguay for Foreigners: Opening an Account and Sending Money",
"h1": "Banking and money transfers in Paraguay",
"kicker": "Money",
"description": "Opening a bank account in Paraguay as a foreigner usually requires a cédula, so plan to bring money in by transfer and card first. How Wise and other services send guaraníes to Paraguayan accounts.",
"lead": "In Paraguay, a cédula is the key to a personal bank account: most banks turn away foreigners who only have a passport. Plan to live on cards and international transfers until your residency and cédula come through, then open a local account.",
"checked": CHECKED,
"facts": [
    ("Personal account", "Cédula usually required"),
    ("Currency", "Guaraní (PYG); many rents quoted in US$"),
    ("Transfers in", "To local accounts in PYG via services such as Wise"),
    ("Exchange rate", "About G. 6,060 per US$ (4 Nov 2026)"),
],
"body": """
<h2 id="account">Opening a bank account</h2>
<p>Banks treat foreigners in two groups: those with a Paraguayan cédula, and those without. With a cédula, opening a personal account is routine, though banks will ask about your source of funds and a local address. Without one, most banks refuse, and only a few institutions consider exceptions case by case. Get your <a href="/residency/cedula/">cédula</a> first.</p>
<h2 id="before">Before you have an account</h2>
<p>Use an international debit card for cash and spending, and keep your home account open. Many landlords and sellers accept US dollars, but check how they want to be paid.</p>
<h2 id="transfers">Sending money to Paraguay</h2>
<p>{WISE} sends money to Paraguayan bank accounts in guaraníes from many countries, including the US, the UK and the eurozone, with the fee and exchange rate shown up front. From Canada, Wise did not yet support sending guaraníes when we checked, so Canadians may need to send US dollars or use another service.</p>
<h2 id="cash">Cash and the guaraní</h2>
<p>The guaraní has large denominations (prices run into the hundreds of thousands), so check the zeros. Card payments and QR payments are widely accepted in Asunción.</p>
""",
"faq": [
    ("Can a foreigner open a bank account in Paraguay?", "Yes, once they have a Paraguayan cédula. Without one, most banks refuse personal accounts."),
    ("How do I send money to Paraguay cheaply?", "Compare the total cost, including the exchange rate. Wise sends to Paraguayan accounts in guaraníes from many countries, though not from Canada when we checked."),
],
"sources": [SRC_BANK, SRC_WISE_PY, SRC_WISE_CA, SRC_RENT_HOOD],
"related": ["/residency/cedula/", "/cost-of-living/cost-of-living-in-paraguay/"],
},
# ------------------------------------------------------------------ WHERE TO LIVE
{
"path": "/where-to-live/best-places-to-live/",
"title": "Best Places to Live in Paraguay for Expats: Asunción, Encarnación, San Bernardino",
"h1": "Best places to live in Paraguay",
"kicker": "Where to live",
"description": "Where expats live in Paraguay: Asunción for services and health care, Encarnación for a quieter river city, San Bernardino on Lake Ypacaraí, and Ciudad del Este for cross-border trade.",
"lead": "Most foreigners settle in Asunción, the capital, which has the best hospitals, the most rentals and the main airport. Encarnación, a riverside city in the south, is the main alternative for a quieter life, and San Bernardino on Lake Ypacaraí suits people who want a lake town within reach of the capital.",
"checked": CHECKED,
"facts": [
    ("First choice", "Asunción"),
    ("Quieter city", "Encarnación"),
    ("Lake town", "San Bernardino"),
    ("Trade hub", "Ciudad del Este"),
],
"body": """
<h2 id="asuncion">Asunción</h2>
<p>The capital has about 462,000 people within the city limits and about 2.3 million with the surrounding Central department. It has the private hospitals, international schools, embassies and the airport, and most expats live in leafy neighbourhoods such as Villa Morra, Carmelitas, Recoleta and Mburucuyá. See <a href="/where-to-live/asuncion/">living in Asunción</a>.</p>
<h2 id="encarnacion">Encarnación</h2>
<p>Paraguay's third city sits on the Paraná River opposite Posadas in Argentina. Its Costanera promenade and the Playa San José river beach make it the country's summer destination, and it is compact and walkable. It suits retirees and remote workers who want lower costs and a slower pace; for specialist health care you still go to Asunción. See <a href="/where-to-live/encarnacion/">living in Encarnación</a>.</p>
<h2 id="sanber">San Bernardino</h2>
<p>A lake town on Lake Ypacaraí, within easy reach of Asunción and popular for summer weekends. It is quiet outside the season.</p>
<h2 id="cde">Ciudad del Este</h2>
<p>The border city with Brazil and Argentina is a commercial hub, near the Iguazú Falls. It suits traders more than most expats.</p>
<h2 id="tip">Rent first</h2>
<p>For a first stay, renting a furnished flat in Asunción for a few months gives you the most information at the lowest risk, before you commit to a city.</p>
""",
"faq": [
    ("Where do most expats live in Paraguay?", "Asunción, the capital, followed by Encarnación and San Bernardino."),
    ("Is Encarnación a good place to live?", "For people who want a smaller, walkable river city with lower costs, yes. Specialist medical care and the international airport are in Asunción, several hours away by road."),
],
"sources": [SRC_BEST, SRC_MOVING, SRC_ENC, SRC_ENC2],
"related": ["/where-to-live/asuncion/", "/where-to-live/encarnacion/", "/cost-of-living/cost-of-living-in-paraguay/"],
},
{
"path": "/where-to-live/asuncion/",
"title": "Living in Asunción: Neighbourhoods, Rents and Getting Settled",
"h1": "Living in Asunción",
"kicker": "Where to live",
"description": "Living in Asunción as an expat: the neighbourhoods foreigners choose (Villa Morra, Carmelitas, Recoleta, Mburucuyá), what a one-bedroom costs (about US$575 to US$825), the airport and getting around.",
"lead": "Asunción is where most foreigners in Paraguay start. Expats cluster in the leafy, safer neighbourhoods east of the old centre, such as Villa Morra, Carmelitas, Recoleta and Mburucuyá, where a one-bedroom flat asked about US$575 to US$825 a month in November 2026.",
"checked": CHECKED,
"facts": [
    ("Population", "About 462,000 (city); 2.3 m with Central"),
    ("Expat areas", "Villa Morra, Carmelitas, Recoleta, Mburucuyá"),
    ("1-bed rent", "About US$575 to US$825 (Nov 2026 asks)"),
    ("Airport", "Silvio Pettirossi (ASU), Luque"),
],
"body": """
<h2 id="neighbourhoods">Neighbourhoods</h2>
<p>Villa Morra and Carmelitas have the shopping centres, restaurants and newer apartment towers; Recoleta and Mburucuyá are more residential, with Mburucuyá at the top of the rent range. The historic centre near the river is being redeveloped but is quieter at night. Many buildings have security, which most expats prefer.</p>
<h2 id="renting">Renting</h2>
<p>Listings are on Paraguayan property portals and in local Facebook groups. Rents are often quoted in US dollars. A furnished short let for your first months gives you time to learn the city before signing a longer lease. See <a href="/cost-of-living/cost-of-living-in-paraguay/">cost of living</a>.</p>
<h2 id="flights">Flights</h2>
<p>Silvio Pettirossi International Airport is in Luque, about 10 km from the centre. Copa flies non-stop to Panama City (for North America connections), LATAM to São Paulo, Santiago and Lima, Gol to São Paulo and Rio, Avianca to Bogotá, and Air Europa to Madrid. Gol announced four weekly non-stop flights to Miami from June 2026. For getting into the city from the airport, see <a href="/start-here/arriving-in-paraguay/#airport">arriving in Paraguay</a>.</p>
{FLIGHTS}
<h2 id="getting-around">Getting around</h2>
<p>Ride-hailing apps are widely used. Buses are cheap but slow and hot in summer, and electric buses are being introduced. If you want a car for weekends, compare rental prices first.</p>
{CARS_BOX}
<h2 id="climate">Climate</h2>
<p>Summers (December to February) are long and hot; good air conditioning is not a luxury.</p>
""",
"faq": [
    ("What is the best neighbourhood in Asunción for expats?", "Villa Morra and Carmelitas for shops and restaurants; Recoleta and Mburucuyá for a quieter residential feel."),
    ("Are there direct flights from the US to Asunción?", "Most routes connect through Panama City (Copa), São Paulo or another hub. Gol announced non-stop Miami flights from June 2026."),
],
"sources": [SRC_RENT_HOOD, SRC_MOVING, SRC_FLIGHTS, SRC_COPA, SRC_GOL],
"related": ["/where-to-live/best-places-to-live/", "/cost-of-living/cost-of-living-in-paraguay/", "/healthcare/health-insurance/"],
},
{
"path": "/where-to-live/encarnacion/",
"title": "Living in Encarnación, Paraguay: Costanera, Beaches and Expat Life",
"h1": "Living in Encarnación",
"kicker": "Where to live",
"description": "Encarnación for expats: Paraguay's riverside 'Pearl of the South', with the Costanera, the Playa San José beach, the bridge to Posadas in Argentina and the Jesuit mission ruins nearby.",
"lead": "Encarnación, about 100,000 people (170,000 with its metropolitan area), sits on the Paraná River across from Posadas, Argentina. Its palm-lined Costanera and city beaches make it Paraguay's summer capital, and its compact size, lower costs and slower pace draw retirees and remote workers.",
"checked": CHECKED,
"facts": [
    ("Population", "About 100,000 (170,000 metro)"),
    ("Known for", "Costanera, Playa San José"),
    ("Across the river", "Posadas, Argentina"),
    ("Nearby", "Jesuit missions (UNESCO)"),
],
"body": """
<h2 id="life">Daily life</h2>
<p>The Costanera runs along the river with bike paths and some of the best urban beaches in this landlocked country, Playa San José the busiest. Most foreigners rent near the Costanera for the river views and better internet. Lunch specials in local restaurants cost a few dollars.</p>
<h2 id="pros">Who it suits</h2>
<p>It suits people who want a walkable city with lower costs than Asunción. In summer the beach and carnival bring crowds; the rest of the year it is quiet.</p>
<h2 id="cons">Trade-offs</h2>
<p>Specialist health care, most government offices and the international airport are in Asunción, several hours away by road. Plan for trips to the capital, and check what your health insurance covers locally. See <a href="/healthcare/health-insurance/">health insurance</a>.</p>
<h2 id="nearby">Nearby</h2>
<p>The Jesuit mission ruins of Trinidad and Jesús de Tavarangüé, a UNESCO World Heritage Site, are a short drive away, and the bridge to Posadas makes weekends in Argentina easy. Coming from Asunción to look around, a hire car makes it easy to see the missions on the same trip.</p>
{CARS_BOX}
""",
"faq": [
    ("Is Encarnación cheaper than Asunción?", "Generally yes, especially for rent and services."),
    ("Is there an airport in Encarnación?", "Paraguay's international flights all use Asunción's Silvio Pettirossi airport."),
],
"sources": [SRC_ENC, SRC_ENC2, SRC_BEST, SRC_FLIGHTS],
"related": ["/where-to-live/best-places-to-live/", "/where-to-live/asuncion/", "/cost-of-living/cost-of-living-in-paraguay/"],
},
]

from mail_vpn import add_mail_vpn  # noqa: E402
PAGES = add_mail_vpn(PAGES)

for _p in PAGES:
    b = _p["body"]
    for k, v in {"{AFF}": AFF, "{WISE}": WISE, "{SAFETYWING}": SAFETYWING, "{ICI}": ICI, "{GENKI_TRAVELER}": GENKI_TRAVELER, "{GENKI_NATIVE}": GENKI_NATIVE, "{PREPLY}": PREPLY,
                 "{ITALKI}": ITALKI, "{ROCKET}": ROCKET, "{CARS_BOX}": CARS_BOX, "{CARS}": CARS, "{MAIL}": MAIL,
                 "{FLIGHTS}": FLIGHTS, "{ESIM}": ESIM, "{TRANSFER}": TRANSFER}.items():
        b = b.replace(k, v)
    _p["body"] = b
