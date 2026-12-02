---
title: The terminal and Markdown
description: "A first introduction to typing commands in a terminal and writing text in Markdown."
---

# The terminal and Markdown

Two things appear in every guide of this course and are rarely explained: typing commands into a
terminal, and writing text in Markdown. Many people in this course have used neither, whether they
come from law, medicine, theology, design or literature. Both take about ten minutes to learn well
enough, and an agent can help with either.

## The terminal

### What it is

A terminal is a window where you give the computer instructions by typing instead of clicking.
Everything you can do there you could often do with the mouse, but a typed command can be written
down, shared, and repeated exactly, which is why the guides use them. You cannot break your laptop by
typing the commands in these guides.

### Opening one

The easiest place is Visual Studio Code: open the course folder, then Terminal, New Terminal. The
terminal opens at the bottom, already in the right folder. Elsewhere: on Windows, PowerShell from the
Start menu; on macOS, Terminal from Applications, Utilities; on Linux, the terminal of your desktop.

### The few commands you need

| What you want | macOS and Linux | Windows (PowerShell) |
| --- | --- | --- |
| Where am I? | `pwd` | `pwd` |
| What is in this folder? | `ls` | `ls` or `dir` |
| Go into a folder | `cd labs` | `cd labs` |
| Go up one folder | `cd ..` | `cd ..` |
| Copy a folder | `cp -r a b` | `Copy-Item -Recurse a b` |

A command is a word, then a space, then what it acts on. Press Enter to run it. Four habits save
most of the trouble:

- Press Tab while typing a folder or file name, and the terminal finishes it for you. It also avoids
  typing mistakes in long names.
- A name with spaces needs quotation marks: `cd "My Documents"`.
- The up arrow brings back the last command, so you can run it again or change it.
- Ctrl+C stops a command that is running, for instance the local web server of the labs.

### When it prints an error

Errors are normal and they are information. Read the last lines first; they usually say what went
wrong ("not recognised", "No such file", "Permission denied"). To ask for help, select the text,
copy it, and paste it into the question, to a teacher, a fellow student or an agent. A screenshot
of an error is harder to help with than the text.

## Markdown

### What it is

Markdown is plain text with a few signs that mean "heading", "list" or "link". The practice log, the
prompt log and every README in this course are Markdown files (their names end in `.md`).
github.uio.no and Visual Studio Code show them formatted, and the plain text stays readable on its
own, opens in any program, and works well with Git, which can show exactly which words changed.

### The signs you need

```markdown
# A heading
## A smaller heading

A paragraph is just lines of text. Leave an empty line between paragraphs.

- a list item
- another item

1. a numbered step
2. the next step

*slanted* and **heavy** text, used sparingly

[the text of a link](https://www.uio.no/)

![a description of the picture, for people who cannot see it](week-02/triptych.png)

`a file name or a command`
```

A picture in Markdown is a link to an image file in your folder; the text in the square brackets is
read aloud by screen readers, so describe what the picture shows.

### Seeing it formatted

In Visual Studio Code, open a `.md` file and press Ctrl+Shift+V (Cmd+Shift+V on a Mac) for the
preview, or use the button with a magnifying glass at the top right to see text and preview side by
side. On github.uio.no every `.md` file is shown formatted.

### Writing your logs

Your `practice-log.md` grows by one dated section a week:

    ## Week 2, 28 January 2027

    Explore: ...
    Reflect: ...
    Create: ...

Commit it after each lab and each session at home, as [Working with Git](working-with-git.md) describes.
