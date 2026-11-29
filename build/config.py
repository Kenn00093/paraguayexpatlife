"""Site-wide settings for ParaguayExpatLife.com."""

SITE_NAME = "Paraguay Expat Life"
SITE_URL = "https://paraguayexpatlife.com"
SITE_TAGLINE = "A practical guide to moving to and living in Paraguay"
SITE_CODE = "pyel"         # affiliate sub-ID prefix
THEME_COLOR = "#123A63"
LANG = "en-CA"
BOOK_WORD = "buy"
SOURCES_NOTE = "Rules, fees and prices change. Check with the official source before you act."

SITE_LIVE = True

NAV = [
    ("/start-here/", "Start here"),
    ("/residency/", "Residency"),
    ("/cost-of-living/", "Cost of living"),
    ("/healthcare/", "Healthcare"),
    ("/money/", "Money"),
    ("/where-to-live/", "Where to live"),
]

SECTIONS = {
    "start-here": ("Start here", "/start-here/"),
    "residency": ("Residency", "/residency/"),
    "cost-of-living": ("Cost of living", "/cost-of-living/"),
    "healthcare": ("Healthcare", "/healthcare/"),
    "money": ("Money", "/money/"),
    "where-to-live": ("Where to live", "/where-to-live/"),
}
