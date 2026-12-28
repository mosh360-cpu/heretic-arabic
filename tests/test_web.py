# SPDX-License-Identifier: AGPL-3.0-or-later

import os
import sys
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from threading import Thread
from unittest.mock import patch

from heretic.web import Handler, read_config, read_status


class WebTests(unittest.TestCase):
    def test_status_and_config_read_arabic_preset(self) -> None:
        with (
            patch.dict(os.environ, {"HERETIC_CONFIG_FILE": "config.arabic.toml"}),
            patch.object(sys, "argv", ["heretic"]),
        ):
            status = read_status()
            config = read_config()
        self.assertTrue(status["ready"])
        self.assertEqual(status["language"], "ar")
        self.assertEqual(config["language"], "ar")
        self.assertTrue(config["private_uploads"])
        self.assertFalse(config["shell_enabled"])

    def test_http_routes_return_content(self) -> None:
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            connection = HTTPConnection("127.0.0.1", port, timeout=2)
            connection.request("GET", "/")
            response = connection.getresponse()
            self.assertEqual(response.status, 200)
            self.assertIn("text/html", response.getheader("Content-Type"))
            connection.close()

            connection = HTTPConnection("127.0.0.1", port, timeout=2)
            connection.request("GET", "/api/status")
            response = connection.getresponse()
            self.assertEqual(response.status, 200)
            self.assertIn("application/json", response.getheader("Content-Type"))
            connection.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)
