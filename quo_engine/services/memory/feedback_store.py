import json
import os


class FeedbackStore:

    def __init__(self, path="quo_engine/data/feedback.json"):
        self.path = path
        self.data = self._load()

    def _load(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path, "r") as f:
            return json.load(f)

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.data, f, indent=2)

    def add(self, original_key, corrected_field):

        self.data.append({
            "original": original_key,
            "corrected": corrected_field
        })

        self.save()
