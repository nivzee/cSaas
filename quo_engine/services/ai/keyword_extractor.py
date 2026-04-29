# quo_engine/services/ai/keyword_extractor.py

import re
from collections import Counter


class KeywordExtractor:

    STOPWORDS = {
        "the", "and", "is", "in", "to", "a", "of", "for", "on",
        "with", "at", "by", "this", "that", "it", "from", "as",
        "an", "be", "are", "was", "were", "or", "but"
    }

    def extract(self, text, top_k: int = 10):

        if text is None:
            return []

        text = str(text).lower()

        # 1. remove punctuation
        text = re.sub(r"[^\w\s]", " ", text)

        # 2. tokenize
        words = text.split()

        # 3. filter stopwords + short words
        filtered = [
            w for w in words
            if w not in self.STOPWORDS and len(w) > 2
        ]

        # 4. frequency count
        freq = Counter(filtered)

        # 5. top keywords
        return [w for w, _ in freq.most_common(top_k)]
