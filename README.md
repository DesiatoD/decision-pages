# decisions-page

A skill for Claude. When a piece of work reaches a choice that is hard to make in a chat, Claude builds you a page instead. The page has up to seven questions. Each question shows a few possible answers as pictures, with what each one gives you and what it costs. You click the ones you want and say or type what you think. Claude reads your notes first, then your clicks, and works from them.

![A question with four possible answers, each a picture of the page it would give](showcase/img/3-explore-question.png)

It exists because of one thing I noticed about myself: asked a plain question in a chat, I take whatever the assistant recommends. Shown four pictured answers with the costs written out, I argue back, and the argument is the useful part.

It has been tried on software with an interface (an app, a simulator, and the skill itself). It has not been tried on anything else yet.

## Try the example

`showcase/news/` holds one whole run, from the first question to the finished thing. Download the folder and open the files in a browser. Nothing needs installing.

The project is a personal news page: what Anthropic and Google shipped for Claude and Gemini, read each morning. A first version existed and its owner had used it for three minutes. A Claude that had only this skill then built three pages in an afternoon and asked seventeen questions in all.

| File | What it is |
|---|---|
| `1-open.html` | Widening. Six questions on what the page is for, with all six ways of choosing and four looks to try. |
| `2-explore.html` | Trading off. Six places where the answers to page one contradict each other. |
| `3-close.html` | Closing. Five proposed designs, each with the best case against it and a button that runs it. |
| `tryout.html` | The working page those buttons open, so each design could be used before it was chosen. |
| `dashboard.html` | What was built from the answers. |

![The finished news page](showcase/img/5-dashboard.png)

The answers on these copies are not filled in; choose your own. Where they mention Kore, that is another project of the owner's, whose look the news page borrowed. The stories in the last two files are a snapshot from 21 December 2026, written by Claude from the sources each one names, and nothing you do there is saved. The pages quote the owner's own words from the conversation. They ask what was asked at the time, on the current template. The two lines under each pick on page two were added afterwards.

Opened as a file, a decisions page keeps your answers in your browser and has a button that copies them as text. Saving answers where Claude can read them, and dictation, work only when Claude makes the page inside claude.ai.

## Install

**Claude Code.** Copy the folder `skill/decisions-page/` to `~/.claude/skills/decisions-page/` for all your projects, or to `.claude/skills/decisions-page/` inside one project.

**Claude apps (claude.ai, desktop).**

1. In Settings, under Capabilities, turn on "Code execution and file creation".
2. Download `dist/decisions-page.zip`.
3. Open Plugins in the sidebar, press Add, then "Upload plugin", and choose the file. If your sidebar says Customize instead, go to Customize, then Skills, press "+", "Create skill" and "Upload a skill".

These steps follow [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) as it read on 22 December 2026. Nobody has followed them from this file yet. On a Team or Enterprise plan, an owner can switch skills off.

## Use

Ask for it by name:

- "Decisions page on how the import should work."
- "Decisions page, find something in this project." Claude looks for a place where a choice was reversed, or where the plan and the thing built have drifted apart.

Claude tells you how many pages it expects the question to take, and builds the first. You open it, click, talk into the note boxes, and say you are done.

## What is on a page

**Two sentences, then the questions.** The top says what is being decided and nothing else. The rest is folded away until you want it.

**On a phone, one question at a time.** Back and Next move between them, and the last screen lists the questions you skipped. On a wider screen everything is on one page.

**What Claude took as given.** In the folds above the questions: your own words quoted back, what Claude checked that day, and the choices it made for you because it was confident, each with what it rests on. A box at the foot lets you overturn any of them.

![The top of a page](showcase/img/1-open-top.png)

The small figure at the top shows the whole run, opening, exploring, closing, with the part this page belongs to lit.

**Questions only you can answer.** Taste, purpose, how much risk you want. Facts get looked up instead of asked.

**A picture on every answer.** A mock-up of what you would see if you chose it: the screen, the document, the table, filled with real content from your project.

**Gives, costs, deletes.** "Deletes" names the existing thing or the earlier decision that goes away if you choose this answer.

**One open question under the pictures.** The pictures are there to get a note out of you. The note counts for more than the click.

**Claude's pick beside yours, hidden until you have chosen.** After you click, one button puts the two side by side, each with what holds it up and what could sink it. Under them Claude gives its odds and says where it may be wrong. Change your mind, and the page keeps a note of what you had picked first.

In the picture at the top of this file, that is the box at the bottom.

**Memory, off until you switch it on.** A switch at the foot of a page lets what Claude remembers of you set how long the next page is, how many answers it shows and what kind of question it asks. It has no say in what the questions are about.

