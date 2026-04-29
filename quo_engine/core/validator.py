# quo_engine/core/validator.py

class Validator:

    def validate(self, data):

        # 1. check empty
        if data is None:
            return False, "Data is None"

        if not isinstance(data, list):
            return False, "Data must be list of records"

        if len(data) == 0:
            return False, "Empty dataset"

        # 2. check structure (basic)
        first_row = data[0]

        if not isinstance(first_row, dict):
            return False, "Each row must be dict"

        if len(first_row.keys()) == 0:
            return False, "Row has no columns"

        # 3. pass
        return True, None
