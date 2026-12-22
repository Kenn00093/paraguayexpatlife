"""Booking.com links through CJ Affiliate (approved 10 Dec 2026, advertiser Booking.com LATAM 7864342).

Deep links: https://www.kqzyfj.com/click-<site PID>-<link AID>?url=<Booking.com page>.
tracking.py adds sid=<site code>-<page> to every CJ link at build time.
"""
import urllib.parse as _up

CJ_PID = "101955743"      # this site's CJ promotional property ID
CJ_AID = "17293137"     # Booking.com LATAM evergreen deep link
_AFF = 'rel="sponsored nofollow noopener" target="_blank"'


def booking_url(place=None):
    """Booking.com search results for a place (or the home page)."""
    dest = "https://www.booking.com/"
    if place:
        dest = "https://www.booking.com/searchresults.html?ss=" + _up.quote_plus(place)
    return f"https://www.kqzyfj.com/click-{CJ_PID}-{CJ_AID}?url=" + _up.quote(dest, safe="")


def booking_link(place, text):
    return f'<a href="{booking_url(place)}" {_AFF}>{text}</a>'


def _box(place, what):
    return (f'<p class="book">Visiting first? Compare {what} on {booking_link(place, "Booking.com")}, '
            'with recent guest reviews and the cancellation terms shown before you book.</p>')


# Booking.com boxes appended to page bodies at build time (build.py).
STAY = {path: _box(place, what) for path, place, what in [
    ("/start-here/arriving-in-paraguay/", "Asuncion, Paraguay", "hotels and apartments in Asunción for your first nights"),
    ("/where-to-live/asuncion/", "Asuncion, Paraguay", "places to stay in Asunción"),
    ("/where-to-live/encarnacion/", "Encarnacion, Paraguay", "places to stay in Encarnación"),
    ("/where-to-live/best-places-to-live/", "Paraguay", "places to stay in the towns on your shortlist"),
    ('/start-here/moving-to-paraguay/', 'Asuncion, Paraguay', 'places to stay in Asunción for a scouting trip'),
    ('/start-here/entry-requirements/', 'Asuncion, Paraguay', 'places to stay in Asunción'),
    ('/where-to-live/', 'Paraguay', 'places to stay in the towns on your shortlist'),
]}
