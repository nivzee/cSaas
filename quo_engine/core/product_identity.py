# quo_engine/core/product_identity.py

import re


class ProductIdentity:

    def normalize_name(self, name: str):

        if not name:
            return ""

        name = name.lower()
        name = re.sub(r"[^a-z0-9\s]", " ", name)
        name = re.sub(r"\s+", " ", name).strip()

        return name

    def get_identity_key(self, row: dict):

        """
        Create stable identity key for deduplication across products
        """

        name = row.get("name") or row.get("product") or ""

        norm_name = self.normalize_name(name)

        # optional: add brand if exists
        brand = row.get("brand", "")
        brand = self.normalize_name(brand)

        return f"{brand}::{norm_name}" if brand else norm_name
