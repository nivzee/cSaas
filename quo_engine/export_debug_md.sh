#!/bin/bash

OUTPUT="debug_export.md"

echo "# DEBUG EXPORT" > $OUTPUT
echo "" >> $OUTPUT
echo "Generated: $(date)" >> $OUTPUT
echo "" >> $OUTPUT

echo "## 📁 Project Structure" >> $OUTPUT
echo '```' >> $OUTPUT

tree -L 4 -I "venv|__pycache__|.git|build|dist|.idea|.gradle" >> $OUTPUT

echo '```' >> $OUTPUT
echo "" >> $OUTPUT

echo "## 📄 Key Files" >> $OUTPUT

FILES=(
  "main.py"
  "core/ai_extractor.py"
  "core/parser_excel.py"
  "core/schema_manager.py"
  "core/standardizer.py"
)

for file in "${FILES[@]}"; do
  if [ -f "$file" ]; then
    echo "" >> $OUTPUT
    echo "### 📌 $file" >> $OUTPUT
    echo '```python' >> $OUTPUT
    cat "$file" >> $OUTPUT
    echo '```' >> $OUTPUT
  fi
done

echo "" >> $OUTPUT
echo "## 📦 requirements.txt" >> $OUTPUT
echo '```' >> $OUTPUT
if [ -f "requirements.txt" ]; then
  cat requirements.txt >> $OUTPUT
fi
echo '```' >> $OUTPUT

echo "" >> $OUTPUT
echo "## 🐍 Python Version" >> $OUTPUT
echo '```' >> $OUTPUT
python3 --version >> $OUTPUT
echo '```' >> $OUTPUT

echo "" >> $OUTPUT
echo "## 📌 Installed Packages" >> $OUTPUT
echo '```' >> $OUTPUT
pip freeze >> $OUTPUT
echo '```' >> $OUTPUT

echo "" >> $OUTPUT
echo "---" >> $OUTPUT
echo "END DEBUG" >> $OUTPUT

echo "✅ Done → $OUTPUT"
