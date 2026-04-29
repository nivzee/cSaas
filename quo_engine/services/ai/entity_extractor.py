import re


class EntityExtractor:

    def extract(self, row: dict):

        entities = []

        for key, value in row.items():

            if value is None:
                continue

            # 🔥 normalize key
            key_norm = str(key).lower()

            # 🔥 1. NUMBER HANDLING
            if isinstance(value, (int, float)):
                entities.append(self._handle_number(key_norm, value))
                continue

            # 🔥 2. TEXT HANDLING
            text = str(value)

            entities += self._extract_email(text)
            entities += self._extract_url(text)
            entities += self._extract_phone(text)

        return [e for e in entities if e]

    # =========================
    # NUMBER LOGIC
    # =========================
    def _handle_number(self, key, value):

        # PRICE
        if "price" in key or value > 10000:
            return {"type": "price", "value": value}

        # QUANTITY
        if any(k in key for k in ["qty", "quantity", "packing", "unit"]):
            return {"type": "quantity", "value": value}

        # DEFAULT NUMBER
        return {"type": "number", "value": value}

    # =========================
    # TEXT LOGIC
    # =========================
    def _extract_email(self, text):

        pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
        return [{"type": "email", "value": m} for m in re.findall(pattern, text)]

    def _extract_url(self, text):

        pattern = r"https?://[^\s]+"
        return [{"type": "url", "value": m} for m in re.findall(pattern, text)]

    def _extract_phone(self, text):

        # 🔥 strict phone (VN)
        pattern = r"\b\d{9,11}\b"

        matches = re.findall(pattern, text)

        return [{"type": "phone", "value": m} for m in matches]
