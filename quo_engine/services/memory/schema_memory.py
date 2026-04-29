import json
import os


class SchemaMemory:

    def __init__(self, path="quo_engine/data/schema_memory.json"):
        self.path = path
        self.memory = self._load()

    def _load(self):
        if not os.path.exists(self.path):
            return {}
        with open(self.path, "r") as f:
            return json.load(f)

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.memory, f, indent=2)

    def get(self, key_norm):
        return self.memory.get(key_norm)

    def set(self, key_norm, mapped_key):
        self.memory[key_norm] = mapped_key
        self.save()
