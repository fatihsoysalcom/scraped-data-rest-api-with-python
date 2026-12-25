import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Simulated scraped raw data store (e.g., e-commerce product tracking)
SCRAPED_DATABASE = [
    {"id": 1, "title": "Wireless Mouse", "price": 249.99, "currency": "TRY", "in_stock": True},
    {"id": 2, "title": "Mechanical Keyboard", "price": 899.50, "currency": "TRY", "in_stock": False},
    {"id": 3, "title": "UltraWide Monitor", "price": 4500.00, "currency": "TRY", "in_stock": True}
]

class ScrapedDataAPIHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()

    def do_GET(self):
        parsed_url = urlparse(self.path)
        path = parsed_url.path
        query_params = parse_qs(parsed_url.query)

        # Route: Health Check
        if path == "/api/health":
            self._set_headers(200)
            self.wfile.write(json.dumps({"status": "healthy", "source": "web-scraper-pipeline"}).encode('utf-8'))
            return

        # Route: List/Filter Scraped Products
        if path == "/api/products":
            data = SCRAPED_DATABASE
            
            # Implement simple query parameter filtering (Data validation layer concept)
            if 'in_stock' in query_params:
                val = query_params['in_stock'][0].lower() == 'true'
                data = [p for p in data if p['in_stock'] == val]

            response_payload = {
                "count": len(data),
                "results": data
            }
            self._set_headers(200)
            self.wfile.write(json.dumps(response_payload, ensure_ascii=False).encode('utf-8'))
            return

        # 404 Not Found for undefined routes
        self._set_headers(404)
        self.wfile.write(json.dumps({"error": "Endpoint not found"}).encode('utf-8'))

def run(server_class=HTTPServer, handler_class=ScrapedDataAPIHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"Server running on http://localhost:{port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    httpd.server_close()
    print("Server stopped.")

if __name__ == '__main__':
    run()