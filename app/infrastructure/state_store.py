import hashlib
import json

class InMemoryStateStore:
    def __init__(self):
        self.store = {}

    def has_changed(self, key, payload):
        hashed = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()
        ).hexdigest()

        if self.store.get(key) == hashed:
            return False

        self.store[key] = hashed
        return True