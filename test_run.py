from quo_engine.core.xlsx_standardizer import XLSXStandardizer
from quo_engine.schema.schema_mapper import SchemaMapper
from quo_engine.ai.ai_extractor import AIExtractor
import json
import os

standardizer = XLSXStandardizer()
mapper = SchemaMapper()
extractor = AIExtractor()

folder = "test_files/"

for file in os.listdir(folder):

    if not file.endswith(".xlsx"):
        continue

    path = os.path.join(folder, file)

    print("\n======================")
    print("FILE:", file)

    # 1. Standardize
    std = standardizer.standardize(path)

    print("✔ standardized")

    # 2. Schema mapping
    mapped = mapper.map(std)

    print("✔ schema mapped")

    # 3. AI extraction (on mapped result)
    extracted = extractor.extract(mapped)

    print("✔ extracted")

    # 4. Save result
    with open(f"output_{file}.json", "w") as f:
        json.dump(extracted, f, indent=2)

    print("✔ saved output")
