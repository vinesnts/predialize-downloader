import os
import re
import requests
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# =========================
# CONFIG
# =========================
BEARER_TOKEN = os.getenv("PREDIALIZE_BEARER_TOKEN")
COMPANY = os.getenv("COMPANY")
ENTERPRISE = os.getenv("ENTERPRISE")
REALTY = os.getenv("REALTY")

BASE_API_URL = (
    f"https://api.predialize.com.br/company/{COMPANY}/"
    f"enterprise/{ENTERPRISE}/"
    f"realty/{REALTY}/"
    "document"
)

OUTPUT_DIR = Path("downloads")
OUTPUT_DIR.mkdir(exist_ok=True)

HEADERS = {
    "Authorization": f"Bearer {BEARER_TOKEN}",
    "Accept": "application/json",
}

visited_folders = set()

# =========================
# HELPERS
# =========================

def sanitize_filename(name: str) -> str:
    return re.sub(r'[<>:"/\\|?*]', "_", name).strip()

def fetch_json(url: str):
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()

def download_file(url: str, output_path: Path):
    with requests.get(url, stream=True, timeout=60) as r:
        r.raise_for_status()
        with open(output_path, "wb") as f:
            for chunk in r.iter_content(8192):
                if chunk:
                    f.write(chunk)
    print(f"✔ Downloaded: {output_path}")

# =========================
# CORE LOGIC
# =========================

def process_folder(folder_id: str, current_path: Path):
    if folder_id in visited_folders:
        return

    visited_folders.add(folder_id)

    folder_url = f"{BASE_API_URL}/{folder_id}"
    folder_data = fetch_json(folder_url)

    # Download files if present
    for file in folder_data.get("files", []):
        filename = sanitize_filename(file["name"])
        ext = file.get("mimetype", "").split("/")[-1]
        file_path = current_path / f"{filename}.{ext}"

        if not file_path.exists():
            download_file(file["src"], file_path)

    # Fetch child folders explicitly
    children_url = f"{folder_url}/children"
    children = fetch_json(children_url)

    for child in children:
        child_id = child["_id"]
        child_title = sanitize_filename(child.get("title", child_id))
        child_path = current_path / child_title
        child_path.mkdir(exist_ok=True)

        process_folder(child_id, child_path)

# =========================
# ENTRY POINT
# =========================

def main():
    root_items = fetch_json(BASE_API_URL)

    for item in root_items:
        folder_id = item["_id"]
        title = sanitize_filename(item.get("title", folder_id))
        path = OUTPUT_DIR / title
        path.mkdir(exist_ok=True)

        process_folder(folder_id, path)

    print("✅ All files downloaded without loops.")

if __name__ == "__main__":
    main()