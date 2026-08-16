from http.server import BaseHTTPRequestHandler, HTTPServer
from core.response import Response
from core.router import router
from core.request import Request
from core.middleware import MiddlewareManager, log_middleware
import time
from core.monitor import Monitor
import urllib.parse  
from core.security import Security

middleware_manager = MiddlewareManager()
middleware_manager.add(log_middleware)

class CustomHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.handle_request("GET")

    def do_POST(self):
        self.handle_request("POST")

    def handle_request(self, method):
        start_time = time.time()
        path_only = self.path.split("?")[0]
        
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = ""
        if content_length > 0:
            post_data = self.rfile.read(content_length).decode('utf-8')
            
        request = Request(method=method, path=path_only, headers=self.headers)
        if method == "POST" and post_data:
            parsed_data = urllib.parse.parse_qs(post_data)
            
            request.POST = {k: Security.sanitize_input(v[0]) for k, v in parsed_data.items()}
            
        elif not hasattr(request, 'POST'):
            request.POST = {}
            
        mw_response = middleware_manager.process_request(request)
        if mw_response:
            response = mw_response
        else:
            view_func, kwargs = router.resolve(path_only)
            if view_func:
                try:
                    response = view_func(request, **kwargs)
                    if not isinstance(response, Response):
                        response = Response(content=str(response))
                except Exception as e:
                    print(f"Server xətası: {e}")
                    response = Response(content="<h1>500 Internal Server Error</h1>", status_code=500)
            else:
                response = Response(content="<h1>404 Not Found</h1>", status_code=404)

        self.send_response(response.status_code)
        self.send_header("Content-Type", response.content_type)
        
        if hasattr(response, 'headers') and response.headers:
            for key, value in response.headers.items():
                self.send_header(key, value)
                
        self.end_headers()
        
        if isinstance(response.content, str):
            self.wfile.write(response.content.encode('utf-8'))
        else:
            self.wfile.write(response.content)
        
        duration = time.time() - start_time
        Monitor.add_log(method, path_only, response.status_code, duration)

def run_server(port=8000):
    import config.urls  
    server_address = ("127.0.0.1", port)
    httpd = HTTPServer(server_address, CustomHandler)
    print(f"Server işə düşdü: http://{server_address[0]}:{server_address[1]}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dayandırıldı.")
        httpd.server_close()