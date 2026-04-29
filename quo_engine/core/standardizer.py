# quo_engine/core/standardizer.py

from quo_engine.core.normalizer import Normalizer


class Standardizer:

    def __init__(self):
        self.normalizer = Normalizer()

    def standardize_row(self, row: dict):

        if not isinstance(row, dict):
            return row

        cleaned = {}

        for k, v in row.items():

            key = self.normalizer.normalize(k)
            value = self.normalizer.normalize(v)

            cleaned[key] = value

        return cleaned

    def standardize(self, data: list):

        return [
            self.standardize_row(row)
            for row in data
        ]
