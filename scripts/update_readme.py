#!/usr/bin/env python3
"""Refresh the auto-generated sections of README.md.

Sources:
- https://kenimoto.dev/ai/publications.md  (blog posts, canonical AI-readable feed)
- https://qiita.com/api/v2/users/kenimo49/items

Stdlib only. Sections are delimited by <!-- name starts --> / <!-- name ends -->.
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone, timedelta

README = "README.md"
UA = {"User-Agent": "kenimo49-profile-readme"}
N_ITEMS = 5


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as res:
        return res.read().decode("utf-8")


def md_escape(title):
    """Neutralize characters that could break link syntax or inject HTML."""
    title = " ".join(title.split())  # collapse newlines/whitespace
    for ch in "\\[]<>":
        title = title.replace(ch, "\\" + ch)
    return title


def blog_entries(heading):
    md = fetch("https://kenimoto.dev/ai/publications.md")
    blog = md.split("## Blog Articles", 1)[-1]
    m = re.search(rf"### {re.escape(heading)}\n(.*?)(?=\n###? )", blog, re.S)
    if not m:
        raise RuntimeError(f"Blog Articles / {heading} section not found in publications.md")
    entries = re.findall(r"- \[(.+?)\]\((\S+?)\) — (\d{4}-\d{2}-\d{2})", m.group(1))
    return [f"[{md_escape(t)}]({u}) — {d}" for t, u, d in entries[:N_ITEMS]]


def qiita_entries():
    data = json.loads(fetch("https://qiita.com/api/v2/users/kenimo49/items?per_page=5&page=1"))
    return [f"[{md_escape(a['title'])}]({a['url']}) — {a['created_at'][:10]}" for a in data[:N_ITEMS]]


def replace_section(text, name, lines):
    block = "\n\n".join(lines)
    pattern = re.compile(
        rf"(<!-- {name} starts -->).*?(<!-- {name} ends -->)", re.S
    )
    if not pattern.search(text):
        raise RuntimeError(f"markers for section '{name}' not found in README")
    # lambda replacement: feed text must never be interpreted as regex backreferences
    return pattern.sub(lambda m: f"{m.group(1)}\n{block}\n{m.group(2)}", text)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()

    text = replace_section(text, "blog", blog_entries("English"))
    text = replace_section(text, "blog-ja", blog_entries("Japanese (日本語)"))
    text = replace_section(text, "qiita", qiita_entries())

    jst_now = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d %H:%M JST")
    text = replace_section(text, "updated", [f"Last refreshed: {jst_now}"])

    with open(README, "w", encoding="utf-8") as f:
        f.write(text)
    print("README.md refreshed")


if __name__ == "__main__":
    sys.exit(main())
