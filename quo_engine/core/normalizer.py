# quo_engine/core/normalizer.py

import re


class Normalizer:

    def normalize(self, value):

        if value is None:
            return None

        if isinstance(value, str):
            return self._clean_text(value)

        return value

    def _clean_text(self, text: str):

        # 1. strip whitespace
        text = text.strip()

        # 2. normalize multiple spaces
        text = re.sub(r"\s+", " ", text)

        # 3. optional: lower-case (tuỳ use-case SaaS)
        text = text.lower()

        return text
