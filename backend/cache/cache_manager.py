from cachetools import TTLCache
from config import Config

# Single in-memory TTL cache shared across the app.
# Swap this class for a Redis wrapper without changing callers.
_store = TTLCache(maxsize=256, ttl=Config.CACHE_TTL)


class CacheManager:
    def get(self, key: str):
        return _store.get(key)

    def set(self, key: str, value) -> None:
        _store[key] = value

    def delete(self, key: str) -> None:
        _store.pop(key, None)

    def clear(self) -> None:
        _store.clear()


cache_manager = CacheManager()
