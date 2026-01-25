import os
import re
from typing import Tuple

import requests
from bs4 import BeautifulSoup
from slugify import slugify

DIR = "knowledge_base"
RAW_DIR = os.path.join(DIR, "raw")


def download(url: str) -> None:
    r = requests.get(url)
    r.raise_for_status()
    title, text = clean(r.text)
    fn = f"{slugify(title)}.txt"
    with open(os.path.join(RAW_DIR, fn), "w", encoding="utf-8") as out:
        out.write(text)
    print(f"[OK] Downloaded {fn} ")


def clean(content: str) -> Tuple[str, str]:
    soup = BeautifulSoup(content, "html.parser")
    content_div = soup.find("div", id="mw-content-text")
    text = content_div.get_text(separator="\n")
    text = re.sub(r"\n+", " ", text)
    text = re.sub(r"\[\d+\]", "", text)
    text = re.sub(r"\{\{[^}]+\}\}", "", text)
    text = text.strip()

    title = soup.find("h1", id="firstHeading").get_text()
    return title, text


def main():
    os.makedirs(RAW_DIR, exist_ok=True)

    urls_path = os.path.join("scripts", "urls.txt")
    
    print(urls_path)
    print(f"URLS: {urls_path} ")

    urls = []
    with open(urls_path, encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                urls.append(stripped)

    for url in urls:
        try:
            download(url)
        except Exception as e:
            print(f"[ERROR] {url}: {e}")
            continue


if __name__ == "__main__":
    main()