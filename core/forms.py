
from core.fields import Field
from core.security import Security

class ValidationError(Exception):
    pass

class BaseForm:
    def __init__(self, data=None):
        self.data = data or {}
        self.errors = {}
        self.cleaned_data = {}

    def is_valid(self):
        valid = True
        for name, field in self.fields.items():
            value = self.data.get(name)
            
            if value is None or value == "":
                if not getattr(field, "null", True):
                    self.errors[name] = "Bu sahə doldurulmalıdır."
                    valid = False
                continue

            if hasattr(field, "max_length") and len(str(value)) > field.max_length:
                self.errors[name] = f"Uzunluq {field.max_length}-dən çox ola bilməz."
                valid = False
                
            if isinstance(value, str):
                value = Security.sanitize_input(value)
                
            self.cleaned_data[name] = value
        return valid


class FormMetaclass(type):
    def __new__(mcs, name, bases, attrs):
        fields = {}
        for key, value in list(attrs.items()):
            if isinstance(value, Field):
                fields[key] = value
                attrs.pop(key) 
        attrs["fields"] = fields
        return super().__new__(mcs, name, bases, attrs)


class Form(BaseForm, metaclass=FormMetaclass):
    pass