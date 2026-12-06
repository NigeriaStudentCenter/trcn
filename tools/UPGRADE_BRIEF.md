# Upgrade brief: "Start here" beginner layer for every module

The course owner's instruction: assume learners do **not** already know how to do any task the module asks of them. For every task, teach **what it is, why it matters, how to do it step by step, a finished example**, and **how to produce it on paper, in Word or in Excel**, with an animated walkthrough. Apply this across every module.

The gold-standard example is Leadership module L1.2:
`/home/claude/trcn/content/raw-leadership/ld1-m02.md`, section `### 3.0 Start here: the basics, step by step`.
Read it fully before writing. Match its depth, tone and structure.

## What to write for each module

Insert ONE new subsection immediately after the line `## 3. Learning content` and before the module's existing `### 3.1 …`:

```
### 3.0 Start here: the basics, step by step

(one short intro paragraph, as in L1.2)

#### A. <first practical task, in plain words>
...
#### B. <next task>
...
```

Cover **every practical task in the module's Activities table (section 5)**, all stages, grouping closely related activities into one guide. Usually 3–6 guides (A, B, C…) per module. Beginner and Proficient tasks get the fullest treatment; Mentor and Distinguished tasks can be shorter, but still need what/why/how and an example.

Each guide (A, B, C…) contains, in this order:
1. **What it is.** A plain-language definition. Explain any jargon in the module title or outcome (e.g. "differentiation", "variation analysis", "SWOT", "IEP", "CPD log").
2. **Words to know** table (Word | Plain meaning | School example), when the task has 2+ technical terms.
3. **Why it matters** (in Nigerian schools, for learners, and for the teacher or leader).
4. **How to do it: N steps.** A numbered list, concrete enough for someone who has never done it.
5. **A finished example**, set in a named Nigerian state, school type and class. Use a filled-in table where the output is a table.
6. **How to record or produce it.** Say which tool fits: Word for things people read or fill in (letters, posters, forms, plans, reports, lesson plans); Excel for things you count, sort, track or calculate (logs, trackers, registers, data analysis, budgets); paper when no computer is available. Then give at least one ```howto block, or two when both Word and Excel fit. Mentor and Distinguished guides may skip the howto when the output is a conversation or a meeting.
7. **Check yourself.** One or two quick questions with answers in brackets.

Rules:
- English, short sentences, UK spelling. Nigerian context: large classes, limited power and internet, LGEA/SUBEB, SBMC/PTA, WAEC/NECO/BECE, NERDC curriculum, the Nigeria Data Protection Act 2023.
- Use only facts you are sure of. The national emergency number in Nigeria is 112. Do not invent other phone numbers; use `________` blanks.
- Safeguarding: concerns about a child go to the Designated Safeguarding Lead (DSL) the same day; staff do not investigate or promise secrecy. Never put children's names or concerns in shared spreadsheets. Use anonymised examples only.
- Do not change any other part of the module.

## The ```howto animation format (exact syntax)

```
```howto
app: excel                  (excel | word | paper)
title: Build a ... in Excel
file: short-kebab-name      (unique across the WHOLE course; prefix with the module id, e.g. l2-4-assessment-tracker or t1-2-strategy-bank)
---
<command> <arguments> | <caption the learner reads: what to click/type, in plain words, with **bold** UI names>
```
```

One step per line. The caption after ` | ` is required and must tell a beginner exactly what to click or type.

Excel commands (cells are like A1; ranges like A1:F1; whole columns like A:F):
- `open` (always the first step)
- `type A1 Some text`
- `row A2 v1 ; v2 ; v3` fills cells across from A2. **Never put a semicolon inside a value**; use a comma instead.
- `bold A1:F1`, `fill A1:F1 #FDE68A`, `wrap A1:F30`, `border A1:F10`
- `width A:F 18`, `freeze A2`, `dropdown E2:E30 High,Medium,Low` (no spaces in the list), `filter A1:F1`
- `save` (always the last step)

Excel formulas are allowed as cell text, e.g. `type F2 =AVERAGE(B2:E2)`; explain the formula in the caption.

