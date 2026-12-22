"""Servidor local del simulador de pH. Solo escucha en 127.0.0.1."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import webbrowser

root = Path(__file__).resolve().parent
PORT = 8766
url = f"http://127.0.0.1:{PORT}/index.html"
class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      ".webmanifest": "application/manifest+json",
                      ".js": "application/javascript"}
handler = partial(Handler, directory=str(root))
try:
    with ThreadingHTTPServer(("127.0.0.1", PORT), handler) as server:
        print("Simulador de pH: " + url)
        print("Pulsa Ctrl+C para cerrar el servidor.")
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
except OSError as exc:
    print("No se pudo iniciar el servidor local:", exc)
    input("Pulsa Intro para salir.")
