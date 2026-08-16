from core.fields import Field
from core.cache import query_cache

class QuerySet:
    def __init__(self, model_class):
        self.model_class = model_class
        self.table_name = model_class._meta["table_name"]

    def all(self):
        cache_key = f"{self.table_name}:all"
        
        cached_data = query_cache.get(cache_key)
        if cached_data is not None:
            print(f"[CACHE HIT]  '{self.table_name}' məlumatları RAM-dan (keşdən) oxundu!")
            return cached_data

        print(f"[CACHE MISS]  '{self.table_name}' məlumatları birbaşa SQlite bazasından oxundu.")
        from core.database import db 
        query = f"SELECT * FROM {self.table_name}"
        cursor = db.execute(query)
        rows = cursor.fetchall()
        results = [self.model_class(**row) for row in rows]
        
        query_cache.set(cache_key, results)
        return results

    def create(self, **kwargs):
        from core.database import db  
        fields = list(kwargs.keys())
        values = list(kwargs.values())
        
        placeholders = ", ".join(["?" for _ in values])
        columns = ", ".join(fields)
        
        query = f"INSERT INTO {self.table_name} ({columns}) VALUES ({placeholders})"
        cursor = db.execute(query, tuple(values))
        
        instance = self.model_class(**kwargs)
        if cursor.lastrowid:
            setattr(instance, 'id', cursor.lastrowid)
            
        query_cache.invalidate(self.table_name)
        print(f"[CACHE INVALIDATE] Yeni məlumat əlavə olunduğu üçün '{self.table_name}' keşi təmizləndi.")
        
        return instance

    def get(self, **kwargs):
        from core.database import db  
        key = list(kwargs.keys())[0]
        value = kwargs[key]
        query = f"SELECT * FROM {self.table_name} WHERE {key} = ?"
        cursor = db.execute(query, (value,))
        row = cursor.fetchone()
        if row:
            return self.model_class(**row)
        return None

    def filter(self, **kwargs):
        from core.database import db 
        key = list(kwargs.keys())[0]
        value = kwargs[key]
        query = f"SELECT * FROM {self.table_name} WHERE {key} = ?"
        cursor = db.execute(query, (value,))
        rows = cursor.fetchall()
        return [self.model_class(**row) for row in rows]

    def delete(self, **kwargs):
        from core.database import db 
        key = list(kwargs.keys())[0]
        value = kwargs[key]
        query = f"DELETE FROM {self.table_name} WHERE {key} = ?"
        db.execute(query, (value,))
        
        query_cache.invalidate(self.table_name)
        print(f"[CACHE INVALIDATE] Məlumat silindiyi üçün '{self.table_name}' keşi təmizləndi.")


class ModelMetaclass(type):
    def __new__(mcs, name, bases, attrs):
        if name == "Model":
            return super().__new__(mcs, name, bases, attrs)

        fields = {}
        meta = attrs.pop("Meta", None)
        table_name = meta.table_name if meta and hasattr(meta, "table_name") else f"{name.lower()}s"

        for key, value in list(attrs.items()):
            if isinstance(value, Field):
                value.column_name = key
                fields[key] = value

        attrs["_fields"] = fields
        attrs["_meta"] = {"table_name": table_name}
        
        klass = super().__new__(mcs, name, bases, attrs)
        klass.objects = QuerySet(klass)
        return klass


class Model(metaclass=ModelMetaclass):
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def save(self):
        pass

    def delete(self):
        if hasattr(self, 'id'):
            self.__class__.objects.delete(id=self.id)