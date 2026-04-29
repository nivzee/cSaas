# quo_engine/core/deduplicator.py

class Deduplicator:

    def deduplicate(self, rows):

        seen = set()
        result = []

        for item in rows:

            data = item[0]  # (data, meta)

            key = tuple(sorted(data.items()))

            if key in seen:
                continue

            seen.add(key)
            result.append(item)

        return result

    def _make_key(self, row: dict):

        # stable key from dict content
        if not isinstance(row, dict):
            return str(row)

        # sort keys to ensure consistency
        items = tuple(sorted(row.items()))

        return hash(items)
