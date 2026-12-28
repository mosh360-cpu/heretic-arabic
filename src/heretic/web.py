# SPDX-License-Identifier: AGPL-3.0-or-later

import argparse
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from .config import Settings


PAGE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Heretic العربي</title>
  <style>
    :root { color-scheme: dark; font-family: system-ui, sans-serif; }
    body { max-width: 900px; margin: 0 auto; padding: 2rem; background: #101418; color: #edf2f7; }
    .card { background: #1b2229; border: 1px solid #303a44; border-radius: 12px; padding: 1rem; margin: 1rem 0; }
    code { direction: ltr; display: inline-block; background: #0d1117; padding: 0.15rem 0.4rem; border-radius: 6px; }
    .ok { color: #7ee787; } .warn { color: #f2cc60; }
  </style>
</head>
<body>
  <h1>Heretic العربي</h1>
  <p>واجهة خفيفة لمعاينة الإعدادات دون تحميل نموذج لغة أو استخدام GPU.</p>
  <div class="card"><h2>الحالة</h2><div id="status">جارٍ التحميل...</div></div>
  <div class="card"><h2>الإعداد المختار</h2><pre id="config">جارٍ التحميل...</pre></div>
  <script>
    async function load(path, target) {
      const response = await fetch(path);
      const value = await response.json();
      target.textContent = JSON.stringify(value, null, 2);
    }
    fetch("/api/status").then(r => r.json()).then(v => {
      const status = document.getElementById("status");
      status.innerHTML = `<span class="${v.ready ? "ok" : "warn"}">${v.message}</span>`;
    });
    load("/api/config", document.getElementById("config"));
  </script>
</body>
</html>"""


def _settings() -> Settings:
    previous_argv = sys.argv
    try:
        sys.argv = ["heretic"]
        return Settings(model="dummy")
    finally:
        sys.argv = previous_argv


def read_status() -> dict[str, object]:
    config_file = os.environ.get("HERETIC_CONFIG_FILE")
    try:
        settings = _settings()
        return {
            "ready": True,
            "message": "الإعداد صالح ويمكن تشغيل واجهة المعاينة.",
            "language": settings.language,
            "config_file": config_file or "الإعداد الافتراضي",
        }
    except Exception as error:
        return {
            "ready": False,
            "message": f"الإعداد غير صالح: {error}",
            "language": "ar",
            "config_file": config_file or "الإعداد الافتراضي",
        }


def read_config() -> dict[str, object]:
    try:
        settings = _settings()
        return {
            "language": settings.language,
            "quantization": settings.quantization.value,
            "private_uploads": settings.upload_repo_private,
            "reproducibility": settings.upload_reproducibility_information,
            "shell_enabled": settings.enable_shell,
            "trials": settings.n_trials,
            "startup_trials": settings.n_startup_trials,
        }
    except Exception as error:
        return {"error": str(error)}


class Handler(BaseHTTPRequestHandler):
    server_version = "HereticArabicWeb/1.0"

    def _json(self, payload: dict[str, object]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/":
            body = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
        elif path == "/api/status":
            self._json(read_status())
        elif path == "/api/config":
            self._json(read_config())
        else:
            self.send_error(404)

    def log_message(self, format: str, *args: object) -> None:
        return


def main() -> None:
    parser = argparse.ArgumentParser(description="واجهة Heretic العربية المحلية")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8080, type=int)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"واجهة Heretic العربية تعمل على http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
