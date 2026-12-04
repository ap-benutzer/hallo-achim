from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

besuche = 0

class Seite(BaseHTTPRequestHandler):
    def do_GET(self):
        global besuche
        besuche += 1
        jetzt = datetime.now().strftime("%d.%m.%Y, %H:%M:%S")
        html = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Achims Python-Container</title></head>
<body style="font-family:sans-serif;text-align:center;margin-top:15%">
  <h1>Hallo, ich bin Obi van Kenobi und lerne Docker! &#x1F40D;&#x1F433;</h1>
  <p>Diese Seite wurde gerade von Python gebaut: {jetzt}</p>
  <p>Aufrufe seit dem Start des Containers: {besuche}</p>
</body></html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

print("Webseite laeuft auf Port 8000", flush=True)
HTTPServer(("0.0.0.0", 8000), Seite).serve_forever()
