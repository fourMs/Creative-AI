# Contributing

This textbook is a living open-education project for [MUS2655 Creative AI](https://www.uio.no/studier/emner/hf/imv/MUS2655/index.html) at the University of Oslo, and students from every discipline are warmly invited to help improve it.

You do **not** need Git, Python, or a local build setup to suggest a fix.

## Quickest way: open an issue on GitHub (2 minutes)

1. Sign in at <https://github.com> and open the [Issues](https://github.com/fourMs/Creative-AI/issues) tab.
2. Click **New issue**.
3. Name the chapter or page (for example, `Chapter 4: Images and AI`) and paste the sentence or broken link you spotted, along with what you expected instead.

Spotting unclear jargon, broken links, missing non-arts examples, or confusing wording is just as valuable as writing code.

## Editing directly on github.com

1. Open the page you want to improve inside the `book/` folder on GitHub.
2. Click the pencil icon (**Edit this file**) at the top right. GitHub creates a personal copy (fork) automatically.
3. Make your change, write a one-sentence description of why it helps, and choose **Propose changes** to open a pull request.

## Working locally (optional)

If you want to preview the full site or run the automated checks locally:

```bash
pip install -r requirements.txt
python scripts/check-chapters.py
python scripts/book_metrics.py --check
python scripts/check-style.py
cd book && jupyter book start
```

If you used an AI assistant to help draft or edit a contribution, mention the tool and what you changed in your pull request description, following the transparency practice in the book.
