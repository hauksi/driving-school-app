#!/usr/bin/env python3
"""Download the road-sign pictures used by the web app.

Source: the official text of Regulation 250/2024 on island.is, where every
image is labelled "Merki <number>". The pictures are saved as
src/frontend/public/signs/<code>.jpg for each code in the sign catalogue and
each image_ref used by a question (both question files).

    python3 src/scripts/fetch_sign_images.py
"""
import csv
import html
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = "https://island.is/reglugerdir/nr/0250-2024"
OUT = ROOT / "src" / "frontend" / "public" / "signs"
IMG_URL = r'src="(https://files\.reglugerd\.is/files/0250-2024/[\w-]+\.(?:jpg|png))"'

# Catalogue codes whose picture should be a particular variant.
# 402: straight ahead; 723 has no plain "723" picture.
PREFERRED = {"402": "402.3", "723": "723.00"}


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "sign-fetch-script/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def official_images():
    """Return {label: url}, e.g. {"100.1": ..., "526 lóðrétt": ...}."""
    images = {}
    for tag in re.findall(r"<img [^>]*>", get(PAGE).decode("utf-8")):
        src = re.search(IMG_URL, tag)
        alt = re.search(r'alt="Merki ([^"]+)"', tag)
        if src and alt:
            images.setdefault(html.unescape(alt.group(1)).strip().rstrip("."), src.group(1))
    return images


def find(code, images):
    """The picture for a code, or for its first variant if it only has variants."""
    code = PREFERRED.get(code, code)
    for label in (code, f"{code}.1", f"{code}.11", f"{code}.a", f"{code}1",
                  f"{code} lóðrétt", f"{code} fyrra", f"{code} fyrri",
                  f"{code}.1 fyrra", f"{code} fyrsta", f"{code}.2", f"{code}.31"):
        if label in images:
            return images[label]
    return None


def wanted_codes():
    with open(ROOT / "data" / "icelandic_road_signs.csv", encoding="utf-8") as f:
        codes = {row["code"] for row in csv.DictReader(f)}
    with open(ROOT / "data" / "icelandic_driving_theory_test.json", encoding="utf-8") as f:
        codes |= {q["image_ref"] for q in json.load(f)["sample_questions"] if q.get("image_ref")}
    with open(ROOT / "data" / "questions_is.json", encoding="utf-8") as f:
        codes |= {q["image_ref"] for q in json.load(f)["spurningar"] if q.get("image_ref")}
    return sorted(codes)


def main():
    images = official_images()
    OUT.mkdir(parents=True, exist_ok=True)
    missing = []
    codes = wanted_codes()
    for code in codes:
        url = find(code, images)
        if not url:
            missing.append(code)
            continue
        data = get(url)
        if not data.startswith(b"\xff\xd8"):
            raise SystemExit(f"{url} is not a JPEG")
        (OUT / f"{code}.jpg").write_bytes(data)
    print(f"Saved {len(codes) - len(missing)} of {len(codes)} pictures to {OUT}")
    if missing:
        print("No picture found for:", ", ".join(missing))


if __name__ == "__main__":
    main()
