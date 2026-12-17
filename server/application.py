import http.server
import socketserver

PORT = 8000


class TestMe:
    def take_five(self):
        return 5

    def port(self):
        return PORT


def run_server():
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print("serving at port", PORT)
        httpd.serve_forever()


if __name__ == "__main__":
    run_server()
