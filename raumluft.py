# Raumluft-Live-Seite für PythonAnywhere (Flask-Blueprint)
#
# Liefert live.html nur unter einem geheimen Link aus:
#     https://DEINNAME.pythonanywhere.com/raumluft/<TOKEN>
# Jeder andere Aufruf bekommt "404 Not Found", die Seite ist also nicht auffindbar.
#
# Einbinden in deine bestehende Flask-App (z. B. flask_app.py der LAN-Party-Seite):
#     from raumluft import raumluft
#     app.register_blueprint(raumluft)

import os
import secrets

from flask import Blueprint, abort, make_response

# Geheimes Wort für den Link. Lang und zufällig wählen, z. B. 20 Zeichen.
# Solange hier der Platzhalter steht, liefert die Seite absichtlich nur 404.
TOKEN = "HIER-GEHEIMES-WORT-EINTRAGEN"

HTML_DATEI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live.html")

raumluft = Blueprint("raumluft", __name__)


@raumluft.route("/raumluft/<token>")
@raumluft.route("/raumluft/<token>/")
def live(token):
    if TOKEN.startswith("HIER-") or not secrets.compare_digest(token, TOKEN):
        abort(404)
    with open(HTML_DATEI, encoding="utf-8") as f:
        antwort = make_response(f.read())
    antwort.headers["Content-Type"] = "text/html; charset=utf-8"
    # Link mit Token nicht an andere Seiten (z. B. Google Fonts) weitergeben
    antwort.headers["Referrer-Policy"] = "no-referrer"
    # Nicht in Suchmaschinen aufnehmen
    antwort.headers["X-Robots-Tag"] = "noindex, nofollow"
    antwort.headers["Cache-Control"] = "no-store"
    return antwort
