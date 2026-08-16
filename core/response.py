class Response:
    def __init__(self, content="", status_code=200, content_type="text/html", headers=None):
        self.content = content
        self.status_code = status_code
        self.content_type = content_type
        self.headers = headers or {}