**A warning when two of your choices contradict each other.** The page asks how they fit, and counts neither question as answered until you say.

## Three kinds of page

Work moves from widening, through trading off, to closing. Each gets its own kind of page, and Claude says which one it is opening and why.

| | Widening ("divergence") | Trading off ("emergence") | Closing ("convergence") |
|---|---|---|---|
| For | adding ideas | resolving tensions: merging answers or cutting them | settling on what gets built |
| Answers shown | 5 to 7 rough sketches, plus slots for your own | 3 to 5 | one proposed design, 1 or 2 runners-up |
| How you choose | any of six ways: keep any number, rank, spread ten points, choose one or two, first-then | choose one, or keep any number | choose one, keep any number, or say what comes first and what follows |
| Claude's opinion | not given | hidden until you choose | given openly, with the best case against it |
| Tried so far | 3 pages | 9 pages | 3 pages |

When Claude is unsure between two kinds, it takes the earlier one, because the common mistake is closing too soon.

A widening page also has a look picker: the project's own look, a quiet alternative or two, and one that is deliberately odd and takes its idea from the subject. Page one of the example has four.

![A widening question, answered by spreading ten points](showcase/img/2-open-question.png)

On a closing page each proposal carries the case against it, and where the design can be made to run, a button that opens it. A design can also run inside the page itself:

![A closing question with a proposal, the case against it and a Run it button](showcase/img/4-close-question.png)

## After you answer

- A note that combines two answers is your answer. The click beside it is not.
- A new idea in a note gets drawn on the next page, beside the thing it would replace. If it replaces nothing, Claude asks you how big it is, and it usually waits for a later version.
- What you cut goes on a list with the date and your words. Nothing gets built on it.
- At the end, each decision that needs building becomes a task in your project's tracker, carrying the decision, your words, what it deletes and what to build.

## What is in this repository

| Path | What it is |
|---|---|
| `skill/decisions-page/SKILL.md` | The instructions Claude follows (about 23 KB). |
| `skill/decisions-page/engine.html` | The page itself, as a template (about 73 KB). Claude copies it and fills in one region. |
| `dist/decisions-page.zip` | The two files packed as one, for upload. `decisions-page.skill` is the same file under another name. |
| `showcase/news/` | One whole run: three pages, the try-out page and the finished thing. |
| `showcase/img/` | Screenshots of them. |
| `DESIGN.md` | Each rule in the skill and the reason for it. |
| `tools/rebuild.py` | Puts a changed template under existing pages. |

## Limits, and what has not been tested

- On page two of the example every note box came back empty, and five of six choices matched Claude's opinion. The skill was redesigned after that, on three of its own pages, and those got notes. No page has yet been made with the comparison of picks, or with memory switched on, for a real decision.
- Nobody has tested whether a page does better than a chat message with the same discipline: choices with costs, and Claude's opinion held back.
- Trading-off pages have the most use behind them. Three widening pages and three closing pages have been built.
- A Claude with nothing but the skill has run one whole project: three pages, reading the answers back each time, and the build at the end. That is the run in `showcase/news/`. It kept its forecast of three pages. Writing the decisions as tasks in a tracker has not been run that way.
- It has not been tried on subjects without an interface: prose, contracts, research.
- The pictures are still. For a choice about motion, sound or timing, the instructions ask Claude for a separate small page to run. One has been built, for a choice between ways of asking.
- The page checks itself for some faults and reports them in the browser console, such as a picture that overflows its frame, text with too little contrast, or a contradiction warning that names an answer the page does not have. It cannot tell whether the questions are good.
- Three places in a page take raw HTML: a window, a drawing and the picture itself. The instructions tell Claude to escape anything it read from your project first. Nothing enforces that.
- The page loads its typefaces from Google Fonts, so opening it makes a request to Google. Without a connection it falls back to system fonts.

## Changing the skill

Edit `skill/decisions-page/SKILL.md` or `engine.html`, then rebuild the packed file from the `skill` folder:

```
cd skill && zip -r ../dist/decisions-page.zip decisions-page && cp ../dist/decisions-page.zip ../dist/decisions-page.skill
```

To put a changed template under existing pages:

```
python3 tools/rebuild.py showcase/news/*.html
```

Everything below the line `ENGINE: do not edit below this line` in `engine.html` is shared by every page. A page changes only the region above it. The three pages in `showcase/news/` are built from the same template and should be rebuilt when the template changes.

## Licence

MIT, in `LICENSE`. It covers the skill and the example pages. Screenshots and pictures from other companies' products and news pages, which appear inside the example, belong to their owners.

## Credit

The figure of opening, exploring and closing follows the diagram in *Gamestorming* by Dave Gray, Sunni Brown and James Macanufo (2010). It is redrawn here.
