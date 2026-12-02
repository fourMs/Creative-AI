---
title: Installing Git
description: "Installing Git on Windows, macOS or Linux, connecting it to the course repository and making a first commit."
---

# Installing Git

Git keeps the history of your work: every change you commit is kept, with the date and a message
saying what changed and why. In this course that history is your sketchbook, and it is how you, the
teachers and the others follow the process. This page installs Git on Windows, macOS or Linux,
connects it to the course repository on github.uio.no, and ends with your first commit. It takes
about twenty minutes. Do it in week 0, before [Installing Python](setup-python.md), since that page starts from your
copy of the repository.

Git is open source and the same on every system. You do not need to learn its commands by heart:
Visual Studio Code has buttons for all of them, and an agent can run them for you. The four commands
at the end are all the course uses.

## 1. Install Git

### Windows

1. Download the installer from <https://git-scm.com/download/win> ("64-bit Git for Windows Setup").
2. Run it. The defaults are right for the course, with one change: on the page "Choosing the
   default editor used by Git", choose Visual Studio Code. Leave "Git from the command line and
   also from 3rd-party software" chosen, and keep the Git Credential Manager, which remembers your
   sign-in.
3. Close and reopen PowerShell, and type `git --version`.

### macOS

Open Terminal and type `git --version`. If Git is missing, macOS offers to install Apple's command
line developer tools, which include it; accept, and wait for the download. Type `git --version`
again afterwards. If you use Homebrew, `brew install git` gives a newer version.

### Linux

Git is in every distribution: `sudo apt install git` on Ubuntu and Debian, `sudo dnf install git`
on Fedora.

## 2. Tell Git who you are

Every commit carries a name and an address. Use your own name and your UiO address, so that your
commits are recognised as yours. In a terminal, on any system:

    git config --global user.name "Your Name"
    git config --global user.email "your-username@uio.no"
    git config --global init.defaultBranch main

## 3. Sign in to github.uio.no and copy the repository

Log in once at <https://github.uio.no> through Feide, with your UiO username and password, and make
sure the teacher has added
you to the course repository. Then, in Visual Studio Code:

1. Open the command palette (Ctrl+Shift+P, or Cmd+Shift+P on a Mac) and choose "Git: Clone".
2. Paste `https://github.uio.no/IMV/creative-ai-2027v.git` and choose a folder on your laptop,
   for instance Documents. Keep it out of folders that a sync service copies (OneDrive, Dropbox,
   iCloud): sync and Git fight over the same files.
3. When Git asks you to sign in, a browser window usually opens through the Git Credential Manager,
   and you log in through Feide as on the web. If Git asks for a password in the terminal instead,
   your UiO password will not work, since github.uio.no signs you in through Feide: make a personal
   access token on github.uio.no (your picture, Settings, Developer settings, Personal access
   tokens, a classic token with the "repo" box ticked) and give it as the password. A token is a
   password: it goes into the sign-in box and never into a file.
4. Open the cloned folder when Visual Studio Code offers to.

The same in a terminal:

    git clone https://github.uio.no/IMV/creative-ai-2027v.git
    cd creative-ai-2027v

## 4. Make your folder and your first commit

Copy `students/_template` to `students/<your UiO username>` (in Visual Studio Code's file list, or
in a terminal with `cp -r students/_template students/<username>`; on Windows,
`Copy-Item -Recurse students\_template students\<username>`). Write two or three sentences about
yourself in its `README.md`. Then:

    git add students/<username>
    git commit -m "My folder, with a few lines about me"
    git pull --rebase
    git push

These four commands are the whole routine of the course: add what you changed, commit it with a
message saying what and why, take in what the others pushed, and send yours. In Visual Studio Code
the Source Control view (the branching icon on the left) does the same with a message box and the
Commit and Sync buttons.

## 5. Check

Run the setup check from [Installing Python](setup-python.md) once Python is in place; it also checks Git. Before
that, `git log --oneline -3` should show your commit at the top, and your folder should appear on
github.uio.no.

## When it goes wrong

- "git is not recognised" on Windows: reopen PowerShell, or run the installer again and keep the
  command-line option.
- "Permission denied" or "Repository not found" when you push: you are not yet added to the
  repository, or the sign-in used a different account. Tell the teacher your username.
- "Please tell me who you are": step 2 was skipped.
- `git pull --rebase` stops with "conflict": two people changed the same file. In this course that
  almost always means a file outside your own folder was changed. Run `git rebase --abort`, and ask
  in the lab before trying again.
- Push refused with "rejected, fetch first": someone pushed while you worked. Run `git pull --rebase`
  and push again.
- A file is too large to push: the course leaves out files over about 20 MB; move it out of the
  repository and link to it from your log.

Paste what the terminal printed when you ask for help, in the lab or in an issue in the repository.
