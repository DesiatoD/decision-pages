---
name: decisions-page
description: Turn a big fork into a page of questions with pictured paths, answered by picking and by voice, in one of three modes (divergence, emergence, convergence). Tried on software with an interface. Use when asked for a decisions page; offer it in one line when the person reverses a choice or nobody can say what the thing is for.
---

# Decisions page

A decisions page is for deep work with meaningful choices: backing up after a first attempt, surfacing the deeper questions, and examining a problem from first principles. The person answers at their own pace, by picking paths and by speaking or typing notes. It has been tried on forks in software with an interface. Other subjects are untried: when the person calls it on one, say so in the intro and carry on.

What makes the person think is a picture on every path, a stated cost where costs belong, and one open question under the paths. The notes they write are worth more than their picks. Read notes first, always.

The page engine is the file `engine.html` beside this file. Copy it with a file tool. Do not read it into the conversation in full and do not retype it.

## When it runs

- When the person calls it by name. A mode they name ("decisions page, convergence") wins. If they name no fork, look for places where a choice was reversed, where a written plan and the thing built have parted, or where two statements of purpose disagree. Take the one that blocks the most other work. Check the project's notes for forks that already had a page and pass over those. Say why you chose it, and name the forks you passed over in one line each, in a fold-out.
- Otherwise offer it in one line, and carry on if they decline, when either holds: they reverse an earlier choice or return to the same question a third time; or you cannot state what the thing is for, or your statement of it and theirs differ. Do not offer twice for the same fork.

## The three modes

Work moves through three phases, and a page serves one of them. Set `PAGE.mode`.

| | Divergence | Emergence | Convergence |
|---|---|---|---|
| For | scoping, brainstorming; ideas are good to add | merging and systematising; tensions are resolved, paths are merged or cut | whittling down to a deliverable |
| Paths | 5 to 7, plus the person's own | 3 to 5 | one proposed, 1 or 2 runners-up |
| Picking tools | all six | one, keep | one, keep, first-then |
| Costs, deletions | none | both | deletions, and the case against |
| Your view | not given | sealed lean | open proposal |
| Pictures | rough sketches | mock-ups | the final design |
| Out | a map of ideas | decisions and what is still in tension | the spec and the work items |

**Choosing the mode.** Read the state of the work and the person's last notes, then say in one line which mode you are opening and why, before you build. Nothing tried and no paths yet, or notes that keep adding things no question asked for: divergence. Picks that pull against each other, or a note that undoes an earlier premise: emergence. No collision you can name, and the person asking for final designs: convergence. The classic mistake is premature convergence. When unsure between two, take the earlier. On a first page there are no notes yet: what the person holds is then whatever the project records them as having decided or written.

**A run.** Divergence once, where it is needed. Emergence pages repeat while you can name a collision between things the person holds. Convergence once. Before the first page, give the person a forecast in one line: how many pages you expect in each mode, and why. Every page then carries a meter: `run` says which page of the forecast this is, and `kick` may say how many questions the run has asked so far. How many collisions you can still name goes in About this page. When the forecast is used up, go to convergence, or say what changed and give a new number. Answers that leave only small collisions are settled by building, with those collisions named in your reply, and not by another page. You call the end and the person can overrule. A convergence page ends the rounds unless its answers reopen something. If they do, say so plainly and go back.

**Memory is off** unless the person switches it on: by saying so ("decisions page, with memory"), with the switch at the foot of a page (`memory: true` in the saved answers), or in the project's notes. Record the setting where the project keeps notes, and switch it off the same ways. Off, a page rests on the project alone: its files, its record and what was said in this conversation. On, what you remember of the person, their saved preferences included, sets only the form of a page: how long the texts are, how many paths a question has, what kind of question stands over the box. It never sets what a question is about, and nothing remembered is quoted on the page. List what it set in `PAGE.memory`, in a few words each, and the foot of the page says so.

## 1. Find something tried

This step is for emergence and convergence. A divergence page needs nothing tried: it is how the first sketches get made, and it carries no costs.

Real decisions need context, and something tried and not only thought about: a prototype, a draft, a plan somebody followed, an attempt that failed. Find it in the project and read or use it before writing a question. For a thing already in use, how it has been used is the strongest evidence. State counts and dates without judging them.

The test for too little: you cannot write each path's cost from evidence, meaning something you read or measured in the project or found in a source you can cite. Then do both of these before the page, at the same time: build the smallest mock-up that can be wrong, and research how others have handled the same problem. Show both in fold-outs.

