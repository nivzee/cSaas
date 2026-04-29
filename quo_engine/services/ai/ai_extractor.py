def extract(self, row):

    # 🔥 entity cần giữ structure
    entities = self.entity_extractor.extract(row)

    # 🔥 keyword vẫn dùng text
    text = self._to_text(row)
    keywords = self.keyword_extractor.extract(text)

    return {
        "entities": entities,
        "keywords": keywords
    }
