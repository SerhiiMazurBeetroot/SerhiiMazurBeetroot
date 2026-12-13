#!/usr/bin/env python3
"""Refresh the auto-updated blocks of the profile README from the GitHub API.

Rewrites what sits between each pair of markers it finds, e.g.
<!-- PS:START --> ... <!-- PS:END -->. Blocks a README doesn't have are skipped.

  RECENT-REPOS  repos pushed most recently                     (self-updating README)
  RELEASES      newest release of each repo, newest first      (self-updating README)
  PS            `docker ps` table of projects                  (Docker-themed README)
  PS-EMBEDDED   `docker ps --filter label=embedded` table      (Docker-themed README)
  LOGS          `docker logs`: latest pushes and releases      (Docker-themed README)

The `docker ps` table lists the projects in CONTAINERS below. The embedded table lists
every repo whose name starts with EMBEDDED_PREFIX, with the repo's language as IMAGE and its
GitHub description as WHAT IT DOES (or the name without the prefix, if it has none).
STATUS comes from the API: "Up" if the repo was pushed in the last UP_DAYS days (plus its
latest release), otherwise "Exited (0) <year of last push>".

Standard library only. Set GITHUB_TOKEN for a higher API rate limit (the workflow does).
Usage: python .github/scripts/update_readme.py [README file, default README.md]
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "SerhiiMazurBeetroot"
ROOT = Path(__file__).resolve().parents[2]
RECENT_COUNT = 5
RELEASE_COUNT = 5
LOG_COUNT = 6
UP_DAYS = 1000
SKIP_REPOS = {USER}  # the profile repo itself
TEMPLATE_PREFIX = "docker-env-template-"
EMBEDDED_PREFIX = "emb-"

# Hand-written columns of the docker ps table: (repo, image, what it does, group).
# A repo of None stands for all docker-env-template-* repos together.
# Embedded repos are not listed here: every emb-* repo is picked up on its own.
CONTAINERS = [
    ("docker-env", "bash, Next.js", "Local multi-site Docker environment, terminal menu + Web UI", "ps"),
    (None, "Dockerfile", "One per stack: WordPress, Bedrock, Laravel, Next.js, Directus …", "ps"),
    ("directus-gu-logs", "TypeScript", "Directus extension", "ps"),
    ("docker-directus", "bash", "Docker environment for Directus, Linux and macOS", "ps"),
    ("python-django-telegram", "Python", "Django + PostgreSQL app working with the Telegram API", "ps"),
    ("wp-migrate-theme", "PHP", "WordPress theme migration helper", "ps"),
    ("wp-migrate-gallery", "PHP", "Moves an existing gallery from an old WordPress site", "ps"),
    ("node-websocket-abiosgaming", "Node.js", "Relays the Abios esports push API to site visitors over WebSocket", "ps"),
]


def api(path):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme-updater"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def parse(iso):
    return datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def day(iso):
    d = parse(iso)
    return f"{d:%b} {d.day}, {d.year}"


class GitHub:
    """Fetches each thing once, however many blocks use it."""

    def __init__(self):
        self.repos = [
            r
            for r in api(f"/users/{USER}/repos?per_page=100&type=owner")
            if not r["fork"] and not r["archived"] and r["name"] not in SKIP_REPOS
        ]
        self.by_name = {r["name"]: r for r in self.repos}
        self._releases = {}

    def latest_release(self, name):
        if name not in self._releases:
            published = [
                rel
                for rel in api(f"/repos/{USER}/{name}/releases?per_page=10")
                if not rel["draft"] and not rel["prerelease"] and rel["published_at"]
            ]
            self._releases[name] = max(published, key=lambda rel: rel["published_at"]) if published else None
        return self._releases[name]

    def all_latest_releases(self):
        found = [(r["name"], self.latest_release(r["name"])) for r in self.repos]
        return sorted([(n, rel) for n, rel in found if rel], key=lambda x: x[1]["published_at"], reverse=True)


# --- self-updating README blocks -------------------------------------------


def recent_repos(gh):
    lines = []
    for r in sorted(gh.repos, key=lambda r: r["pushed_at"], reverse=True)[:RECENT_COUNT]:
        details = [x for x in (r["description"], r["language"]) if x]
        details.append(f"updated {day(r['pushed_at'])}")
        lines.append(f"- **[{r['name']}]({r['html_url']})**: {' · '.join(details)}")
    return lines


def latest_releases(gh):
    return [
        f"- **[{name} {rel['tag_name']}]({rel['html_url']})**: released {day(rel['published_at'])}"
        for name, rel in gh.all_latest_releases()[:RELEASE_COUNT]
    ] or ["- No releases yet"]


# --- Docker-themed README blocks --------------------------------------------


def status(pushed_at, release, now):
    if (now - parse(pushed_at)).days <= UP_DAYS:
        if not release:
            return "🟢 Up"
        tag = release["tag_name"]
        return f"🟢 Up · {'v' + tag if tag[:1].isdigit() else tag}"
    return f"⚪ Exited (0) {parse(pushed_at).year}"


def cell(text):
    """Keep a value from the API from breaking the markdown table."""
    return " ".join(str(text).replace("|", "\\|").split())


def embedded_rows(gh, now):
    rows = []
    for r in gh.repos:
        name = r["name"]
        if not name.startswith(EMBEDDED_PREFIX):
            continue
        fallback = name[len(EMBEDDED_PREFIX):].replace("_", " ").replace("-", " ").capitalize()
        what = cell(r["description"] or fallback)
        image = cell(r["language"] or "—")
        st = status(r["pushed_at"], gh.latest_release(name), now)
        rows.append((r["pushed_at"], f"[{name}]({r['html_url']})", image, st, what))
    return rows


def ps_table(gh, group, now):
    rows = embedded_rows(gh, now) if group == "embedded" else []
    for repo, image, what, g in CONTAINERS:
        if g != group:
            continue
        if repo is None:
            templates = [r for r in gh.repos if r["name"].startswith(TEMPLATE_PREFIX)]
            if not templates:
                continue
            pushed = max(r["pushed_at"] for r in templates)
            link = f"[docker-env templates](https://github.com/{USER}?tab=repositories&q={TEMPLATE_PREFIX.rstrip('-')})"
            rows.append((pushed, link, image, status(pushed, None, now), what))
        elif repo in gh.by_name:
            r = gh.by_name[repo]
            link = f"[{repo}]({r['html_url']})"
            rows.append((r["pushed_at"], link, image, status(r["pushed_at"], gh.latest_release(repo), now), what))
    # like docker ps -a: running containers first, then the most recently stopped
    rows.sort(key=lambda row: (not row[3].startswith("🟢"), -parse(row[0]).timestamp()))
    return [
        "| CONTAINER | IMAGE | STATUS | WHAT IT DOES |",
        "| --- | --- | --- | --- |",
    ] + [f"| {link} | {image} | {st} | {what} |" for _, link, image, st, what in rows]


def logs(gh):
    events = [(r["pushed_at"], "push   ", r["name"]) for r in gh.repos]
    events += [(rel["published_at"], "release", f"{name} {rel['tag_name']}") for name, rel in gh.all_latest_releases()]
    events.sort(reverse=True)
    lines = [f"serhii  | {parse(t):%Y-%m-%d %H:%M}  {kind}  {what}" for t, kind, what in events[:LOG_COUNT]]
    return ["```console", "$ docker logs serhii --tail " + str(LOG_COUNT)] + lines + ["```"]


BLOCKS = {
    "RECENT-REPOS": lambda gh, now: recent_repos(gh),
    "RELEASES": lambda gh, now: latest_releases(gh),
    "PS": lambda gh, now: ps_table(gh, "ps", now),
    "PS-EMBEDDED": lambda gh, now: ps_table(gh, "embedded", now),
    "LOGS": lambda gh, now: logs(gh),
}


def marker_re(name):
    return re.compile(rf"(<!-- {re.escape(name)}:START -->\n).*?(<!-- {re.escape(name)}:END -->)", re.S)


def main():
    readme = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "README.md")
    text = readme.read_text(encoding="utf-8")
    present = [name for name in BLOCKS if marker_re(name).search(text)]
    if not present:
        sys.exit(f"{readme.name} has none of the markers: " + ", ".join(f"<!-- {n}:START -->" for n in BLOCKS))

    gh, now = GitHub(), datetime.now(timezone.utc)
    for name in present:
        lines = BLOCKS[name](gh, now)
        text = marker_re(name).sub(lambda m, lines=lines: m.group(1) + "\n".join(lines) + "\n" + m.group(2), text)
    readme.write_text(text, encoding="utf-8")
    print(f"{readme.name}: refreshed {', '.join(present)}")


if __name__ == "__main__":
    main()
