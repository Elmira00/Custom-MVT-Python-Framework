from typing import Any

class Field:
    def __init__(self, primary_key: bool = False, null: bool = True, unique: bool = False, default: Any = None):
        self.primary_key = primary_key
        self.null = null
        self.unique = unique
        self.default = default
        self.column_name = None  

    def get_sql_type(self) -> str:
        raise NotImplementedError


class CharField(Field):
    def __init__(self, max_length: int = 255, **kwargs):
        self.max_length = max_length
        super().__init__(**kwargs)

    def get_sql_type(self) -> str:
        return f"VARCHAR({self.max_length})"


class IntegerField(Field):
    def __init__(self, auto_increment: bool = False, **kwargs):
        self.auto_increment = auto_increment
        super().__init__(**kwargs)

    def get_sql_type(self) -> str:
        return "INTEGER"


class BooleanField(Field):
    def get_sql_type(self) -> str:
        return "INTEGER"


class DateTimeField(Field):
    def get_sql_type(self) -> str:
        return "DATETIME"