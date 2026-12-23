# decisions-page

Claude can build a thing before you know what you want from it. So it asks you in the chat, you agree with whatever it recommends, and you find out what you wanted when you see what you got.

This is a skill for Claude that puts the finding out first. When the work reaches a choice like that, Claude builds you a page of up to seven questions, with the possible answers drawn as pictures. You click the ones you want and say what is wrong with them. Claude works from what you said.

I made it because of one thing I noticed about myself: asked a plain question in a chat, I take whatever the assistant recommends. Shown four pictured answers with the costs written out, I argue back, and the argument is the useful part.

[Install it](#install) or see what came out of it: [raccoons](#raccoons-in-an-alley), [a spaceship](#a-spaceship-that-says-why-it-exists) and [a whole run from start to finish](#a-full-run-a-news-page-for-the-morning).

## Open, explore, close

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="showcase/img/0-open-explore-close-still.jpg">
  <img src="showcase/img/0-open-explore-close.webp" alt="Many coloured threads of light open from one point, swirl and knot together while some go out, and the rest braid into one flower. The title under them changes with the stage. Open, divergence: What else could it be? Explore, emergence: What happens if these meet? Close, convergence: Which one do we build?">
</picture>

People who run workshops have worked this way for a long time. First the group opens up and collects ideas without judging them. Then it works with what turned up, combining ideas and finding out which ones cannot live together. Only then does it close and choose. The three kinds of thinking are called divergence, emergence and convergence. The book *Gamestorming* (2010) calls the stages opening, exploring and closing, and the drawing started from one in that book.

The middle is the hard part. Sam Kaner, who wrote a handbook for facilitators, calls it the groan zone: a group in it will accept almost anything to get out. A chat with an assistant offers you a way out at every message.

So the skill makes a different page for each stage.

- **An opening page** shows five to seven rough sketches and leaves room for yours. Claude gives no opinion.
- **An exploring page** puts two of your own answers side by side where they cannot both stand, and draws the ways out with what each one costs. Claude's opinion stays hidden until you have picked.
- **A closing page** proposes one design, argues against it, and lets you run it before you say yes.

Claude says which one it is making and why. When it is unsure between two, it takes the earlier one, because the common mistake is closing too soon.

## Raccoons in an alley

The app I cook with has a gang of raccoons in it. I had chosen to draw them as black shapes with lit eyes, and later I asked for something closer to the painted portraits in the game *Hades*. Claude could not tell how much of the first choice I was taking back, so it drew the cook four ways and asked.

![Four ways to draw a raccoon cook, with the black one picked, and a note under them: "Definitely eyes. Eyes. blinking out. From the darkness. Of the bistro alley."](showcase/img/6-raccoon-question.png)

I picked the black one, and the note under it says what I saw. This is what it turned into. [Open the alley and tap a raccoon](https://desiatod.github.io/decision-pages/showcase/raccoons/alley.html)

![Six raccoons in a dark alley, mostly eyes, until two of them step into the light](showcase/img/7-raccoon-alley.gif)

## A spaceship that says why it exists

I am also making a space opera simulator and builder, and part of it is a studio for designing ships. It showed every number a ship has. I had to hunt for what the ship was for, and found it in a corner.

![The studio before, with panels, sliders and labels around a ship](showcase/img/8-ship-before.jpg)

The page asked what the studio should say before anybody asks it anything. The note is dictated. (An older version of the skill made this page, and it still showed Claude's pick from the start.)

![Three pictured answers to "What does the view say before you ask anything?", with a dictated note under them](showcase/img/9-ship-question.jpg)

This is the studio now, with the box, the question box and the button for the tour.

![The studio after: the ship, a box that says what it is for, and a line to ask it questions](showcase/img/10-ship-after.jpg)

## A full run: a news page for the morning

I wanted a page to read each morning with what Anthropic and Google had shipped for Claude and Gemini. Claude had built a first version and I had used it for three minutes. What was it for? I had described what should be on it and never what it should do for me. A Claude that had only this skill took it from there, with three pages and seventeen questions in one afternoon.

You can open every page below in your browser and click around in it. Nothing you do there is sent to anyone.

**1. Opening.** I had asked for up and down votes on the stories. This question asks what a vote is allowed to do, and I had ten points to spread over six answers. [Open page one](https://desiatod.github.io/decision-pages/showcase/news/1-open.html)

![Six pictured answers to "What is a vote allowed to do?", with points on three of them](showcase/img/2-open-question.png)

**2. Exploring.** On page one I had picked news from the people who make the tools. In a note on the same page I said that what changed how I work was a stranger on a live stream. The page puts the two against each other and asks who gets to teach me. The box at the bottom, with Claude's pick beside the reader's, opens after you choose. [Open page two](https://desiatod.github.io/decision-pages/showcase/news/2-explore.html)

![Two of the reader's answers set against each other, four ways out, and the two picks compared](showcase/img/3-explore-question.png)

**3. Closing.** Everything I picked is now in one front page, with the argument against it printed underneath, and "Run it" opens the real thing. [Open page three](https://desiatod.github.io/decision-pages/showcase/news/3-close.html), or [the page its buttons run](https://desiatod.github.io/decision-pages/showcase/news/tryout.html)

![The proposed front page beside a version with half as much on it](showcase/img/4-close-question.png)

**What got built.** The front page from page three, with the changes I asked for there. The stories are from 21 December 2026 and Claude wrote them from the sources each one names. [Open the news page](https://desiatod.github.io/decision-pages/showcase/news/dashboard.html)

![The finished news page](showcase/img/5-dashboard.png)

## Install

**Claude Code.** Copy the folder `skill/decisions-page/` to `~/.claude/skills/decisions-page/` for all your projects, or to `.claude/skills/decisions-page/` inside one project.

**Claude apps (claude.ai, desktop).**

1. In Settings, under Capabilities, turn on "Code execution and file creation".
2. Download [`decisions-page.zip`](https://github.com/DesiatoD/decision-pages/raw/main/dist/decisions-page.zip).
3. Open Plugins in the sidebar, press Add, then "Upload plugin", and choose the file. If your sidebar says Customize instead, go to Customize, then Skills, press "+", "Create skill" and "Upload a skill".

These steps follow [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) as it read on 22 December 2026. Nobody has followed them from this file yet. On a Team or Enterprise plan, an owner can switch skills off.

## Use

Ask for it by name:

- "Decisions page on how the import should work."
- "Decisions page, find something in this project." Claude looks for a place where a choice was reversed, or where the plan and the thing built have drifted apart.

Claude tells you how many pages it expects the question to take, and builds the first. You open it, click, talk into the note boxes, and say you are done.

## What is on a page

The rest of this file is the manual.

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

**Memory, off until you switch it on.** A switch at the foot of a page lets what Claude remembers of you set how long the next page is, how many answers it shows and what kind of question it asks. It has no say in what the questions are about.

**A warning when two of your choices contradict each other.** The page asks how they fit, and counts neither question as answered until you say.

## The three kinds of page, in detail

| | Opening (divergence) | Exploring (emergence) | Closing (convergence) |
|---|---|---|---|
| For | adding ideas | resolving tensions: merging answers or cutting them | settling on what gets built |
| Answers shown | 5 to 7 rough sketches, plus slots for your own | 3 to 5 | one proposed design, 1 or 2 runners-up |
| How you choose | any of six ways: keep any number, rank, spread ten points, choose one or two, first-then | choose one, or keep any number | choose one, keep any number, or say what comes first and what follows |
| Claude's opinion | not given | hidden until you choose | given openly, with the best case against it |
| Tried so far | 3 pages | 9 pages | 3 pages |

An opening page also has a look picker: the project's own look, a quiet alternative or two, and one that is deliberately odd and takes its idea from the subject. Page one of the example has four.

On a closing page each proposal carries the case against it, and where the design can be made to run, a button that opens it. A design can also run inside the page itself.

## After you answer

- A note that combines two answers is your answer. The click beside it is not.
- A new idea in a note gets drawn on the next page, beside the thing it would replace. If it replaces nothing, Claude asks you how big it is, and it usually waits for a later version.
- What you cut goes on a list with the date and your words. Nothing gets built on it.
- At the end, each decision that needs building becomes a task in your project's tracker, carrying the decision, your words, what it deletes and what to build.

## Keeping your answers

A decisions page opened as a file or from a plain web address keeps your answers in your browser and has a button that copies them as text. Saving answers where Claude can read them, and dictation, work only when Claude makes the page inside claude.ai.

## What is in this repository

| Path | What it is |
|---|---|
| `skill/decisions-page/SKILL.md` | The instructions Claude follows (about 23 KB). |
| `skill/decisions-page/engine.html` | The page itself, as a template (about 73 KB). Claude copies it and fills in one region. |
| `dist/decisions-page.zip` | The two files packed as one, for upload. `decisions-page.skill` is the same file under another name. |
| `showcase/news/` | One whole run: three pages, the try-out page and the finished thing. |
| `showcase/raccoons/` | The alley the raccoon question turned into. |
| `showcase/img/` | The pictures in this file. |
| `DESIGN.md` | Each rule in the skill and the reason for it. |
| `tools/rebuild.py` | Puts a changed template under existing pages. |

## Limits, and what has not been tested

- On page two of the example every note box came back empty, and five of six choices matched Claude's opinion. The skill was redesigned after that, on three of its own pages, and those got notes. No page has yet been made with the comparison of picks, or with memory switched on, for a real decision.
- Nobody has tested whether a page does better than a chat message with the same discipline: choices with costs, and Claude's opinion held back.
- Exploring pages have the most use behind them. Three opening pages and three closing pages have been built.
- A Claude with nothing but the skill has run one whole project: three pages, reading the answers back each time, and the build at the end. That is the run in `showcase/news/`. It kept its forecast of three pages. Writing the decisions as tasks in a tracker has not been run that way.
- It has been tried on software with an interface: an app, a simulator, and the skill itself. It has not been tried on prose, contracts or research.
- Opening, exploring and closing is a running order from practice. I found no experiment that tests three stages against two, or against no order at all.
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

The figure of opening, exploring and closing follows the diagram in *Gamestorming* by Dave Gray, Sunni Brown and James Macanufo (2010). It is redrawn here. The name "groan zone" is from Sam Kaner's *Facilitator's Guide to Participatory Decision-Making*.
