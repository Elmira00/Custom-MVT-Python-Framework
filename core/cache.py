
class QueryCache:
    def __init__(self):
        self._cache = {}

    def get(self, key):
        """Keşdə məlumat varsa qaytarır"""
        return self._cache.get(key)

    def set(self, key, value):
        """Məlumatı keşə yazır"""
        self._cache[key] = value

    def invalidate(self, table_name):
        """Həmin cədvəldə hər hansı dəyişiklik (create/delete) olarsa keşi təmizləyir"""
        keys_to_delete = [k for k in self._cache.keys() if k.startswith(f"{table_name}:")]
        for k in keys_to_delete:
            del self._cache[k]
        print(f"[CACHE] '{table_name}' cədvəli üçün keş təmizləndi.")

query_cache = QueryCache()