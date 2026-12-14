"""Settings for the drivrhud.com page generator. Change values here, not in build.py."""

SITE = "https://drivrhud.com"
APP_ID = "6836345181"

# App Store provider token ("pt") for campaign links.
# TODO: fill in. Find it in App Store Connect > Apps > Drivr > Analytics > Acquisition >
# "Generate Campaign Link": the generated link contains pt=XXXXXXXX. Leave empty until then;
# links still work, Apple just will not attribute them to a campaign.
PROVIDER_TOKEN = "129824890"

# Set to True once Drivr 1.2 is live in the App Store. It switches two things at once:
# - speed camera and average speed check pages lose their "coming in 1.2" notice;
# - Spanish and Italian count as app languages (1.2 is translated into es and it), so the
#   "the app is available in English, Dutch, German and French" note on es/it pages disappears.
CAMERAS_LIVE = False

# Languages the app itself is translated into. Pages in other languages say so.
APP_LANGS = {"en", "nl", "de", "fr"} | ({"es", "it"} if CAMERAS_LIVE else set())

# Site languages, in menu order.
LANGS = ["en", "nl", "de", "fr", "es", "it"]

# Speed limit data (gitgitkemp/drivr-limits). The first manifest lists the other sites.
MANIFEST_URL = "https://gitgitkemp.github.io/drivr-limits/manifest.json"

# Date the hand-written texts were last revised (used as lastmod for pages without data).
CONTENT_DATE = "2026-12-12"
