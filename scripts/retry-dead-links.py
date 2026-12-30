#!/usr/bin/env python3
"""Second pass of the link check: try again the links that markdown-link-check reported dead.

markdown-link-check retries only on status 429, so one slow answer or one 503 from an
outside site fails the whole run. This script reads its output, takes every link marked
with a cross, and fetches each one again several times with a pause in between. A link
counts as dead only if no attempt gives a status from the alive list in
.github/markdown-link-check.json. A link that is not a web address (a missing file, a
broken anchor) is dead without a retry.

The log must end with a line "FILES CHECKED: n", written by the workflow after the first
pass, since markdown-link-check in quiet mode prints nothing for a file without dead links.

Usage: retry-dead-links.py LOG [--attempts 4] [--pause 30] [--timeout 45]
Exit status 1 if any link is still dead, 2 if the first pass did not run.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".github" / "markdown-link-check.json"
DEAD = re.compile(r"\[✖\]\s+(\S+)\s+→\s+Status:\s+(\d+)")
AGENT = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
         "Chrome/124.0 Safari/537.36")


def dead_links(text):
    """The links reported dead, each once, in the order they first appear."""
    seen = {}
    for url, status in DEAD.findall(text):
        seen.setdefault(url, int(status))
    return seen


def fetch(url, timeout):
    """The final HTTP status of url after redirects, or 0 if there was no answer."""
    out = subprocess.run(
        ["curl", "-s", "-L", "-o", "/dev/null", "-m", str(timeout), "-A", AGENT,
         "-H", "Accept: text/html,*/*", "-w", "%{http_code}", url],
        capture_output=True, text=True)
    try:
        return int(out.stdout.strip() or 0)
    except ValueError:
        return 0


def still_dead(links, alive, attempts, pause, timeout, fetch=fetch, sleep=time.sleep):
    """The links that no attempt could reach, with the statuses seen."""
    dead = {}
    for url, first in links.items():
        if not url.startswith(("http://", "https://")):
            dead[url] = [first]
            continue
        seen = []
        for n in range(attempts):
            if n:
                sleep(pause)
            seen.append(fetch(url, timeout))
            if seen[-1] in alive:
                break
        else:
            dead[url] = seen
    return dead


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("log")
    p.add_argument("--attempts", type=int, default=4)
    p.add_argument("--pause", type=float, default=30)
    p.add_argument("--timeout", type=int, default=45)
    a = p.parse_args()
    text = pathlib.Path(a.log).read_text(encoding="utf-8", errors="replace")
    ran = re.search(r"^FILES CHECKED: (\d+)$", text, re.M)
    if not ran or int(ran.group(1)) == 0:
        print("The log has no line 'FILES CHECKED: n' with n above 0; the first pass did not run.")
        return 2
    alive = set(json.loads(CONFIG.read_text(encoding="utf-8"))["aliveStatusCodes"])
    links = dead_links(text)
    if not links:
        print("No link was reported dead.")
        return 0
    print(f"{len(links)} link(s) reported dead in the first pass; trying each again "
          f"up to {a.attempts} times.")
    dead = still_dead(links, alive, a.attempts, a.pause, a.timeout)
    for url in links:
        if url not in dead:
            print(f"  alive on retry: {url} (first pass: {links[url]})")
    for url, seen in dead.items():
        print(f"  DEAD: {url} (first pass: {links[url]}; retries: {seen})")
    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main())