## 2. Write the premises

Fold-outs go above the questions.

- **What I took as given** (first page), or **How I read your answers** (every later page): the person's own words, quoted and dated, and what you take them to mean. Where the project holds only a record of what they decided, quote the record with its file and date and say it is a record. Where a note undoes an earlier premise, give that a line of its own. Where picks and notes disagree, say so.
- **What I checked.** Researched facts with sources, and counts read from the project that day. If you could not research, say so here.
- **What I decided for you.** Every choice you made because you would bet four to one or better, the choice of fork and mode included. Beside each call, say what it rests on: the person's words, a count, a file, or nothing, in which case call it a guess. The person overturns these in the box at the foot.

A first page opens with a sentence for the person to finish ("This thing is for..."), so their wording comes before yours.

## 3. Find the questions

Work from purpose downward: what the thing is for, then how it is driven, then what it looks like. A question reaches the page only if you would bet less than four to one on any path, and the person alone can answer it: taste, purpose, appetite for risk, what they will put up with. Facts get researched and go in the premises. Each question's `lead` says why you could not call it yourself.

At most seven questions a page. Seven is a ceiling. Order the page by purpose downward; within a part, collisions come before fresh questions.

## 4. Write each question

**Before you draft.** `intro[0]` is the top of the page, shown whole: two sentences, forty words at most, on what is being decided and what you need from the person. Later `intro` entries fold under "About this page", and that is where stand-ins and an untried format are named. Write no text that points above or below to another question: name its number. The person may read one question at a time. Where this file and the engine disagree, the engine is right.

Every question, in every mode, has a title, two or three sentences on why it is open, paths with pictures, and a note box. Put an open question over the box (`ask`) only where you have one worth answering, one or two to a page. It asks for something the person can make up or say now: finish a sentence, break the thing, correct a claim, write a prompt. It never asks them to remember. A collision without an `ask` of its own asks what must survive. Any other question without one offers openings such as "I would take this if", because notes tend to put a condition on the pick, correct a premise or add a requirement. `tips` gives two to four short reasons to tap after the pick.

**Pictures.** The picture is a mock-up of what the person would see or hold if they picked this path: the screen, the page of the document, the dialogue, the table with its rows, the diagram with its boxes named.

- Fill it with real names, dates and values from the project, read for this page. Say in the intro when they were read. Invented content, such as a line a character would speak, is a stand-in and the intro says so.
- Cover the text: can the person tell this path from its neighbours by the pictures alone? If two look alike, redraw them around what differs.
- Where something built exists, use a screenshot of it with an overlay showing what the path changes.
- **A try-out page, where the paths can be made to run.** On a convergence page, and earlier when it is cheap, build the paths as one working page on a copy of the person's data, so that nothing they do there reaches the real thing. Use screenshots of it as the pictures and put a link on each path with `run(url)` after the picture: `mock: shot(...) + run(url)`. On claude.ai, publish the try-out page first and pass its https address. For local files, pass a path beside the page, such as `tryout.html#half`. Say in the intro that it runs on a copy. A design the person has used gets better notes than one they have looked at.
- `del` names something that exists or was decided. Leave it out where a path deletes nothing. The page shows the Deletes line on a question only when at least one of its paths deletes something.
- Pick the form by what the path changes. A conversation: a phone screen with the exchange. A state of data: a window with rows and states. A document or file: a sheet with its lines. An architecture or a process: named boxes and what flows between them. A measure or a test: a chart with the real numbers. A place: a drawn scene. A caption card of words alone is not a picture.
- Where the real content would be something that is the person's to decide or to write, draw the form with blanks.
- If the built thing cannot be run where you are, draw it from its source and say so.
- Pictures are still, except where the choice is about feel (motion, sound, timing). The cards hold still pictures only. There, build the paths as one separate small page the person can run, hand it over together with the decisions page, and name it in that question's `lead`.

**Divergence question.** Five to seven rough sketches, each with what it gives. No cost, no deletion, no lean. The person keeps any number (`pick: 'keep'`), or uses another of the six tools where the question is which ideas matter most or what comes first, and has empty slots for paths of their own (`own: 2`), which you draw on the next page.

