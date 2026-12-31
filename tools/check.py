"""Looks for problems before an entry goes public. Run: python tools/check.py

It catches obvious slips only. It can't tell whether something is confidential,
so always read the entry yourself.
"""
import datetime
import os
import re
import sys

from journal import ENTRIES, ROOT, read

SECRETS = {
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "an access key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bAIza[\w-]{35}\b",
    "an access token": r"\b(?:gh[pousr]_\w{20,}|github_pat_\w{20,}|glpat-[\w-]{20,}|xox[abprs]-[\w-]{10,}|sk-[\w-]{20,})",
    "a login token": r"\beyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{10,}",
    "a password": r"(?i)\b(?:password|passwd|pwd|secret|api[_-]?key|token)\b[\"']?\s*[:=]\s*[\"']?(?!your|example|xxx|\*|<|\.\.\.)[^\s\"']{6,}",
    "a web address with a login in it": r"\b\w+://[^\s/:@]+:[^\s/@]+@",
    "an email address": r"\b[\w.+-]+@(?!example\.(?:com|org|net)\b)[\w-]+(?:\.[\w-]+)+\b",
    "a phone number": r"(?<![\w.])\+\d[\d ()-]{8,}\d\b",
}
CUES = ROOT / "privacy-cues.md"
IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
MAX_IMAGE = 1_000_000


def phrases():
    """The phrases listed under "Words and phrases" in privacy-cues.md."""
    if not CUES.is_file():
        return []
    section = CUES.read_text(encoding="utf-8").partition("## Words and phrases")[2].partition("\n## ")[0]
    return [line[2:].strip() for line in section.splitlines() if line[:2] == "- " and line[2:].strip()]


def main():
    problems, notes = [], []
    # Optional private list, kept as a GitHub secret. A match is never printed.
    blocked = [w.strip() for w in os.environ.get("BLOCKED_WORDS", "").split(",") if w.strip()]
    cues = phrases()
    tomorrow = datetime.date.today() + datetime.timedelta(days=1)
    for path in sorted(ENTRIES.rglob("*")):
        if path.is_dir() or path.name == ".gitkeep":
            continue
        name = path.relative_to(ROOT).as_posix()
        if path.parent == ENTRIES / "images" and path.suffix.lower() in IMAGES:
            if path.stat().st_size > MAX_IMAGE:
                problems.append(f"{name}: the image is over 1 MB. Make it smaller.")
            continue
        if path.parent != ENTRIES or path.suffix != ".md":
            problems.append(f"{name}: this kind of file doesn't belong here.")
            continue
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            for cue in cues:
                if re.search(rf"(?<!\w){re.escape(cue)}(?!\w)", line, re.I):
                    notes.append(f'{name}, line {number}: "{cue}" can be a sign of confidential information. Look again.')
            for what, pattern in SECRETS.items():
                if re.search(pattern, line):
                    problems.append(f"{name}, line {number}: this looks like {what}.")
        if any(re.search(rf"(?<!\w){re.escape(w)}(?!\w)", text + " " + name, re.I) for w in blocked):
            problems.append(f"{name}: it uses a word on your private blocked list.")
        try:
            entry = read(path)
        except ValueError as error:
            problems.append(f"{name}: {error}.")
            continue
        if entry["date"] > tomorrow:
            problems.append(f"{name}: the date is in the future.")
        for image in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", entry["body"]):
            if not (ENTRIES / image).is_file():
                problems.append(f"{name}: the image {image} is missing.")
        words = len(re.sub(r"```.*?```", "", entry["body"], flags=re.S).split())
        if words > 200 and not entry["pinned"]:
            notes.append(f"{name}: {words} words. Aim for 200 or fewer.")
    for note in notes:
        print("Note:", note)
    for problem in problems:
        print("Problem:", problem)
    print("Not ready to publish." if problems else "All entries passed the check.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
