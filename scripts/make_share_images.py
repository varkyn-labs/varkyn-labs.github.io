"""Renders the share cards (Open Graph / Twitter, 1200x630) from scripts/share/card.html with local headless
Chrome. Run from the repo root: python scripts/make_share_images.py. Needs Google Chrome; makes no external
requests (fonts and logos are this repo's own files)."""
import functools, http.server, pathlib, socketserver, subprocess, sys, threading, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
CARDS = {
    "assets/share.png": {"label": "VARKYN.DEV", "title": "Flutter apps and", "em": "developer products.",
                         "sub": "Designed, built and signed off before every release."},
    "assets/share-kit.png": {"label": "OFFLINE-FIRST STARTER", "title": "Works offline.", "em": "Syncs when you're back online.",
                             "sub": "A Flutter starter with offline sync, sign-in, payments and account deletion."},
}
CHROME = r"C:/Program Files/Google/Chrome/Application/chrome.exe" if sys.platform == "win32" else "google-chrome"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        for out, card in CARDS.items():
            url = f"http://127.0.0.1:{srv.server_address[1]}/scripts/share/card.html?{urllib.parse.urlencode(card)}"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--window-size=1200,630", "--virtual-time-budget=4000", f"--screenshot={ROOT / out}", url],
                           check=True, capture_output=True)
            print("wrote", out)
    finally:
        srv.shutdown()


if __name__ == "__main__":
    main()
