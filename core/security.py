import secrets
import html

class Security:
    @staticmethod
    def generate_csrf_token() -> str:
        return secrets.token_hex(32)

    @staticmethod
    def sanitize_input(data: str) -> str:
        if not isinstance(data, str):
            return data
        return html.escape(data)