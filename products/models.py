from core.orm import Model
from core.fields import IntegerField, CharField, BooleanField

class Product(Model):
    id = IntegerField(primary_key=True, auto_increment=True)
    name = CharField(max_length=150)
    price = IntegerField()
    is_active = BooleanField(default=True)

    class Meta:
        table_name = "products"