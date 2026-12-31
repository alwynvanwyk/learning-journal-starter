"""Turns entries/ into a website in _site/. Run: python tools/build.py"""
import os
import shutil
from html import escape
from itertools import groupby

import markdown
from pygments.formatters import HtmlFormatter

from journal import ENTRIES, ROOT, entries, settings, slug

OUT = ROOT / "_site"
# header, link on light, link on dark
COLOURS = {
    "blue": ("#1746a2", "#1746a2", "#9dbcff"),
    "green": ("#0d5a43", "#0d5a43", "#7fd6b4"),
    "copper": ("#98401b", "#98401b", "#f3a981"),
    "plum": ("#7a2450", "#7a2450", "#f0a3c6"),
    "slate": ("#33414f", "#33414f", "#b3c6d8"),
}


def day(date):
    return f"{date.day} {date:%B %Y}"


def html(text):
    return markdown.markdown(
        text,
        extensions=["fenced_code", "codehilite", "tables", "sane_lists"],
        extension_configs={"codehilite": {"guess_lang": False}},
        output_format="html",
    )


def base_url(config):
    url = config.get("site", {}).get("url", "")
    if not url:
        owner, _, repo = os.environ.get("GITHUB_REPOSITORY", "").partition("/")
        if not repo:
            return ""
        url = f"https://{owner.lower()}.github.io/"
        if repo.lower() != f"{owner.lower()}.github.io":
            url += repo + "/"
    return url.rstrip("/") + "/"


def page(config, title, body, up="", home=False):
    name = escape(config["name"])
    links = "".join(
        f'<a href="{escape(url)}">{escape(label)}</a>' for label, url in config.get("links", {}).items()
    )
    if home:
        top = f'<h1>{name}</h1><p>{escape(config["intro"])}</p><nav>{links}<a href="feed.xml">Feed</a></nav>'
    else:
        top = f'<p class="home"><a href="{up}index.html">{name}</a></p>'
    footer = escape(config.get("site", {}).get("footer", ""))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(config["intro"])}">
<link rel="stylesheet" href="{up}style.css">
<link rel="alternate" type="application/atom+xml" title="{name}" href="{up}feed.xml">
</head>
<body>
<header{' class="big"' if home else ""}><div>{top}</div></header>
<main>{body}</main>
<footer><div>{footer}</div></footer>
</body>
</html>
"""


def topics(entry, up):
    return "".join(f'<a href="{up}topics/{slug(t)}.html">{escape(t)}</a>' for t in entry["topics"])


def article(entry, up="", linked=False):
    # Images are written as images/x.png, and are served from the top of the site.
    body = html(entry["body"]).replace('src="images/', f'src="{up}images/')
    title = escape(entry["title"])
    heading = (
        f'<h2><a href="{up}entries/{entry["slug"]}.html">{title}</a></h2>' if linked else f"<h1>{title}</h1>"
    )
    return (
        f'<article><p class="meta"><time datetime="{entry["date"]}">{day(entry["date"])}</time>'
        f"{topics(entry, up)}</p>{heading}{body}</article>"
    )


def rows(items, up=""):
    return "<ul class='rows'>" + "".join(
        f'<li><time datetime="{e["date"]}">{e["date"].day} {e["date"]:%b}</time>'
        f'<a href="{up}entries/{e["slug"]}.html">{escape(e["title"])}</a></li>'
        for e in items
    ) + "</ul>"


def by_month(items, up=""):
    return "".join(
        f"<h3>{month}</h3>{rows(list(group), up)}"
        for month, group in groupby(items, key=lambda e: f'{e["date"]:%B %Y}')
    )


def feed(config, items, url):
    updated = items[0]["date"] if items else "2026-01-01"
    out = "".join(
        f'<entry><title>{escape(e["title"])}</title><id>{url}entries/{e["slug"]}.html</id>'
        f'<link href="{url}entries/{e["slug"]}.html"/><updated>{e["date"]}T00:00:00Z</updated>'
        f'<content type="html">{escape(html(e["body"]).replace(chr(34) + "images/", chr(34) + url + "images/"))}</content></entry>'
        for e in items[:30]
    )
    return (
        f'<?xml version="1.0" encoding="utf-8"?><feed xmlns="http://www.w3.org/2005/Atom">'
        f'<title>{escape(config["name"])}</title><id>{url}</id><link href="{url}"/>'
        f'<author><name>{escape(config["name"])}</name></author><updated>{updated}T00:00:00Z</updated>{out}</feed>'
    )


def main():
    config, items = settings(), entries()
    shutil.rmtree(OUT, ignore_errors=True)
    for folder in ("entries", "topics"):
        (OUT / folder).mkdir(parents=True)
    shutil.copytree(ENTRIES / "images", OUT / "images", ignore=shutil.ignore_patterns(".gitkeep"))

    band, light, dark = COLOURS.get(config.get("colour"), COLOURS["blue"])
    style = (ROOT / "tools" / "style.css").read_text(encoding="utf-8")
    style = style.replace("BAND", band).replace("LINK_LIGHT", light).replace("LINK_DARK", dark)
    style += HtmlFormatter(style="github-dark").get_style_defs(".codehilite")
    (OUT / "style.css").write_text(style, encoding="utf-8")

    name, body = config["name"], ""
    pinned = [e for e in items if e["pinned"]]
    if pinned:
        body += f"<section><h2>Start here</h2>{rows(pinned)}</section>"
    if items:
        body += f"<section class='latest'>{article(items[0], linked=True)}</section>"
    if items[1:]:
        body += f"<section><h2>Earlier entries</h2>{by_month(items[1:])}</section>"
    grouped = {}
    for entry in items:
        for topic in entry["topics"]:
            grouped.setdefault(slug(topic), (topic, []))[1].append(entry)
    if len(grouped) > 1:
        body += "<section><h2>Topics</h2><p class='topics'>" + "".join(
            f'<a href="topics/{key}.html">{escape(label)} ({len(group)})</a>'
            for key, (label, group) in sorted(grouped.items())
        ) + "</p></section>"
    (OUT / "index.html").write_text(
        page(config, name, body or "<p>The first entry is on its way.</p>", home=True), encoding="utf-8"
    )
    for entry in items:
        (OUT / "entries" / f'{entry["slug"]}.html').write_text(
            page(config, f'{entry["title"]} · {name}', article(entry, "../"), "../"), encoding="utf-8"
        )
    for key, (label, group) in grouped.items():
        body = f"<h1>{escape(label)}</h1>{by_month(group, '../')}"
        (OUT / "topics" / f"{key}.html").write_text(
            page(config, f"{label} · {name}", body, "../"), encoding="utf-8"
        )
    (OUT / "feed.xml").write_text(feed(config, items, base_url(config)), encoding="utf-8")
    print(f"Built {len(items)} entries in _site/")


if __name__ == "__main__":
    main()