**Emergence question.** Start from collisions: two things the person has picked or said, quoted, that cannot both stand as they are (`collide: [a, b]`). The paths merge them, cut one, cut the other, or keep both at a stated price; offer the ones that are real, and other ways out where there are any. Set `looks: true` where the question is about looks. Put collisions first. A fork nobody has touched yet may follow as a fresh question with three to five paths. Each path says what it gives, what it costs, and what it deletes: the existing thing, the written rule, or the earlier answer that goes if it is picked, and whose it was. A path whose cost you cannot name is cut. The cost falls on the person, and never only on you. Give the path you lean to a cost as hard as its neighbours', check that every path can be done before you offer it, and drop any that nobody would take. Add a sealed lean: `lean: { pick, odds, why, wrong }`, with `pick` a path id, or a list of them where several can be kept, `odds` such as "Three to two", and one sentence each for what tips it and where you may be wrong. Give every path of that question two more lines, `holds` (the strongest reason for it) and `sinks` (what is most likely to make it fail). After the pick the person presses one button and sees their path and yours side by side with those two lines each. Write them at equal length and equal strength for every path, the ones you would not take included: an unanswered recommendation moves people off a pick they had reasons for. The page records what they had picked before they opened it (`first`). Nothing else on the card says which path you favour.

**Convergence question.** One final design tagged `Proposed`, with your reasons in the open (`why`) and, at equal weight, the best case against it (`against`), which every path on the page carries. Both stand open from the start. One or two runners-up drawn at the same size. Deletions stay. No sealed lean. An open proposal leads the person, so write the case against as if you wanted it to win. Where the design can be used, run it on the page: give the question `live: { title, css, draw(root, path, was, save) }`, which draws the path on show into `root` and saves what the person does there under `did`. Run it on a question that is open in the project, so that using it is also work. Ask for one action in it, two at most: the first one made asked for four and the person lost track of what they were choosing. Read `did` with the notes.

**Picking tools.** Each mode has its own, set with `pick` per question. Divergence rewards ideas and has all six: `keep` (any number; a path left unmarked is parked, and only one marked as cut is cut), `one`, `two` (a main and a second), `rank` (an order), `points` (ten to spread; scores one apart are a tie) and `then`. Vary them across a divergence page by what each question asks: which to keep, which matters most, what comes first. Emergence rewards exclusive choices: `one`, and `keep` for a list that can all be true. Convergence: `one`, `keep`, and `then` (what comes first and what follows), only where order is the question. The engine warns in the console when a question uses a tool its mode does not offer.

**Clashes.** Mark a pair of paths in different questions only where holding both is a contradiction, with one sentence on why. The page warns when both are picked and asks how they fit. Neither question counts as answered until the person says, or unpicks one.

**A tag** on the path the thing already takes ("As it stands", "Your pick of round two") reports. It is not a vote.

Write plainly. No praise words, no em dashes, no hedging. **The top of the page is two sentences, forty words at most**: what is being decided, and what you need from the person. The person skips anything longer. Set `run: { page: 2, of: 3 }` from the forecast; the page shows it under the figure. `kick` is the project's name, and may add the questions asked so far. Do not write how the page works, what the mode means (the figure shows it), that notes are read before picks, or that nothing is built while a round is open. A fold holds only what the person may want to check before answering: their words, your calls, what you tested. Keep each item to one sentence.

## 5. Build the page

The page draws the run at its top by itself: a small figure of opening, exploring and closing, with this page's phase lit, read from `PAGE.mode`. Do not draw the mode yourself or repeat the three names as a list. On a phone the engine shows one question at a time, with Back and Next in the bar at the foot and the figure on the first screen only.

Copy `engine.html` to a new file named after the page, `decisions/<key>.html` in the project or in your working folder. Never write over a file that exists; a project's own `index.html` least of all. (Where a publishing tool wants the page served as `index.html`, give it that name at publish time and leave the file's name alone.) Replace only the region from the `LOOKS` comment to the line `ENGINE: do not edit below this line`, plus three things in the head: the `<title>`, the search description (`<meta name="claude:search">`, two to four sentences, under 600 characters), and the fonts link if a look needs a face it does not load. Read that region and the picture-helper lines above it before you write: the sample `PAGE` shows the shape of every field, and each helper has its signature in a comment. Do it with a script, and check that everything below the engine line is byte-identical afterwards.

The sample `PAGE` in the engine is the reference for every field, and the comment on each helper for its arguments. An image in a fold is a `data:` URI too. Ids are short plain words: letters, digits and hyphens. `key` and `doc` are unique per page, and `doc` is always `collection/id`.

