"""Reads the settings and entries. Used by check.py and build.py."""
import datetime
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "entries"
NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")


def settings():
    return tomllib.loads((ROOT / "journal.toml").read_text(encoding="utf-8"))


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "topic"


def read(path):
    """Returns one entry as a dict. Raises ValueError with a plain explanation."""
    match = NAME.match(path.name)
    if not match:
        raise ValueError("the file name must look like 2027-01-11-short-title.md")
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    parts = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not parts:
        raise ValueError("it must start with a block between two --- lines")
    head = {}
    for line in parts[1].splitlines():
        if line.strip():
            key, colon, value = line.partition(":")
            if not colon:
                raise ValueError(f"this line needs a colon: {line}")
            head[key.strip().lower()] = value.strip().strip('"')
    if not head.get("title"):
        raise ValueError("it needs a title")
    if head.get("date") != match[1]:
        raise ValueError("the date inside must match the date in the file name")
    try:
        date = datetime.date.fromisoformat(match[1])
    except ValueError:
        raise ValueError(f"{match[1]} is not a real date") from None
    if not parts[2].strip():
        raise ValueError("it has no text")
    return {
        "title": head["title"],
        "date": date,
        "topics": [t.strip() for t in head.get("topics", "").split(",") if t.strip()],
        "pinned": head.get("pinned", "").lower() == "true",
        "sample": head.get("sample", "").lower() == "true",
        "body": parts[2].strip(),
        "slug": path.stem,
        "path": path,
    }


def entries():
    found = [read(p) for p in ENTRIES.glob("*.md")]
    return sorted(found, key=lambda e: e["slug"], reverse=True)
