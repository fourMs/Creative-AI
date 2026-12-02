---
title: Working with Git
description: "The weekly Git routine of the course: commits as a sketchbook, messages, looking back and going back."
---

# Working with Git

[Installing Git](setup-git.md) gets Git onto your laptop and makes your first commit. This page is about using it
week after week. In an arts school you keep a sketchbook; here the history of your folder is the
sketchbook. It keeps every version, the ones that failed too, with your reason for each. Nobody grades
the history for tidiness. It is read for what you tried and why.

## The routine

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

## When the routine stops

- Pull stops with a conflict: two people changed the same lines. Run `git rebase --abort` to get
  back to where you were, and ask in the lab. In this course it almost always means a file outside
  your own folder was changed.
- Push is refused, "fetch first": someone pushed while you worked. Pull again, then push.
- Visual Studio Code shows hundreds of changed files: you probably opened the wrong folder, or a
  `.venv` is not ignored. Do not commit; ask.
- You committed in the wrong place, but have not pushed: `git reset --soft HEAD~1` takes the last
  commit back and keeps your changes, ready to commit again.

Paste what the terminal printed when you ask for help.
