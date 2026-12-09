"""Validate the portfolio without external dependencies."""

from html.parser import HTMLParser
from pathlib import Path


class PortfolioParser(HTMLParser):
    structural_tags = {"html", "head", "title", "body", "header", "main", "section", "h1", "footer"}

    def __init__(self):
        super().__init__()
        self.counts = {}
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in self.structural_tags:
            self.counts[tag] = self.counts.get(tag, 0) + 1
        if tag == "html" and values.get("lang") != "vi":
            raise ValueError("The document must declare Vietnamese as its language.")
        if "id" in values:
            if values["id"] in self.ids:
                raise ValueError(f"Duplicate id: {values['id']}")
            self.ids.add(values["id"])
        if tag == "a" and not values.get("href"):
            raise ValueError("Found a link without a destination.")


file = Path(__file__).resolve().parent.parent / "index.html"
page = file.read_text(encoding="utf-8")
if not page.lower().lstrip().startswith("<!doctype html>"):
    raise SystemExit("Missing HTML doctype.")

parser = PortfolioParser()
parser.feed(page)
parser.close()

for tag in ("html", "head", "title", "body", "main", "h1", "footer"):
    if parser.counts.get(tag) != 1:
        raise SystemExit(f"Expected one <{tag}> element.")
if "release" not in parser.ids:
    raise SystemExit("Missing public release marker.")

print("Portfolio checks passed.")
