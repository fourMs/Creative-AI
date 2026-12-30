#!/usr/bin/env python3
"""Check every TOC file: the closing parts of each chapter, cite keys, figure paths and links.

Usage: python scripts/check-chapters.py [--book book]
Exit 0 when clean; otherwise print `file: problem` lines and exit 1.
"""
import argparse, json, os, re, sys

# The closing parts of a weekly chapter, in order. The rest of a chapter is free.
ORDERED = [
    "## A critical look:",
    "```{admonition} Chapter summary",
    "```{admonition} Questions",
    ":::{seealso} Further reading",
    ":::{tip} Explore interactively",
]
# Tasks, assignments and the exam live in Canvas, not in the book.
COURSE_ONLY = ["## This week's lab", "### Explore (about", "### Reflect (about", "### Create (about"]
# From chapter 2 on, a chapter follows the setup of Sensing Sound and Music; chapter 1 is lighter and exempt.
COURSE_WORDS = ["practice log", "your log", "portfolio", "exposition"]
MIN_EXERCISES = 4
QUESTIONS = 5
SUMMARY_MAX_WORDS = 150
BLOCK_RE = r"```\{admonition\} %s\n(?::[a-z]+:[^\n]*\n)*(.*?)```"
SPOTLIGHT = ":::{admonition} Research spotlight"
CITE_RE = re.compile(r"\[@([^\]]+)\]")
FIG_RE = re.compile(r"(?:\{figure\}|\{image\}|\]\()\s*(figures/[^\s\)]+)")
LABEL_RE = re.compile(r"^\(([a-z0-9-]+)\)=\s*$", re.M)
LINK_RE = re.compile(r"\]\(([\w.-]+\.(?:ipynb|md))#([a-z0-9-]+)\)")
TITLE_RE = re.compile(r'^title:\s*"?(\d+)\.\s', re.M)

def text_of(path):
    if path.endswith(".ipynb"):
        nb = json.load(open(path, encoding="utf-8"))
        return "\n\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown")
    return open(path, encoding="utf-8").read()

def toc_files(book):
    files, in_toc = [], False
    for line in open(os.path.join(book, "myst.yml"), encoding="utf-8"):
        s = line.strip()
        if s.startswith("toc:"):
            in_toc = True; continue
        if in_toc:
            # nested entries (a "- title:" with "children:") are indented; the toc ends at the
            # next line that is not indented, such as "site:"
            if s.startswith("- file:"):
                files.append(s.split(":", 1)[1].strip())
            elif s and not line[:1].isspace() and not s.startswith("#"):
                in_toc = False
    return files

def bib_keys(book):
    return set(re.findall(r"^@\w+\{([^,]+),", open(os.path.join(book, "references.bib"), encoding="utf-8").read(), re.M))

def check(book):
    problems, keys = [], bib_keys(book)
    labels, links = {}, []
    for rel in toc_files(book):
        path = os.path.join(book, rel)
        if not os.path.exists(path):
            problems.append(f"{rel}: missing file"); continue
        text = text_of(path)
        for m in CITE_RE.finditer(text):
            for key in [k.strip().lstrip("@") for k in m.group(1).split(";")]:
                if key not in keys:
                    problems.append(f"{rel}: unknown cite key {key}")
        for m in FIG_RE.finditer(text):
            if not os.path.exists(os.path.join(book, m.group(1))):
                problems.append(f"{rel}: missing figure {m.group(1)}")
        for label in LABEL_RE.findall(text):
            if label in labels:
                problems.append(f"{rel}: label ({label})= is also in {labels[label]}; labels are book-wide")
            labels[label] = rel
        links.extend((rel, f, anchor) for f, anchor in LINK_RE.findall(text))
        for anchor in re.findall(r"\]\(#([a-z0-9-]+)\)", text):
            problems.append(f"{rel}: bare link (#{anchor}); write {rel}#{anchor}, the link check reads a bare anchor as dead")
        if not (title := TITLE_RE.search(text)):
            continue
        if int(title.group(1)) >= 2:
            n = text.count("```{exercise}")
            if n < MIN_EXERCISES:
                problems.append(f"{rel}: {n} exercise boxes, at least {MIN_EXERCISES}")
            for word in COURSE_WORDS:
                if word in text.lower():
                    problems.append(f"{rel}: course wording {word!r} belongs in Canvas, not in a chapter")
        pos = -1
        for marker in ORDERED:
            at = text.find(marker, pos + 1)
            if at == -1:
                problems.append(f"{rel}: missing or out of order marker {marker!r} (template order)")
            else:
                pos = at
        if SPOTLIGHT not in text:
            problems.append(f"{rel}: Research spotlight missing")
        for marker in COURSE_ONLY:
            if marker in text:
                problems.append(f"{rel}: course-only section {marker!r} belongs in Canvas, not in the book")
        m = re.search(BLOCK_RE % "Questions", text, re.S)
        if m:
            n = len(re.findall(r"^\d+\.\s", m.group(1), re.M))
            if n != QUESTIONS:
                problems.append(f"{rel}: {n} questions, expected {QUESTIONS}")
        m = re.search(BLOCK_RE % "Chapter summary", text, re.S)
        if m:
            n = len(m.group(1).split())
            if n > SUMMARY_MAX_WORDS:
                problems.append(f"{rel}: chapter summary is {n} words, at most {SUMMARY_MAX_WORDS}")
    for rel, f, anchor in links:
        if labels.get(anchor) != f:
            problems.append(f"{rel}: link to {f}#{anchor} does not match a label in that file")
    return problems

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--book", default="book")
    probs = check(ap.parse_args().book)
    for p in probs:
        print(p)
    print("OK: all TOC files pass" if not probs else f"{len(probs)} problem(s)")
    sys.exit(1 if probs else 0)
