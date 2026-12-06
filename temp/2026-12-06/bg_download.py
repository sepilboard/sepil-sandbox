import json
import base64
from pathlib import Path
from urllib.parse import urlparse
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT/"__not_upload" / "season5"
OUTPUT.mkdir(exist_ok=True)

har = json.loads(
    (ROOT /"__not_upload" /"season5.har").read_text(encoding="utf-8")
)

saved = set()

with ZipFile(ROOT /"__not_upload" /"season5.zip", "w") as z:
    for entry in har["log"]["entries"]:
        url = entry["request"]["url"]
        if "cdn.solved.ac/profile-bg/" not in url:
            continue

        content = entry["response"]["content"]

        if content.get("encoding") != "base64":
            print(f"No image data: {url}")
            continue

        filename = Path(urlparse(url).path).name

        if filename in saved:
            continue

        data = base64.b64decode(content["text"])

        (OUTPUT / filename).write_bytes(data)
        z.writestr(filename, data)

        saved.add(filename)
        print(f"Saved: {filename}")

print(f"Total: {len(saved)} images")
