import secrets
import html

class Security:
    @staticmethod
    def generate_csrf_token() -> str:
        """Unikal CSRF token yaradır."""
        return secrets.token_hex(32)

    @staticmethod
    def sanitize_input(data: str) -> str:
        """Zərərli HTML teqlərini zərərsizləşdirərək XSS hücumlarının qarşısını alır."""
        if not isinstance(data, str):
            return data
        return html.escape(data)