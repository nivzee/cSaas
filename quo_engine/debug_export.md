# DEBUG EXPORT

Generated: Thứ ba, 28 Tháng 4 năm 2026 14:59:50 +07

## 📁 Project Structure
```
.
├── core
│   ├── ai_extractor.py
│   ├── normalizer.py
│   ├── parser_excel.py
│   ├── requirement.txt
│   ├── schema_manager.py
│   └── standardizer.py
├── data
├── debug_export.md
├── export_debug_md.sh
├── main.py
├── routes
└── utils

5 directories, 9 files
```

## 📄 Key Files

### 📌 main.py
```python
# main.py
from fastapi import FastAPI, UploadFile, File
import shutil

from core.parser_excel import parse_excel
from core.ai_extractor import extract_data
from core.schema_manager import load_template, save_template, update_template
from core.standardizer import standardize

app = FastAPI()

@app.post("/upload-quotation")
async def upload(file: UploadFile = File(...)):
    path = f"data/{file.filename}"
    
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    parsed = parse_excel(path)

    template = load_template()

    ai_result = extract_data(parsed["raw_text"], template)

    new_template = update_template(template or {}, ai_result)

    save_template(new_template)

    output_path = f"data/outputs/{file.filename}_standardized.xlsx"

    standardize(ai_result, new_template, output_path)

    return {"output": output_path}
```

### 📌 core/ai_extractor.py
```python
# core/ai_extractor.py
import requests
import os

API_KEY = os.getenv("OPENAI_API_KEY")

def extract_data(raw_text, template=None):
    prompt = f"""
You are a data extraction engine.

Extract structured data from this quotation.

Return JSON only.

Existing template:
{template}

Quotation:
{raw_text}
"""

    response = requests.post(
        "https://api.openai.com/v1/responses",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "gpt-5.3",
            "input": prompt
        }
    )

    return response.json()
```

### 📌 core/parser_excel.py
```python
# core/parser_excel.py
import pandas as pd

def parse_excel(file_path):
    df = pd.read_excel(file_path, header=None)

    return {
        "raw_text": df.to_string(),
        "dataframe": df
    }
```

### 📌 core/schema_manager.py
```python
# core/schema_manager.py
import json
import os

TEMPLATE_PATH = "data/templates/template.json"

def load_template():
    if not os.path.exists(TEMPLATE_PATH):
        return None
    with open(TEMPLATE_PATH) as f:
        return json.load(f)

def save_template(template):
    with open(TEMPLATE_PATH, "w") as f:
        json.dump(template, f, indent=2)

def update_template(old, new_data):
    if not old:
        return new_data

    for key in new_data:
        if key not in old:
            old[key] = new_data[key]

    return old
```

### 📌 core/standardizer.py
```python
# core/standardizer.py
import pandas as pd
from core.normalizer import normalize_item

def standardize(data, template, output_path):
    rows = []

    for item in data.get("items", []):
        norm = normalize_item(item)

        rows.append({
            "item_name": norm["name"],
            "qty": norm["qty"],
            "price": norm["price"]
        })

    df = pd.DataFrame(rows)
    df.to_excel(output_path, index=False)
```

## 📦 requirements.txt
```
```

## 🐍 Python Version
```
Python 3.12.3
```

## 📌 Installed Packages
```
attrs==23.2.0
Babel==2.10.3
bcc==0.29.1
bcrypt==3.2.2
blinker==1.7.0
Brlapi==0.8.5
certifi==2023.11.17
chardet==5.2.0
charset-normalizer==3.4.7
click==8.1.6
cloud-init==25.2
colorama==0.4.6
command-not-found==0.3
configobj==5.0.8
cryptography==41.0.7
cupshelpers==1.0
dbus-python==1.3.2
defer==1.0.6
distro==1.9.0
distro-info==1.7+build1
docker==5.0.3
docker-compose==1.29.2
dockerpty==0.4.1
docopt==0.6.2
duplicity==2.1.4
et_xmlfile==2.0.0
fasteners==0.18
httplib2==0.20.4
idna==3.6
importlib-metadata==4.12.0
Jinja2==3.1.2
jsonpatch==1.32
jsonpointer==2.0
jsonschema==4.10.3
language-selector==0.1
launchpadlib==1.11.0
lazr.restfulclient==0.14.6
lazr.uri==1.0.6
louis==3.29.0
Mako==1.3.2.dev0
markdown-it-py==3.0.0
MarkupSafe==2.1.5
mdurl==0.1.2
monotonic==1.6
more-itertools==10.2.0
netaddr==0.8.0
numpy==2.4.4
oauthlib==3.2.2
olefile==0.46
openpyxl==3.1.5
packaging==24.0
pandas==3.0.2
paramiko==2.12.0
pdfminer.six==20251230
pdfplumber==0.11.9
pexpect==4.9.0
pillow==10.2.0
psycopg2-binary==2.9.12
ptyprocess==0.7.0
pycairo==1.25.1
pycups==2.0.1
Pygments==2.17.2
PyGObject==3.48.2
PyJWT==2.7.0
PyNaCl==1.5.0
pyparsing==3.1.1
pypdfium2==5.7.1
pyrsistent==0.20.0
pyserial==3.5
python-apt==2.7.7+ubuntu5.1
python-dateutil==2.8.2
python-debian==0.1.49+ubuntu2
python-dotenv==1.0.1
pytz==2024.1
pyxdg==0.28
PyYAML==6.0.1
requests==2.31.0
rich==13.7.1
setuptools==68.1.2
six==1.16.0
systemd-python==235
texttable==1.6.7
ubuntu-drivers-common==0.0.0
ubuntu-pro-client==8001
ufw==0.36.2
unattended-upgrades==0.1
urllib3==2.0.7
usb-creator==0.3.16
wadllib==1.3.6
watchdog==6.0.0
websocket-client==1.7.0
wheel==0.42.0
xdg==5
xkit==0.0.0
zipp==1.0.0
```

---
END DEBUG
