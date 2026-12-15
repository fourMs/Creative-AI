---
title: Installing Python
description: "Installing Python 3.12 or newer and the course environment on Windows, macOS or Linux, with a check that says what to fix."
---

# Installing Python

The notebooks of the labs need Python 3.12 or newer on your own laptop, with the course environment
on top of it. This page takes you there on Windows, macOS and Linux. It takes about fifteen minutes,
most of it downloading. Do it in week 0, and bring the result of the last step to the first session;
we finish anything that did not work together.

Any Python from 3.12 to 3.15 works: the course packages exist ready-built for all of them, on
Windows, on both kinds of Mac and on Linux. If you already have Python, check its version first:
open a terminal (on Windows, PowerShell) and type `python3 --version`, or `python --version` on
Windows. If it says 3.12 or higher, skip to step 2.

## 1. Install Python

### Windows

1. Download the installer for the newest Python from <https://www.python.org/downloads/windows/>
   ("Windows installer (64-bit)"; on a laptop with an Arm processor, the ARM64 one).
2. Run it. On the first screen, tick "Add python.exe to PATH" at the bottom, then "Install Now".
   That one box is the most common cause of trouble: without it, the terminal cannot find Python.
3. Close and reopen PowerShell, and type `python --version`.

If typing `python` opens the Microsoft Store instead, Windows is offering its own shortcut: go to
Settings, Apps, Advanced app settings, App execution aliases, and turn off the two Python entries.
On Windows, write `python` wherever the course writes `python3`.

### macOS

1. Download the macOS installer for the newest Python from
   <https://www.python.org/downloads/macos/>. One installer serves both Intel and Apple silicon.
2. Run it, and at the end double-click "Install Certificates.command" in the folder that opens,
   so that Python can download over secure connections.
3. Open Terminal and type `python3 --version`.

A Mac may already have a `python3` from Apple's developer tools, often too old for the course. After
the installation above, `python3 --version` should show the new version; if it does not, close and
reopen Terminal.

### Linux

Most current distributions already have a new enough Python. On Ubuntu 24.04 or newer, and Debian
13 or newer, add the part that makes environments:

    sudo apt install python3-venv python3-pip

On Fedora, Python and venv come with the system. On an older distribution, use the uv route below.

### Another route on every system: uv

uv is an open-source tool that installs Python and makes environments in one step, without
administrator rights. It suits a laptop where the routes above fail, or where you cannot install
programs. Install it as <https://docs.astral.sh/uv/getting-started/installation/> shows, then, at
the top of the course repository:

    uv venv --python 3.13
    uv pip install -r labs/requirements.txt

That makes the same `.venv` as step 2, and everything after it is the same.

## 2. Make the course environment

Open a terminal at the top of your clone of the course repository (the folder with `labs/` and
`students/`). In Visual Studio Code: Terminal, New Terminal. Then:

    python3 -m venv .venv
    .venv/bin/pip install -r labs/requirements.txt

On Windows:

    python -m venv .venv
    .venv\Scripts\pip install -r labs\requirements.txt

Or, in Visual Studio Code with the Python extension: open the command palette, choose "Python:
Create Environment", then "Venv", your new Python, and tick `labs/requirements.txt`. It does the
same thing on every system. `labs/README.md` in the course repository explains what an environment is.

## 3. Check

    .venv/bin/python labs/check_setup.py              (macOS and Linux)
    .venv\Scripts\python labs\check_setup.py          (Windows)

Every line should say ok and the last one "Ready for the labs." Where a line says FIX, it says what
to do. Then open any week's `notebook.ipynb` in Visual Studio Code, choose `.venv` as the kernel at
the top right, and run the first cell.

## 4. Run Jupyter in the browser

The same notebooks also open in Jupyter's own interface, in the browser, without Visual Studio Code.
It is worth knowing both: Jupyter in the browser is what most tutorials, Colab and many research
groups use, and it shows plainly what a notebook is, a page of cells talking to a Python running
in a terminal. The course environment already has Jupyter. From the top of the course repository:

    .venv/bin/jupyter notebook                        (macOS and Linux)
    .venv\Scripts\jupyter notebook                    (Windows)

A browser tab opens with the files of the repository. Open a week's `notebook.ipynb` and run the
first cell. The terminal you started it from is the server: keep it open while you work, and stop
it with Ctrl+C when you are done. `jupyter lab` starts the larger interface with the same files.

## When it goes wrong

- "python is not recognised" on Windows: the PATH box in step 1 was not ticked. Run the installer
  again, choose "Modify", and tick "Add Python to environment variables"; or use uv.
- "No module named venv" on Linux: install `python3-venv` as above.
- pip says it cannot find a version of numpy or scipy: the Python is older than 3.12. Check with
  `python3 --version`, install a newer one, delete the `.venv` folder and make it again.
- Visual Studio Code does not offer `.venv` as a kernel: install its Python and Jupyter extensions,
  then reload the window (command palette, "Developer: Reload Window").
- Nothing works and the lab is tomorrow: run the week's notebook in Google Colab, as
  `labs/local-tools.md` in the course repository describes, and bring the laptop to the lab.

Paste what the terminal printed when you ask for help, in the lab or in an issue in this
repository; the exact message is what makes a problem quick to solve.
