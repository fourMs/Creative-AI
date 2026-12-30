---
title: Your laptop and software
description: "What the laptop needs for the course, what to install before which week, and what to do if the laptop cannot."
---

# Your laptop and software

Everything in the course runs on your own laptop, with Windows, macOS or Linux, and almost all of it
is free and open source. This page says what the laptop needs, what to install and when, and what to
do if your laptop cannot. Nobody needs a new or expensive machine; ask early if something here is a
problem, whether it is the hardware, the cost or a laptop that belongs to an employer.

## The laptop

- Any laptop from the last six or seven years with Windows 10 or 11, macOS 13 or newer, or a current
  Linux. 8 GB of memory is enough.
- About 5 GB of free space: 1 GB for the course environment and the models the weeks 3 and 9 pages
  download, and the rest for Blender and your own media.
- A current Chrome, Firefox or Edge. The pages of weeks 6 and 10 ask for the camera, which you allow
  when the browser asks; week 7 needs 3D graphics in the browser, which every current browser has.
- Headphones, for the sound weeks and for working in a shared room.
- A phone camera is useful in week 7 (3D capture) and for documenting your work, but not required.

If the laptop belongs to an employer and you cannot install programs, the routes in
[Installing Python](setup-python.md) without administrator rights (uv) cover Python, and the browser covers the rest.
A tablet or a Chromebook cannot run the notebooks: use GitHub Codespaces or Google Colab
(`labs/local-tools.md` in the course repository) for those, and borrow a laptop for the weeks with camera and sound if you can.

## What to install, and when

| Before | Program | Why | Where |
| --- | --- | --- | --- |
| week 1 | Git | keeps the history of your work | [Git](git.md) |
| week 1 | Visual Studio Code, with the Python and Jupyter extensions | the editor for everything | <https://code.visualstudio.com/> |
| week 1 | Python 3.12 or newer, and the course environment | the notebooks | [Installing Python](setup-python.md) |
| week 1 | Hermes or OpenCode, with your GPT UiO key | an agent that keeps your prompts at UiO | the course README |
| week 2, optional | Ollama, with one small model | a model that runs on your own laptop | below, and <https://ollama.com/> |
| week 5 | Audacity | recording, editing and mixing sound | <https://www.audacityteam.org/> |
| week 6 | Shotcut or Kdenlive | cutting video | <https://shotcut.org/>, <https://kdenlive.org/> |
| week 7 | Blender | placing and fixing a 3D asset | <https://www.blender.org/> |

All of these are open source and run on the three systems, except Visual Studio Code, which is free and
built on open-source code; VSCodium (<https://vscodium.com/>) is the fully open build, without
Copilot. Blender is a large download, so install it at home before week 7 and
not in the lab. Accounts the course asks for are in [Getting ready](getting-ready.md); tools that need other accounts are
optional.

## Three ways to reach a model

The course uses three ways of reaching a language model, and you will try all three. They differ
in where your prompts go, what they cost and what your laptop has to do.

| | Fully local | GPT UiO | GitHub Copilot |
| --- | --- | --- | --- |
| What | an open-weight model in Ollama, on your laptop | the models UiO runs, through an agent in the terminal (Hermes or OpenCode) | Copilot Pro in Visual Studio Code, free through GitHub Education |
| Where your prompts go | nowhere: they stay on the laptop | to UiO's servers | to GitHub and the companies whose models it uses |
| Cost to you | nothing, but your laptop does the work and uses its battery | nothing; UiO pays | nothing while you are a student |
| What it needs | 8 GB of memory and a few GB of disk for one small model | a GPT UiO key (the course README) | an approved GitHub Education application |
| What it is good for | seeing how a small model behaves, working offline, material that must not leave the laptop | the agent work in the labs | help inside the editor while you read and change code |
| Open? | code and weights open | the agent is open; the models are chosen by UiO | closed |

The local route shows what the other two hide: how large a model is, how fast it runs on your own
machine, and what it can and cannot do at that size. Install Ollama from <https://ollama.com/> and
pull one small model before week 2:

    ollama pull qwen3:1.7b

It is a 1.4 GB download, uses about 2 GB of memory when it runs, and its weights are open under the
Apache 2.0 licence. Try it with `ollama run qwen3:1.7b`. With 16 GB of memory or more, also try
`qwen3:4b` (2.5 GB), which is better and slower, and which by default writes out its reasoning
before it answers: a good thing to look at in itself. (Timed on a fast laptop processor
without a graphics card in December 2026; test how it runs on your own machine.) If your laptop cannot run it, use the other two routes: nothing
the course assesses depends on the local one.

## When the laptop is not enough: Codespaces and Colab

Two services run the course's tools on someone else's computer, and each has its own job.

- **GitHub Codespaces is the backup for everything.** It is Visual Studio Code in the browser, with
  the terminal and Copilot, on a virtual machine that builds the course environment by itself. Use it
  if your laptop fails in week 1, or if it is a Chromebook, a tablet or a laptop you cannot install
  on. Every personal account includes free hours each month, and a verified student account more: 120 and 180
  core-hours in December 2026, where an hour on the smallest machine, with 2 cores, counts as 2.
- **Google Colab is for borrowing power.** It runs a notebook in the browser with a free graphics
  card for a few hours, which helps in the weeks with image and sound models, where an ordinary
  laptop is slow. It needs a Google account and nothing installed.

Neither can reach github.uio.no, where the course repository lives: both work with repositories on
github.com, such as this textbook and your own copy of a starter. Work you hand in through the course
repository goes through your laptop. Both also send your files to Microsoft or Google: that is fine
for code and notebooks, but recordings of other people, which the consent rules cover from week 5,
stay on your own machine. And the fully local route above does not belong in the cloud: without a
laptop that can run it, you use the other two routes and lose nothing the course assesses.

## Accessibility

The programs differ in how well they work with screen readers, magnification and keyboard-only
use; Blender and video editors are the hardest. If something in a lab does not work with the way you use a computer, say so to a teacher in
the first week, or ask for adjustments through UiO's facilitation service; the labs can be adapted,
and other routes to the same piece are always possible.