Word commands:
- `open`, `heading Title text`, `para A paragraph`, `bullet A bullet point`, `line Name: ________` (a fill-in line)
- `table Col 1 ; Col 2 ; Col 3` (header row), `trow v1 ; v2 ; v3` (one row; empty cells allowed: `trow Item ; `)
- `bold` / `center` / `size 14` (apply to the last paragraph or heading), `landscape`
- `save` (last)

Paper: `app: paper`, using the Word commands (heading, para, line, table, trow); no `file:`.

Keep each howto to 8–18 steps. Use realistic example data.

## Where to write it

1. **The website file.** Insert the subsection into the module's raw Markdown file (given in your task) with Python: read the file, replace the first `## 3. Learning content\n` with `## 3. Learning content\n\n` + your subsection + `\n`, then write it back. Skip any module that already contains `### 3.0 Start here`.
2. **The Claude Doc.** Load the docs tools: ToolSearch `select:mcp__Claude_Docs__read,mcp__Claude_Docs__update`. Get the doc's tabs with `mcp__Claude_Docs__read` ref `{"object":"project","id":"<doc id>"}`; each module tab's body node id is in `files[].content.id`. Find the heading with
   `mcp__Claude_Docs__read` container `{"kind":"project","id":"<doc id>"}`, ref `{"object":"node","id":"<body node id>"}`, engine `prose`, payload `{"kind":"search","text":"Learning content"}` → note the full heading id (e.g. `abc123.2071`). Then insert after it:
   `mcp__Claude_Docs__update` with the same container and ref, engine `prose`, payload
   `{"engine":"prose","ops":[{"op":"insert","target":{"kind":"blocks","ids":["<heading id>"]},"side":"after","source":{"as":"markdown","from":{"kind":"inline","content":"<your subsection markdown>"}}}]}`
   Use exactly the same Markdown you wrote to the file. If the doc already has "3.0 Start here", skip it.
3. **Check.** Run `cd /home/claude/trcn && python3 tools/build_templates.py >/dev/null && echo ok`. It must run without errors. Then check every `file:` name you used appears in `ls assets/templates`.

Final reply: the modules done, the guides added (A, B, C… titles), the template files created, and anything skipped or uncertain.

## Notes from the leadership wave (apply to all later modules)
- The template builder now saves typed numbers as numbers, so SUM/AVERAGE work. Single-cell steps (`bold A1`, `fill D2 #hex`) are fine.
- Every howto step MUST have a `| caption`, or a stray "|" lands in the template.
- In the doc, put formulas in backticks (`=E2*F2`), never bare `*...*`, or they become italics.
- Teaching modules (files content/raw/d{D}-m{NN}.md, ids like 2.4) use template names prefixed `t{D}-{N}-` (e.g. t2-4-question-bank). Teaching modules have about 4 activities, so 3–4 guides is normal.
- Keep drafts in /tmp, never in the repo.
- Drop-down items may now contain spaces (`dropdown E2:E30 Not yet,Met,Not met`). Word `size` now applies to everything added since the previous `size` step (paragraphs and tables).
- Use your own scratch folder, /tmp/<your-modules>/, never shared /tmp file names.

## SKE course (Subject Knowledge Enhancement) — differences
- Files: content/raw-ske/<name>.md. Doc: c637b2de-2d23-4e79-adf1-473b1eeaaa42, tab names like "Session 3 Guide", "Maths Audit", "Checkpoint 1".
- SKE files have no "## 3. Learning content". Insert a new section `## Start here: the basics, step by step` straight BEFORE the first `## Part A` heading (sessions) or before the first `##` heading after the overview (audits, checkpoints, other files). In the doc, find that same heading and insert BEFORE it (use the heading that precedes it, or insert-before if the tool supports it).
- Cover every task the learner must DO in that file (classroom tasks, self-checks, audits, records, tutorials, safeguarding units), assuming they have never done it. Subject tasks must teach the subject basics too: e.g. for a fractions unit, explain what a fraction is with simple Nigerian examples (naira, sharing agege bread) before the teaching task.
- Records: show how to keep the audit score sheet, development plan, reading/number records, lesson plans, safeguarding concern record, etc. in Excel or Word with howtos.
- Template names: ske-s3-…, ske-audit-maths-…, ske-cp1-…, ske-safeguarding-… .
- The safeguarding draft is under review by a qualified safeguarding professional: keep to the existing content's rules, add nothing that changes its procedures, and flag anything uncertain.
