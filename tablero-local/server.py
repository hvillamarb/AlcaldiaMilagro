#!/usr/bin/env python3
"""
Servidor local del tablero de conteo (solo librería estándar de Python 3.8+).

Uso:
  python3 server.py --fuente "https://URL-DEL-JSON-DE-RESULTADOS"
  python3 server.py --fuente ejemplo.json        # para probar la interfaz

Luego abre http://localhost:8080/#alcaldias/milagro-guayas

El navegador no puede leer directamente el JSON de otro sitio (CORS), por eso
este servidor lo descarga y se lo entrega a la página en /api/resultados.
"""
import argparse, json, os, time, urllib.request
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

AQUI = os.path.dirname(os.path.abspath(__file__))
cache = {"t": 0, "body": None, "err": None}


def descargar(fuente, cada):
    ahora = time.time()
    if cache["body"] is not None and ahora - cache["t"] < cada:
        return cache["body"]
    if fuente.startswith("http"):
        req = urllib.request.Request(fuente, headers={
            "User-Agent": "Mozilla/5.0 (tablero-conteo-local)",
            "Accept": "application/json,*/*",
        })
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.read().decode("utf-8", "replace")
    else:
        with open(os.path.join(AQUI, fuente), encoding="utf-8") as f:
            raw = f.read()
    json.loads(raw)  # valida que sea JSON
    cache.update(t=ahora, body=raw, err=None)
    return raw


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=AQUI, **k)

    def do_GET(self):
        if self.path.startswith("/api/resultados"):
            try:
                raw = descargar(ARGS.fuente, ARGS.cada)
                body = json.dumps({"descargado": time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(cache["t"])),
                                   "datos": json.loads(raw)}).encode()
                self.send_response(200)
            except Exception as e:  # muestra el error en la página
                body = json.dumps({"error": str(e)}).encode()
                self.send_response(502)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        return super().do_GET()

    def log_message(self, fmt, *a):
        if "/api/" in (a[0] if a else ""):
            print(time.strftime("%H:%M:%S"), a[0], a[1] if len(a) > 1 else "")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--fuente", required=True, help="URL del JSON de resultados o archivo local")
    p.add_argument("--puerto", type=int, default=8080)
    p.add_argument("--cada", type=int, default=30, help="segundos mínimos entre descargas a la fuente")
    ARGS = p.parse_args()
    print(f"Tablero en http://localhost:{ARGS.puerto}/#alcaldias/milagro-guayas")
    print(f"Fuente: {ARGS.fuente} (máx. 1 descarga cada {ARGS.cada}s)")
    ThreadingHTTPServer(("0.0.0.0", ARGS.puerto), H).serve_forever()
