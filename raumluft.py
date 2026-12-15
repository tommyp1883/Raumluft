# Raumluft-Live-Seite für PythonAnywhere (Flask-Blueprint)
#
# Liefert live.html nur unter einem geheimen Link aus:
#     https://DEINNAME.pythonanywhere.com/raumluft/<GEHEIMWORT>
# Jeder andere Aufruf bekommt "404 Not Found", die Seite ist also nicht auffindbar.
#
# Das Geheimwort steht NICHT hier im Code, sondern in der Datei
#     raumluft_token.txt   (im selben Ordner wie diese Datei)
# Sie ist in .gitignore eingetragen und wird von "git pull" nie überschrieben.
# Fehlt die Datei oder ist sie leer bzw. kürzer als 12 Zeichen, bleibt die Seite gesperrt.
#
# Einbinden in deine bestehende Flask-App (z. B. flask_app.py der LAN-Party-Seite):
#     from raumluft import raumluft
#     app.register_blueprint(raumluft)

import os
import secrets

from flask import Blueprint, abort, make_response

ORDNER = os.path.dirname(os.path.abspath(__file__))
HTML_DATEI = os.path.join(ORDNER, "live.html")
TOKEN_DATEI = os.path.join(ORDNER, "raumluft_token.txt")

raumluft = Blueprint("raumluft", __name__)


def geheimwort():
    # Wird bei jedem Aufruf neu gelesen: Ein neues Wort gilt sofort, ohne Reload.
    try:
        with open(TOKEN_DATEI, encoding="utf-8") as f:
            wort = f.read().strip()
    except OSError:
        return None
    return wort if len(wort) >= 12 else None


@raumluft.route("/raumluft/<token>")
@raumluft.route("/raumluft/<token>/")
def live(token):
    wort = geheimwort()
    if wort is None or not secrets.compare_digest(token.encode(), wort.encode()):
        abort(404)
    with open(HTML_DATEI, encoding="utf-8") as f:
        antwort = make_response(f.read())
    antwort.headers["Content-Type"] = "text/html; charset=utf-8"
    # Link mit Geheimwort nicht an andere Seiten (z. B. Google Fonts) weitergeben
    antwort.headers["Referrer-Policy"] = "no-referrer"
    # Nicht in Suchmaschinen aufnehmen
    antwort.headers["X-Robots-Tag"] = "noindex, nofollow"
    antwort.headers["Cache-Control"] = "no-store"
    return antwort
