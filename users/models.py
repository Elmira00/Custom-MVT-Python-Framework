from core.orm import Model
from core.fields import IntegerField, CharField

class User(Model):
    id = IntegerField(primary_key=True, auto_increment=True)
    username = CharField(max_length=150)
    email = CharField(max_length=150)

    class Meta:
        table_name = "users"