import math


class DataCleaner:

    def clean_value(self, v):

        if isinstance(v, float) and math.isnan(v):
            return None

        return v

    def clean_row(self, row: dict):

        return {
            k: self.clean_value(v)
            for k, v in row.items()
        }

    def clean(self, data: list):

        return [
            self.clean_row(row)
            for row in data
        ]
