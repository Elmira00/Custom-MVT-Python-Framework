import re

class Router:
    def __init__(self):
        self.routes = []

    def add_route(self, path_str, view_func):
        
        def replace_int(match):
            return f"(?P<{match.group(1)}>\\d+)"
            
        def replace_str(match):
            return f"(?P<{match.group(1)}>[^/]+)"
            
        pattern_str = re.sub(r"<int:(\w+)>", replace_int, path_str)
        pattern_str = re.sub(r"<str:(\w+)>", replace_str, pattern_str)
        pattern_str = f"^{pattern_str}$" 
        
        compiled_pattern = re.compile(pattern_str)
        self.routes.append((compiled_pattern, view_func))

    def resolve(self, path_str):
        for pattern, view_func in self.routes:
            match = pattern.match(path_str)
            if match:
                kwargs = match.groupdict()
                
                for key, value in kwargs.items():
                    if value.isdigit():
                        kwargs[key] = int(value)
                        
                return view_func, kwargs
                
        return None, {}

router = Router()

def path(path_str, view_func):
    router.add_route(path_str, view_func)
    return (path_str, view_func)


def resolve(self, path_str):
        print(f"\n[DEBUG] Brauzer bu URL-i axtarır: {path_str}")
        for pattern, view_func in self.routes:
            print(f"[DEBUG] Yoxlanılır: {pattern.pattern}")
            match = pattern.match(path_str)
            if match:
                kwargs = match.groupdict()
                for key, value in kwargs.items():
                    if value.isdigit():
                        kwargs[key] = int(value)
                        
                print(f"[DEBUG] URL TAPIILDI! View: {view_func.__name__}")
                return view_func, kwargs
                
        print("[DEBUG] Heç bir URL uyğun gəlmədi, 404 qaytarılır!")
        return None, {}