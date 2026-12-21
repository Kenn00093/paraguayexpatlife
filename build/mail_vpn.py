"""Mail and VPN guides (Traveling Mailbox and NordVPN), added 2026-12-21.

PAGES_MV holds the two pages. INBOUND adds one line to existing guides so they link here.
NordVPN runs on CJ: tracking.py adds sid=<site>-<page>. Traveling Mailbox has one code for all sites.
"""

PAGES_MV = [
{
"path": '/start-here/getting-your-mail/',
"title": 'Getting Your Mail in Paraguay: Couriers, Parcels and Virtual Mailboxes',
"h1": 'Getting your mail in Paraguay',
"kicker": 'Start here',
"description": 'How expats get mail in Paraguay: why few rely on the national post, how Miami parcel boxes work, and how a virtual mailbox handles letters from home.',
"lead": "Few expats rely on Paraguay's national post for anything important. Most use a local courier with a Miami address for online shopping, and a virtual mailbox to read bank, pension and tax letters from home.",
"checked": '2026-12-21',
"facts": [
    ('National post', 'Widely seen as unreliable'),
    ('Online shopping', 'Courier with a Miami address'),
    ('Letters from home', 'Virtual mailbox'),
    ('Set up', 'Before you move'),
],
"body": """
<h2 id="local">Mail and parcels sent to Paraguay</h2>
<ul>
<li><strong>Local couriers:</strong> companies such as GlobalBox give you a free Miami address (<em>casilla</em>). You shop online, they fly the parcel to Paraguay, and you pay the freight.</li>
<li><strong>International couriers:</strong> DHL or FedEx is the best choice for a passport, bank card or original document.</li>
<li><strong>The national post:</strong> fine for a postcard, but don't use it for anything you can't replace.</li>
</ul>
<p>A courier's Miami address is for parcels. It isn't meant for your bank or tax office, which is where a virtual mailbox comes in.</p>
<h2 id="virtual-mailbox">Letters from the US: use a virtual mailbox</h2>
<p><a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> gives you a US street address. Your letters go there instead of to your old home, and you read them online from Paraguay. You can have mail opened and scanned, forwarded anywhere in the world, or shredded.</p>
<ul>
<li><strong>Price:</strong> US$15 a month for up to 40 envelopes and 35 scanned pages, or US$25 for 100 envelopes and 80 pages. Junk mail doesn't count.</li>
<li><strong>Forwarding:</strong> postage plus US$2 a shipment, by USPS, UPS or FedEx.</li>
<li><strong>Cheques:</strong> they can be posted to your bank for deposit for US$4.95 each, plus postage.</li>
</ul>
<h3>Setting it up</h3>
<ol>
<li>Sign up at <a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> and choose your address.</li>
<li>Fill in USPS Form 1583, which lets the company receive your mail. You need two forms of ID.</li>
<li>Confirm your identity on a video call. You can do this from abroad, but it's easier before you leave.</li>
<li>File a change of address with USPS, then update your bank, card companies and tax office.</li>
</ol>
<p>Ask your bank first whether it accepts a mailbox service as your address. Some want a home address on file as well.</p>
<h2 id="not-american">If your mail isn't from the US</h2>
<p>The address is in the US, so it only helps with mail sent there. For Canada, the UK, Australia and elsewhere, use your own post office's redirection service or a trusted relative, and switch every account you can to paperless.</p>
<h2 id="checklist">Before you move</h2>
<ul>
<li>List everyone who still posts you letters, and switch what you can to paperless.</li>
<li>Bring the original documents you need for residency with you. Don't have them posted. See <a href="/residency/temporary-residency/">temporary residency</a>.</li>
<li>Keep a bank account open at home. See <a href="/money/banking-and-money-transfers/">banking and money transfers</a>.</li>
</ul>
""",
"faq": [
    ('Is the post reliable in Paraguay?', "It's widely seen as unreliable. Most expats use couriers for parcels and documents."),
    ('How do expats get US mail in Paraguay?', 'Many use a virtual mailbox: letters go to a US address, and you read the scans online.'),
    ('How much does Traveling Mailbox cost?', 'Plans start at US$15 a month for up to 40 envelopes and 35 scanned pages.'),
],
"sources": [
    ('MyPyMail: receiving mail in Paraguay (a local mailbox company)', 'https://www.mypymail.com/receiving-mail-in-paraguay/'),
    ('GlobalBox: Miami address for Paraguay (Spanish)', 'https://globalbox.com.py/'),
    ('USPS: Form 1583, delivery of mail through an agent (PDF)', 'https://about.usps.com/forms/ps1583.pdf'),
],
"related": ['/start-here/moving-to-paraguay/', '/start-here/vpn/', '/money/banking-and-money-transfers/'],
},
{
"path": '/start-here/vpn/',
"title": 'Why Expats in Paraguay Use a VPN: Banking, Streaming and Privacy',
"h1": 'Using a VPN in Paraguay',
"kicker": 'Start here',
"description": 'Why a VPN matters when you live in Paraguay: home bank logins, government sites, streaming and shared Wi-Fi, plus how to set up NordVPN.',
"lead": 'When you live in Paraguay, some banks, pension and government sites at home may block or flag your logins. A VPN lets you connect through your home country and keeps your browsing private on shared Wi-Fi. We suggest NordVPN.',
"checked": '2026-12-21',
"facts": [
    ('Legal', 'Yes, as in most of Latin America'),
    ('Most useful for', 'Banks and official sites'),
    ('Our pick', 'NordVPN'),
    ('Set up', 'Before you move'),
],
"body": """
<h2 id="why">Why it matters when you live abroad</h2>
<ul>
<li><strong>Banks and pensions:</strong> a blocked login can lock you out of your money until you phone home.</li>
<li><strong>Government and tax sites:</strong> some are unreliable or closed to foreign connections.</li>
<li><strong>Streaming:</strong> your subscriptions may show a different catalogue.</li>
<li><strong>Shared Wi-Fi:</strong> useful in Asunción's cafés and shared offices, and in short-term rentals.</li>
</ul>
<p>A VPN hides where you're connecting from, but it doesn't change your obligations. Tell your bank you've moved if its terms require it.</p>
<h2 id="what">What a VPN does, and what it doesn't</h2>
<p>A VPN encrypts your connection and sends it through a server in a country you choose. The Wi-Fi owner can't see which sites you visit, and websites see the server's location instead of yours.</p>
<p>It isn't a cure-all. The US Federal Trade Commission says public Wi-Fi is now usually safe, because most websites encrypt your data. A VPN adds privacy on top of that, but it won't protect you from a scam site or a weak password.</p>
<h2 id="nordvpn">Why we suggest NordVPN</h2>
<p><a href="https://www.jdoqocy.com/click-101955743-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> is a well-known paid service that suits travel:</p>
<ul>
<li>One account covers up to 10 devices, so a family can share it.</li>
<li>It has servers in most countries, including the US, Canada and the UK.</li>
<li>There are apps for phones, computers and many TVs.</li>
<li>It has a 30-day money-back guarantee, so you can test it before you travel.</li>
</ul>
<p class="book"><a href="https://www.jdoqocy.com/click-101955743-15545954" rel="sponsored nofollow noopener" target="_blank">See NordVPN plans</a></p>
<h2 id="setup">Set it up before you leave</h2>
<ol>
<li>Install <a href="https://www.jdoqocy.com/click-101955743-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> on every device while you're still at home.</li>
<li>Connect to a server in your home country and test your bank, email and streaming apps.</li>
<li>Turn on automatic connection for unknown Wi-Fi networks.</li>
<li>Check how your bank sends login codes. If it uses text messages, keep your home number working.</li>
</ol>
<p>If a site refuses to load with the VPN on, try another server or turn it off for that site. Check each streaming service's terms too, because some limit use outside your home country.</p>
<p>For mobile data from day one, see <a href="/start-here/arriving-in-paraguay/">arriving in Paraguay</a>.</p>
""",
"faq": [
    ('Is it legal to use a VPN in Paraguay?', 'Yes. VPNs are legal in most of Latin America, and we found no restriction in Paraguay.'),
    ('Do I need a VPN in Paraguay?', "It isn't essential, but it's useful if you use hotel or café Wi-Fi a lot, log in to a home bank account, or want extra privacy."),
    ('Are free VPNs good enough?', 'Usually not for regular use. Many are slow or limit your data, and some make money from your browsing data. A paid service with a refund period is a safer choice.'),
],
"sources": [
    ('US Federal Trade Commission: are public Wi-Fi networks safe?', 'https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know'),
    ('NordVPN: features and guarantee', 'https://nordvpn.com/pro/'),
    ('Gizmodo: VPN laws by country', 'https://gizmodo.com/best-vpn/are-vpns-legal'),
],
"related": ['/start-here/arriving-in-paraguay/', '/start-here/getting-your-mail/', '/money/banking-and-money-transfers/'],
},
]

INBOUND = {
    '/start-here/arriving-in-paraguay/': '<p>Settling in? See <a href="/start-here/vpn/">using a VPN in Paraguay</a> and <a href="/start-here/getting-your-mail/">getting your mail</a>.</p>',
}


def add_mail_vpn(pages):
    have = {p['path'] for p in pages}
    assert set(INBOUND) <= have, set(INBOUND) - have
    for p in pages:
        p['body'] += INBOUND.get(p['path'], '')
    return pages + PAGES_MV
