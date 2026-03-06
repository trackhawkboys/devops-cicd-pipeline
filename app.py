from http.server import BaseHTTPRequestHandler, HTTPServer
#
import logging

class RequestHandler(BaseHTTPRequestHandler):
#
    def do_GET(self):
        logging.info("Request received")

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        message = "Welcome to Denzel's Domain Expansion!"
        self.wfile.write(bytes(message, "utf8"))


server = HTTPServer(("0.0.0.0", 8081), RequestHandler)
#        
#                    cilent.    port 
print("Server running on port 8081")

server.serve_forever()