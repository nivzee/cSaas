from quo_engine.core.xlsx_loader import XLSXLoader
from quo_engine.core.validator import Validator
from quo_engine.core.deduplicator import Deduplicator
from quo_engine.core.data_cleaner import DataCleaner

from quo_engine.services.schema.schema_registry import SchemaRegistry
from quo_engine.services.schema.schema_mapper import SchemaMapper

from quo_engine.services.ai.ai_extractor import AIExtractor


class Orchestrator:

    def __init__(self):
        self.loader = XLSXLoader()
        self.cleaner = DataCleaner()
        self.validator = Validator()
        self.deduplicator = Deduplicator()
        self.ai = AIExtractor()
        self.schema_mapper = SchemaMapper(SchemaRegistry())

    def run(self, file_path: str):

        # =========================
        # 1. LOAD
        # =========================
        data = self.loader.load(file_path)

        # =========================
        # 2. CLEAN
        # =========================
        data = self.cleaner.clean(data)

        # =========================
        # 3. SCHEMA MAPPING + META
        # =========================
        mapped_rows = []
        meta_rows = []

        for row in data:

            mapped, meta = self.schema_mapper.map_row(row)

            if not mapped:
                continue

            mapped_rows.append(mapped)
            meta_rows.append(meta)

        data = mapped_rows

        # =========================
        # 4. DEDUPLICATE (DATA + META)
        # =========================
        combined = list(zip(data, meta_rows))

        deduped = self.deduplicator.deduplicate(combined)

        data = [x[0] for x in deduped]
        meta_rows = [x[1] for x in deduped]

        # =========================
        # 5. VALIDATE
        # =========================
        ok, err = self.validator.validate(data)
        if not ok:
            return {
                "status": "error",
                "message": err
            }

        # =========================
        # 6. AI ENRICHMENT
        # =========================
        enriched = [
            self.ai.extract(row)
            for row in data
        ]

        # =========================
        # 7. LOW CONFIDENCE DETECTION
        # =========================
        low_confidence_rows = []

        for meta in meta_rows:

            low_fields = [
                k for k, m in meta.items()
                if m["confidence"] < 0.7
            ]

            low_confidence_rows.append(low_fields)

        # =========================
        # 8. RESPONSE
        # =========================
        return {
            "status": "ok",
            "rows": len(data),

            "sample": data[:3],
            "ai_sample": enriched[:3],

            "meta_sample": meta_rows[:3],
            "low_confidence_sample": low_confidence_rows[:3]
        }
