import re
from quo_engine.services.memory.schema_memory import SchemaMemory
from quo_engine.services.schema.llm_schema_mapper import LLMSchemaMapper


class SchemaMapper:

    def __init__(self, registry):
        self.registry = registry
        self.memory = SchemaMemory()
        self.llm = LLMSchemaMapper()
    # =========================
    # NORMALIZE TEXT
    # =========================
    def normalize(self, key: str):

        key = key.lower().strip()

        # remove special chars
        key = re.sub(r"[^a-z0-9\s]", " ", key)

        # collapse spaces
        key = re.sub(r"\s+", " ", key)

        return key

    # =========================
    # SCORING MATCH
    # =========================
    def score_match(self, key_norm, patterns):

        score = 0

        for p in patterns:
            if p in key_norm:
                score += 1

        return score

    # =========================
    # MAIN MAPPING
    # =========================
    def map_key(self, key: str):



        key_norm = self.normalize(key)

        if len(key_norm) < 3 and key_norm != "id":
            return {"field": key_norm, "confidence": 0.3, "source": "short_key"}

        if "unnamed" in key_norm:
            return None

        # 🔥 MEMORY (cao nhất)
        memory_hit = self.memory.get(key_norm)
        if memory_hit:
            return {
                "field": memory_hit,
                "confidence": 0.95,
                "source": "memory"
            }

        # 🔥 RULE
        if any(k in key_norm for k in ["name", "product", "article", "ten"]):
            self.memory.set(key_norm, "product_name")
            return {
                "field": "product_name",
                "confidence": 0.85,
                "source": "rule"
            }

        best_match = None
        best_score = 0

        for standard_key, patterns in self.registry.STANDARD_SCHEMA.items():
            score = self.score_match(key_norm, patterns)
            if score > best_score:
                best_score = score
                best_match = standard_key

        if best_score > 0:
            self.memory.set(key_norm, best_match)
            return {
                "field": best_match,
                "confidence": 0.7 + 0.1 * best_score,
                "source": "rule_score"
            }

        # 🔥 LLM
        llm_result = self.llm.map(key_norm)

        if llm_result:
            self.memory.set(key_norm, llm_result)
            return {
                "field": llm_result,
                "confidence": 0.75,
                "source": "llm"
            }

        # 🔥 fallback
        fallback = key_norm.replace(" ", "_")
        self.memory.set(key_norm, fallback)

        return {
            "field": fallback,
            "confidence": 0.4,
            "source": "fallback"
        }return fallback

    # =========================
    # ROW MAPPING
    # =========================
    def map_row(self, row: dict):

        mapped = {}
        mapped_meta = {}

        mapped[result["field"]] = v
        mapped_meta[result["field"]] = {
            "confidence": result["confidence"],
            "source": result["source"]
        }

        for k, v in row.items():

            new_key = self.map_key(k)

            if new_key is None:
                continue
            result = self.map_key(k)

            if result is None:
                continue

            mapped[result["field"]] = v


        return mapped