Picture helpers, each returning HTML for `mock`: `phone(head, lines, foot)` with lines as `[who, text, ''|'you'|'aside'|'card']`; `phones([head, lines, foot], ...)`; `win(title, inner)`; `list(items)` with rows `[name, state, ''|'ok'|'bad'|'dim']`; `svg(inner)` on a 400 by 230 canvas, coloured with the classes `f-ink f-ink3 f-card f-well f-pick f-cost f-gain f-none s-ink s-ink3 s-line s-pick s-cost s-gain dash` and `text.k` for small labels; `sheet(title, lines)` for a page of a document or a file; `grid(title, cols, rows)` for a table with columns; `shot(src, alt)` for an image, given as a data: URI so the page stays one file, with a `<div class="m">...</div>` after it to lay an overlay on top; `flow`, `rows`, `mini`. `list` is for inside `win` only. Helpers that take text escape it. Three places take raw markup and escape nothing: the `inner` of `win`, the `inner` of `svg`, and `mock` itself. Pass every string you read from the project, or from the person, through `esc()` before it goes into one of those. Write page-specific drawing helpers above `PAGE` when several paths share a scene, and vary only what differs. Limits: a phone holds four lines, the longest about 45 characters; a window holds eight list rows, nine sheet lines or six grid rows. A phone that is too full loses its last lines.

**Looks.** The first look in `LOOKS` is the project's own, taken from its styled pages or design tokens, or one that suits it where it has none. Emergence and convergence pages wear that look and show no picker, so give them one look. A divergence page shows the picker at the top with three or four looks: the project's first, one or two quiet alternatives, and one outlier. The outlier looks radically different and takes its idea from the subject of the page. It may set `body` (a font for running text) and `css` (styling of its own), so it can change type, borders and how a pick is marked. Its `css` may restyle a badge and must leave what the badge says alone on questions that rank or give points, where the badge carries the answer. In every look small text keeps a contrast of 4.5 to 1. The engine measures the pairs and warns in the console. Beside the picker is a button, "Make this the project's look". When the answers carry it (`adopt`), that look becomes the first look of every later page: record it where the project keeps notes. Changing the project's own styling to match is a work item you propose with the palette and typefaces listed, and you do it only when the person accepts the item.

**Where it lives.** If you can publish a private page that keeps data, do that. On claude.ai: read the artifact tools' guide, publish the file as a new artifact, read its declaration, then declare the capabilities `{"db": {}, "dictation": {}}`. Answers save as the person goes, in the document named by `PAGE.doc`, and you read them with the artifact database tool. If you cannot publish, give the person the file. It keeps answers in that browser, and Copy gives them text to paste back.

If you can run a browser, open the file once before handing it over, in each look: no errors, no console warning (the engine reports what it can measure; run `checkPictures()` to measure pictures that are out of sight), and each clash warning firing when its two paths are picked. If you cannot run a browser, check by reading (each clash names a question id and a path id that exist, each picture is inside the limits above) and tell the person the page was not opened, so they know to report anything that looks broken. Saving and dictation work only on the published page, so say that you did not check them. Hand it over in one or two lines: the link, the mode, how many questions. Say you made the page. Do not call it published: the page is private to the person, and "published" reads as public.

## 6. After the answers

- Picks and notes arrive in one saved document. When the picks are there and the note boxes are empty, take it that the person wrote no notes: say so in one line, unless they tell you otherwise. Ask yourself what was dull about the questions before you ask for more.
- Where `first` differs from the pick, your lean moved the person. Say so in the next page's premises, and hold that answer more loosely than the others.
- Read notes before picks, and every clash note. A note that combines paths is the answer; the pick beside it is not.
- **A new idea in a note.** Draw it on the next page so the person can react. On an emergence page it comes in as a collision, beside the thing it would replace. If it replaces nothing, ask the person to scope it, and expect to defer it to a later version.
- **The cutting-room floor.** What the person cuts is listed with the date and their words. Nothing is built on it. It returns only through a collision on a later page that names what it would replace.
- Do not build from a page that has an unexplained clash.

## 7. The close

After convergence, write the result as work items where the project keeps its work (an issue tracker, a task list). Each item carries the decision, the person's words quoted, what it deletes, and what to build. Decisions that need no building go in one closing item, together with the cutting-room floor and the list deferred to a later version. Where the project has no tracker, write the same items into one file at its top level. Where you are working outside the project, write a prompt for the assistant there that tells it to file the items, and give that prompt to the person.

End with one line on how the page count compared with the forecast.
