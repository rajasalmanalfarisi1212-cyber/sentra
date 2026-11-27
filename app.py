import http.server as h; h.ThreadingHTTPServer(("0.0.0.0",5000),h.SimpleHTTPRequestHandler).serve_forever()
