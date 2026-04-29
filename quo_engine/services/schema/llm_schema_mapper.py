import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class LLMSchemaMapper:

    def map(self, raw_key: str):

        prompt = f"""
You are a data schema mapper.

Map this column name to one of these standard fields:

- product_name
- price
- quantity
- id

Column: "{raw_key}"

Return ONLY the field name.
"""

        try:
            res = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )

            answer = res.choices[0].message.content.strip().lower()

            allowed = {"product_name", "price", "quantity", "id"}

            if answer in allowed:
                return answer

        except Exception as e:
            print("LLM error:", e)

        return None
