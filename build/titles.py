"""Short <title> tags (about 60 characters) so Google does not cut them off. Page headings are unchanged."""
import html

from config import SITE_NAME

SHORT_TITLES = {
    '/': 'Paraguay Expat Life: Residency, Costs and Moving',
    '/cost-of-living/cost-of-living-in-paraguay/': 'Cost of Living in Paraguay 2026: Rent and Budgets',
    '/healthcare/health-insurance/': 'Health Insurance in Paraguay for Expats: IPS and Private',
    '/money/banking-and-money-transfers/': 'Banking in Paraguay for Foreigners: Accounts and Transfers',
    '/residency/cedula/': 'Paraguayan Cédula for Foreigners: How to Get Your ID Card',
    '/residency/permanent-residency/': 'Paraguay Permanent Residency 2026: How to Convert',
    '/residency/temporary-residency/': 'Paraguay Temporary Residency 2026: Requirements, Documents',
    '/start-here/arriving-in-paraguay/': 'Arriving in Paraguay: Flights, Airport Transfers and SIMs',
    '/start-here/entry-requirements/': 'Paraguay Entry Requirements 2026: Who Enters Visa-Free',
    '/start-here/getting-your-mail/': 'Getting Your Mail in Paraguay: Couriers, Virtual Mailboxes',
    '/start-here/moving-to-paraguay/': 'Moving to Paraguay in 2026: A Step-by-Step Guide',
    '/start-here/vpn/': 'Why Expats in Paraguay Use a VPN: Banking and Streaming',
    '/where-to-live/best-places-to-live/': 'Best Places to Live in Paraguay for Expats',
    '/where-to-live/encarnacion/': 'Living in Encarnación, Paraguay: Beaches and Expat Life',
}


def short_title(path, title):
    """Title tag text: a short version where one is set, and the site name only when it fits (Google shows it anyway)."""
    title = SHORT_TITLES.get(path, title)
    full = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return full if len(html.unescape(full)) <= 62 else title.replace(f" | {SITE_NAME}", "")
