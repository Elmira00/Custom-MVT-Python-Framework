
import time

class MiddlewareManager:
    def __init__(self):
        self.middlewares = []

    def add(self, middleware_func):
        self.middlewares.append(middleware_func)

    def process_request(self, request):
        for mw in self.middlewares:
            response = mw(request)
            if response:
                return response
        return None

def log_middleware(request):
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {request.method} sorğu gəldi: {request.path}")
    return None