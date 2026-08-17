class QueryCache:
    def __init__(self):
        self.cache = {}

    def get(self, key):
        return self.cache.get(key)

    def set(self, key, value):
        self.cache[key] = value

    def invalidate(self, table_name):
        keys_to_del = [k for k in self.cache if k.startswith(f"{table_name}:")]
        for k in keys_to_del:
            del self.cache[k]
        print(f"Cache cleared for {table_name}")

query_cache = QueryCache()