#!/usr/bin/env python3
"""Fast, dependency-free static HTML quality audit for a local website."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[tuple[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.buttons: list[dict[str, str]] = []
        self.inputs: list[dict[str, str]] = []
        self.labels: list[dict[str, str]] = []
        self.lang = ""
        self.viewport = False
        self.title_text = False
        self._title_depth = 0
        self._stack: list[tuple[str, int | None]] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "meta" and a.get("name", "").lower() == "viewport":
            self.viewport = True
        if tag == "title":
            self._title_depth += 1
        if "id" in a:
            self.ids.append(a["id"])
        if tag in {"a", "area", "link"} and "href" in a:
            self.links.append((tag, a["href"]))
        if tag == "img":
            self.images.append(a)
        if tag == "button":
            self.buttons.append({"attrs": a, "text": ""})
        if tag in {"input", "select", "textarea"}:
            self.inputs.append(a)
        if tag == "label":
            self.labels.append(a)
        if tag not in VOID:
            self._stack.append((tag, len(self.buttons) - 1 if tag == "button" else None))

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._title_depth:
            self._title_depth -= 1
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag:
                self._stack = self._stack[:i]
                break

    def handle_data(self, data: str) -> None:
        if self._title_depth and data.strip():
            self.title_text = True
        if data.strip():
            for _, button_index in self._stack:
                if button_index is not None:
                    self.buttons[button_index]["text"] += " " + data.strip()


def has_name(attrs: dict[str, str], text: str = "") -> bool:
    return bool((text or "").strip() or attrs.get("aria-label") or attrs.get("aria-labelledby") or attrs.get("title"))


def audit(root: Path) -> dict:
    pages = sorted(root.rglob("*.html"))
    report = {"root": str(root), "pages": [], "summary": {"errors": 0, "warnings": 0, "passed": 0}}
    if not pages:
        report["summary"]["errors"] = 1
        report["pages"].append({"file": str(root), "errors": ["No HTML files found"], "warnings": []})
        return report

    for page in pages:
        parser = PageParser()
        errors: list[str] = []
        warnings: list[str] = []
        try:
            parser.feed(page.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"Unable to read/parse file: {exc}")
        else:
            duplicates = [key for key, count in Counter(parser.ids).items() if count > 1]
            if duplicates:
                errors.append("Duplicate IDs: " + ", ".join(duplicates))
            if not parser.lang:
                warnings.append("Missing html lang attribute")
            if not parser.viewport:
                errors.append("Missing responsive viewport meta")
            if not parser.title_text:
                warnings.append("Missing or empty document title")
            for img in parser.images:
                if "alt" not in img:
                    errors.append(f"Image missing alt attribute: {img.get('src', '[no src]')}")
                if img.get("src", "").lower().startswith("javascript:"):
                    errors.append("Unsafe javascript: image source")
            for button in parser.buttons:
                if not has_name(button["attrs"], button["text"]):
                    errors.append("Button has no accessible name")
            label_ids = {label.get("for") for label in parser.labels if label.get("for")}
            for field in parser.inputs:
                kind = field.get("type", "text").lower()
                if kind in {"hidden", "submit", "button", "reset", "image"}:
                    continue
                fid = field.get("id")
                if not (field.get("aria-label") or field.get("aria-labelledby") or (fid and fid in label_ids)):
                    warnings.append(f"Form control may lack label: {field.get('name') or fid or kind}")
            ids = set(parser.ids)
            for tag, href in parser.links:
                href = href.strip()
                if href in {"", "#"}:
                    warnings.append(f"Placeholder/empty link on <{tag}>")
                if href.lower().startswith("javascript:"):
                    errors.append("Unsafe javascript: URL in href")
                    continue
                parsed = urlparse(href)
                if parsed.scheme or href.startswith("//"):
                    continue
                if href.startswith("#"):
                    if href[1:] and href[1:] not in ids:
                        errors.append(f"Broken in-page anchor: {href}")
                    continue
                if not parsed.path:
                    continue
                target = (page.parent / parsed.path).resolve()
                if parsed.path.endswith("/"):
                    target = target / "index.html"
                if not target.exists():
                    warnings.append(f"Local link target not found: {href}")

        report["pages"].append({"file": str(page.relative_to(root)), "errors": errors, "warnings": warnings})
        report["summary"]["errors"] += len(errors)
        report["summary"]["warnings"] += len(warnings)
        if not errors and not warnings:
            report["summary"]["passed"] += 1
    return report


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("path", nargs="?", default=".", help="Project directory or HTML file")
    cli.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = cli.parse_args()
    target = Path(args.path).resolve()
    root = target.parent if target.is_file() else target
    report = audit(root)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Quality audit: {root}")
        for page in report["pages"]:
            status = "FAIL" if page["errors"] else ("WARN" if page["warnings"] else "PASS")
            print(f"[{status}] {page['file']}")
            for item in page["errors"]:
                print(f"  ERROR: {item}")
            for item in page["warnings"]:
                print(f"  WARN:  {item}")
        summary = report["summary"]
        print(f"\nPages clean: {summary['passed']} | Errors: {summary['errors']} | Warnings: {summary['warnings']}")
    sys.exit(1 if report["summary"]["errors"] else 0)


if __name__ == "__main__":
    main()
