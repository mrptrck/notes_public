import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class QuartzHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        result = super().translate_path(path)
        if not os.path.exists(result) and not os.path.splitext(result)[1]:
            html_file = result + ".html"
            if os.path.isfile(html_file):
                return html_file
        return result

ThreadingHTTPServer(("localhost", 8000), QuartzHandler).serve_forever()
