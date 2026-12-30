# TODO

## Added 2026-12-18, the book apart from the course

The sweep after Alexander's edits of the front page and chapter 1: labs, assignments and the exam
are out of the book (sources for Canvas in the course folder, `canvas/labs/` and
`canvas/from-book/`), chapters 2 to 10 are tightened to match chapter 1, every chapter has a short
summary and five questions, and the checker checks the closing parts only. The account is in the
course folder's `resources/log.md`; the open questions from each chapter are in its
`resources/todo.md`. Agent-edited and not read by ARJ.

- [ARJ] The heading "This week's strategy: …" is kept in all ten chapters, as in your chapter 1.
  [Keep, recommended; "The strategy: …" would read better for someone outside the course.]
- [ARJ] `exposition.md` and its outline are no longer in the book, and "How the course works"
  keeps pedagogy, a line on academic integrity and the reading list. The "Getting ready" pages
  still mention the portfolio and the course repository. [Leave them, recommended, since they are
  the setup pages for the course; or move them to Canvas as well.]
- [ARJ] Superseded by this round, to delete when read: below, "Read the two new fixed sections",
  "Length", the two items under "AI on non-creative tasks", "In the overview the signed author's
  note…", and the overview items on ECTS and the catalogue description.

## Added 2026-12-02, several authors

- [ARJ] The book no longer says "I": the author's note speaks of "our" use, names Alexander in the
  third person, and says Vincenzo Madaghiele and Jinyue Guo contribute from 2027; the signature is
  gone and the style check now fails on "I" anywhere outside quotation. [Add them to the authors in
  `myst.yml` and the overview's front matter now, or when they have contributed? Recommended: when
  their first chapter or section is merged, with "(ed.)" kept for Alexander.]

## Added 2026-12-02, Getting ready

- [ARJ] Seven public pages under "Getting ready" (accounts, laptop, terminal and Markdown, Git,
  Python, consent), moved here from the course repository so that students can read them before
  they are added. Two decisions taken as recommended, to confirm before pushing: media over 20 MB
  go in the student's Research Catalogue exposition (`getting-ready.md`); the github.uio.no
  sign-in in `git.md` (Feide through the Git Credential Manager, else a personal access token,
  since the UiO password does not work for Git with Feide) is still to be tried from Windows, macOS
  and Linux before January.

## Added 2026-12-02, classification

- [ARJ] The course is taught as if it were an arts school (Alexander, 2 December 2026). The
  course page (`course.ipynb`, "Studio labs and process over polish") says studio-style but not
  that. [Say it there in one sentence, and call the last round of each lab a crit, recommended;
  the lab starters in the course repository already use brief, sketch and crit.]

- [ARJ] Read the new paragraph on classifiers (nearest neighbours, decision trees, support vector
  machines, neural networks) after the figure in "From classifying to generating" in
  `language.ipynb`, the classifier row in the kinds-of-AI table in `introduction.ipynb`, and the
  sentence on classifiers in interactive machine learning in `body.ipynb`. It adds about 150 words
  to `language`, which was already over its target. [Keep it in chapter 3, recommended, since the
  boundary figure is there; or move it to chapter 10, where recognising a gesture is the use.]
- [ME] If kept: a classify mode in the example mapper app (label instead of sound), so the lab of
  week 10 can show a boundary as well as a mapping.

## Added 2026-12-18, towards Sensing Sound and Music

Chapters 2 to 10 now carry their depth in Dig deeper dropdowns (44 in the book) and have five
exercise boxes each, with sub-headings in place of bold run-in labels and "we" at the rate of the
Sensing book; chapter 1 is left as Alexander wrote it. Agent-edited and not read by ARJ. The points
to check while reading are in the course folder's `resources/todo.md`.

## Added 2026-11-29, the cutting round

The ten chapters were cut from 82,201 to 66,415 words (mean 6,642; the Sensing book's chapters
average 6,619) and the overview from 6,771 to 3,120, with pedagogy, assessment and the reading
list on a new page, `course.ipynb`. Every passage removed as a paragraph or more is kept, under
its heading, in `notes/cutting-2026-11-29/<file>-removed.md` (local, not tracked); the state
before is the tag `pre-cutting-round`. Not read by ARJ.

- [ARJ] Whole sections that went: in `introduction`, "Five layers" (the overview keeps it), "A
  taxonomy of generative models" and "What is not Creative AI"; in `code`, "Live coding", "A tiny
  AI-powered web tool", "Agents in time" and "Generating what the code arranges"; in `body`, "A
  note on quantum computing" and "Robots in performance, care and everyday life". Say which, if
  any, should come back.
- [ARJ] `language.ipynb` stopped at 7,044 words against a target of 6,800; the next cuts there
  would cost substance (the decisions log, "From classifying to generating").
- [ARJ] 21 citation keys are no longer cited anywhere (the entries stay in `references.bib`), and
  10 glossary entries went with their sections (kept in `notes/cutting-2026-11-29/glossary-removed.md`).
