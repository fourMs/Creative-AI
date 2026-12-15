---
title: Git
description: "Installing Git on Windows, macOS or Linux, the first commit, and the weekly routine of the course: commits as a sketchbook, messages, looking back and going back."
---

# Git

Git keeps the history of your work: every change you commit is kept, with the date and a message
saying what changed and why. In an arts school you keep a sketchbook; here the history of your
folder is the sketchbook. It keeps every version, the ones that failed too, with your reason for
each, and it is how you, the teachers and the others follow the process. Nobody grades the history
for tidiness. It is read for what you tried and why.

The first half of this page installs Git on Windows, macOS or Linux, connects it to the course
repository on github.uio.no, and ends with your first commit. It takes about twenty minutes. Do it in
week 0, before [Installing Python](setup-python.md), since that page starts from your copy of the
repository. The second half is the routine for the rest of the semester.

Git is open source and the same on every system. You do not need to learn its commands by heart:
Visual Studio Code has buttons for all of them, and an agent can run them for you.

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
message saying what and why, take in what the others pushed, and send yours. The routine below
says more.

## 5. Check

Run the setup check from [Installing Python](setup-python.md) once Python is in place; it also checks Git. Before
that, `git log --oneline -3` should show your commit at the top, and your folder should appear on
github.uio.no.

## The weekly routine

Every session, at the start and at the end:

    git pull --rebase                         # take in what the others pushed
    ... work ...
    git add students/<username>
    git commit -m "What changed, and why"
    git pull --rebase
    git push

In Visual Studio Code, the Source Control view (the branching icon on the left) does the same:
the list shows what you changed, the box takes the message, and Commit then Sync sends it. Commit
small and often: after each sketch that works, after each one you keep although it failed, and at the
end of every lab and every session at home.

## Commit messages

The message says what changed and why, in one sentence, so that someone reading the history a
month later understands the decision without opening the files.

| Says little | Says what happened |
| --- | --- |
| update | Week 2: order 3 turns the triptych into quotation, so I went back to order 2 |
| fix | Week 5: the pad was silent because the volume slider started at 0 |
| changes | Week 8: the symmetry score breeds single lines; kept as a failure for the crit |
| asdf | Week 10: three postures, but "reach" and "lean" overlap; more examples next time |

When an agent commits for you, it writes the message. Read it before you accept it, and change it if
it says what the code does but not why you wanted it.

## Looking back

- `git log --oneline` lists your commits, newest first. `git log --oneline -- students/<username>/week-02`
  lists those of one week.
- In Visual Studio Code, the Timeline at the bottom of the file list shows every committed version of
  the open file; click one to see what changed.
- On github.uio.no, open your folder and click "History" to see the same in the browser.
- `git show <commit>` shows what one commit changed. The commit is the short code at the start of
  each line of `git log --oneline`.

## Going back

Nothing committed is ever lost, so you can try things without fear.

- Undo changes you have not committed yet, in one file: `git restore <file>`. In Visual Studio Code,
  the curved arrow beside the file in Source Control. This throws the uncommitted changes away.
- Bring back a file as it was in an earlier commit, as a new step forward:
  `git restore --source <commit> <file>`, then commit with a message saying that you went back and
  why. The history keeps both the detour and the return, which is what a sketchbook is for.
- Keep two versions side by side: copy the file (`markov.js` and `markov-order3.js`) and commit
  both. Simpler than anything else Git offers, and easy to show in a crit.

The course does not use branches: everyone works on `main`, each in their own folder, so the history
stays one line that anyone can read.

## Working with others

- Read the other folders freely; that is why the repository is shared. Change them only when asked,
  for instance in a peer review, and then say whose folder in the message.
- Feedback goes in an issue on github.uio.no (Issues, New issue), naming the folder and the commit
  you looked at. An issue is kept with the repository and can be answered.
- A project group shares one folder, `students/group-<name>`, agreed with the teacher. Pull before
  you start and push when you stop, so that two people do not change the same file at the same time.

## What stays out

Keys and passwords, personal data about other people, camera frames or recordings of anyone, and
files over about 20 MB. The `.gitignore` files in the starters keep the usual cases out by
themselves: `.venv/`, camera captures, large media. If you commit something that should not be
there, tell the teacher at once rather than deleting it yourself: a deleted file stays in the
history, and removing it from there is a teacher's job.

## When it goes wrong

- "git is not recognised" on Windows: reopen PowerShell, or run the installer again and keep the
  command-line option.
- "Please tell me who you are": step 2 was skipped.
- "Permission denied" or "Repository not found" when you push: you are not yet added to the
  repository, or the sign-in used a different account. Tell the teacher your username.
- Pull stops with a conflict: two people changed the same lines. Run `git rebase --abort` to get
  back to where you were, and ask in the lab. In this course it almost always means a file outside
  your own folder was changed.
- Push is refused, "rejected, fetch first": someone pushed while you worked. Run `git pull --rebase`
  and push again.
- A file is too large to push: the course leaves out files over about 20 MB; move it out of the
  repository and link to it from your log.
- Visual Studio Code shows hundreds of changed files: you probably opened the wrong folder, or a
  `.venv` is not ignored. Do not commit; ask.
- You committed in the wrong place, but have not pushed: `git reset --soft HEAD~1` takes the last
  commit back and keeps your changes, ready to commit again.

Paste what the terminal printed when you ask for help, in the lab or in an issue in the repository.