- [ARJ] In the overview the signed author's note now sits under "How to read this book", since
  the section it stood in moved to the new page.

## Added 2026-11-29, the grid rework

Every week now pairs one data type with one AI strategy, and authorship, ethics and cost run
through all ten chapters. The plan is `planning/2026-11-29-grid-rework.md` in the course folder;
the state before is the tag `pre-grid-rework`. The new text was drafted by agents and has not
been read by ARJ.

- [ARJ] Read the two new fixed sections in every chapter, "This week's strategy" and "Threads:
  authorship, ethics and cost", and the new chapter 6 on video. The strategy sections of weeks 1,
  6, 7, 9 and 10 are mostly new text.
- [ARJ] Length: `code.ipynb` is 12 400 words of prose and `introduction.ipynb` 10 500. The
  independent read suggests, as least costly to lose: in code, "Live coding", "A tiny AI-powered
  web tool" and "Agents in time"; in introduction, "Everyday work", "A taxonomy of generative
  models" and the innovation paragraph; in body, the quantum note and "Robots in performance,
  care and everyday life".
- [ARJ] MishMash is the Research spotlight of both `introduction.ipynb` and `images.ipynb`.
  Chapter 4 needs another project, ideally one that works with images.
- [ARJ] The Ethics thread of `code.ipynb` states as course policy that whoever starts an agent
  run answers for what it does. Confirm.
- [ARJ] No bundled app runs a hidden Markov model or an autoencoder; a figure carries each. A
  small app for either would complete the set.
- [ARJ] The overview: the learning outcomes box has eleven outcomes against four in the course
  description; "10 ECTS (suggested)"; the draft catalogue description; whether animation, named
  in the course description, gets a section in `video.ipynb`.

## Added 2026-11-27, AI on non-creative tasks

- [ARJ] `intro.ipynb`, author's note: the new paragraph on administration and leadership lists
  examples taken from the agent skills (reports, applications, meeting papers, NVA records,
  feedback on grant applications). Replace them with the examples you want to show, ideally one
  told in a sentence or two, since the chapter section points students to it.
- [ARJ] `introduction.ipynb`, "Everyday work" and the lab's at-home step: the routine-task entry is
  recommended, not assessed. Decide whether it should become a required practice-log entry or a
  portfolio item; that changes the assessment text in `intro.ipynb` and the Canvas material.

## Added 2026-11-07, from a doctoral thesis on social dynamics of musical interaction

- [ARJ] `introduction.ipynb`, "Being honest about your own use": Emily A. Wood's PhD thesis (McMaster, 2026) is a model of
  disclosing generative AI: a declaration that lists the tasks (analysis code, figure code, editing,
  literature search, a schematic, typesetting), names the tool, says the supervisor approved it, and
  names it again in the methods for one specific script. Quote it only once the thesis is public in
  McMaster's repository, after the defence on 20 November 2026; her answer to the defence question
  on AI may be better material.

## Added 2026-10-27, links saved from email

Six entries in `book/references.bib`; the list is `reference/links.md` in Dropbox. Two are used
(Magenta RealTime is on `tools.md` since 5 November 2026, and `Edwards2026Burnout` is cited in
`code.ipynb`); four are not yet read or cited.

- [ARJ] CoMo from ISMM, IRCAM (`ISMM_CoMo`): motion interaction with sound, for `body.ipynb`.
- [ARJ] Open Stage Control (`OpenStageControl`): control surfaces, for `tools.md` or the apps.
- [ARJ] Jonathan Woahn on whether KI will pay for content (`Woahn2026Content`): for
  the Labour section of `code.ipynb` or the copyright section of `images.ipynb`.
- [ARJ] Jill Walker Rettberg on Wikidata as a research tool (`Rettberg2024Wikidata`): the book
  already uses Wikidata; cite her post where it is introduced.
- [ARJ] History leads (`notes/genai-timeline-leads.tsv`, local only since `notes/` is not tracked; the spreadsheet is in the course folder in Dropbox): 91 dated works from 1940 to 2023 across
  poetry, visual art, games, film, dance and music; the book names 9 of them. The table was
  generated from web pages and has wrong years (Sketchpad, the Transformer, The Dark Knight), so
  every line needs a proper source before use. Strongest gaps: dance (Beaman 1964, Noll 1967,
  LifeForms 1986) and story generation (BRUTUS, MEXICA, RACTER).
- [ARJ] Try `qwen3:1.7b` in Ollama on an ordinary 8 GB laptop of each system (Windows, macOS, Ubuntu) before the course, and remove the teachers bracket on the laptop page; timings on one fast processor without a graphics card are in the course folder (`Undervisning/2027v/MUS2655-Creative AI/planning/level-1-models/`). The Codespaces quota from GitHub Education is also still unchecked (same page).
