# Session 11 Guide: Consolidation, repeat audit and Checkpoint 4 (weeks 31–33)

## Session overview

Session 11 runs over weeks 31–33 and takes about 20 hours. It is the last taught session before the final teaching task. Literacy teachers study unit B10 Leading literacy; maths and digital literacy teachers take a consolidation route across all their units. Everyone retakes the Subject Knowledge Audit to measure their gain, completes Checkpoint 4, and finalises both observed-lesson plans.

**Objectives.** By the end of Session 11 you will:

1. Have consolidated your subject knowledge across the strand.
2. Have measured your knowledge gain since week 1 with the repeat audit.
3. Have completed Checkpoint 4 and been confirmed as ready for the final teaching task.
4. Have finished plans for both observed lessons.

**Time plan**

| Part | Activity | Hours | Week |
| --- | --- | --- | --- |
| A | Unit B10 Leading literacy (Strand B), or consolidation (Strands A and C) | 8 | 31–32 |
| B | Repeat audit (1 h 15 min), comparing results (1 h 15 min), Checkpoint 4 preparation and tutorial (1 h), plan update (30 min) | 4 | 32–33 |
| C | Finalising the observed-lesson plans | 8 | 32–33 |
|  | **Total** | **20** |  |

## Start here: the basics, step by step

This part assumes you have never done these tasks before. Each guide explains **what** the task is, **why** it matters, **how** to do it step by step, and shows a **finished example**. You can do every task on paper; the Word and Excel guides show the computer version, with an animation you can play and a template you can download. Literacy teachers do guides A and B; maths and digital literacy teachers do guides C and D. Everyone does guides E, F and G.

#### A. Literacy (Unit B10, Task B10a): auditing literacy across your school

**What it is.** A *literacy audit* is a short, planned look at how reading and writing are taught across the whole school, not just in your class. You ask five agreed questions, collect evidence for each, and decide on one *strength* (something going well) and one *priority* (the most important thing to improve). Primary teachers audit *reading culture* or *phonics consistency*; secondary teachers audit *disciplinary literacy*.

**Words to know**

| Word | Plain meaning | School example |
| --- | --- | --- |
| Reading culture | A school where reading is valued, done daily and enjoyed | A 15-minute reading time after break, and teachers reading aloud |
| Phonics | Teaching children the sounds that letters and groups of letters make, so they can read words by blending the sounds | /s/ /u/ /n/ blended to read "sun" |
| Fidelity | Teaching a programme the way it is designed, every time, by every teacher | All Primary 1 teachers use the same sound cards, order and daily routine |
| Decodable book | A reading book that uses only the letter-sounds pupils have already been taught | A Primary 1 reader with only s, a, t, p, i, n words |
| Keep-up | Extra help on the same day for pupils who did not grasp the lesson | Five minutes after lunch with the four pupils who struggled |
| Disciplinary literacy | The reading, writing and vocabulary of each subject | Reading a Basic Science experiment, or writing a history argument |

**Why it matters.** In many Nigerian schools, reading is left to the English teacher, and each teacher teaches phonics their own way. Pupils who move class then meet a new method and fall behind. Literacy is the key to every subject, including WAEC and NECO papers in science and social studies. An audit shows the school where it is strong and what to fix first, using evidence rather than opinion.

**How to do it: six steps**

1. **Agree five questions** with your tutor, e.g. "Does every class have daily reading time?", "Do all P1–P3 teachers follow the same phonics order?", "Are reading books matched to the sounds taught?"
2. **Plan how to find evidence** for each: look at timetables and books, visit classrooms for 10 minutes (with permission), or ask teachers and pupils short questions.
3. **Collect the evidence** over one or two days. Write what you saw, not what you hoped.
4. **Rate each question**: Yes, Partly or No.
5. **Choose one strength and one priority.** The priority is the "No" or "Partly" that would make the biggest difference to pupils.
6. **Share the results** with your head teacher, kindly and factually.

**A finished example (public primary school, Owerri, Imo State)**

| # | Question | Evidence | Rating |
| --- | --- | --- | --- |
| 1 | Does every class have daily reading time? | Timetables: P1–P3 yes; P4–P6 only on Fridays | Partly |
| 2 | Do all P1–P3 teachers follow the same phonics order? | 3 teachers checked: all use the same sound chart and order | Yes |
| 3 | Are reading books matched to the sounds taught? | P1 books include sounds not yet taught | No |
| 4 | Do teachers read aloud to pupils at least weekly? | 4 of 6 teachers say yes | Partly |
| 5 | Do struggling readers get same-day keep-up? | No time set aside | No |

Strength: phonics order is consistent in P1–P3. Priority: match P1 reading books to the sounds taught.

**Recording it in Excel.** A spreadsheet lets you add evidence quickly and count your ratings.

```howto
app: excel
title: Build a literacy audit sheet in Excel
file: ske-s11-literacy-audit
---
open | Open **Excel** and click **Blank workbook**.
row A1 # ; Question ; Evidence ; Rating | Type the four headings across row 1.
bold A1:D1 | Select **A1 to D1** and press **Ctrl+B**.
fill A1:D1 #DDD6FE | Give the headings a light purple fill: **Home → Fill Colour**.
dropdown D2:D6 Yes,Partly,No | Make the *Rating* column a drop-down list: select **D2 to D6**, **Data → Data Validation**, **Allow: List**, Source *Yes,Partly,No*.
row A2 1 ; Does every class have daily reading time? ; P1–P3 yes, P4–P6 only on Fridays ; Partly | Type your first question, its evidence and rating.
row A3 2 ; Do all P1–P3 teachers follow the same phonics order? ; 3 teachers checked, all the same ; Yes | Add the second question.
row A4 3 ; Are reading books matched to the sounds taught? ; P1 books include untaught sounds ; No | Add the third question.
row A5 4 ; Do teachers read aloud at least weekly? ; 4 of 6 teachers say yes ; Partly | Add the fourth question.
row A6 5 ; Do struggling readers get same-day keep-up? ; No time set aside ; No | Add the fifth question.
type B8 Number rated No | In **B8** type a label for the count.
type C8 =COUNTIF(D2:D6,"No") | In **C8** type the formula =COUNTIF(D2:D6,"No"). It counts how many questions are rated *No*.
row B9 Strength ; Phonics order is consistent in P1–P3 | In row 9, write your strength.
row B10 Priority ; Match P1 reading books to the sounds taught | In row 10, write your priority.
width B:C 40 | Widen columns **B** and **C** so the questions and evidence fit.
wrap A1:D10 | Select the table and click **Home → Wrap Text**.
border A1:D6 | Add borders: **Home → Borders → All Borders**.
save | **File → Save As**, *Literacy audit*.
```

**Check yourself.** (1) What is a decodable book? (One that uses only the letter-sounds pupils have already been taught.) (2) How many priorities should the audit end with? (One.)

#### B. Literacy (Unit B10, Task B10b): leading a 20-minute session for colleagues

**What it is.** A *colleague session* is a short training session you lead for other teachers. In 20 minutes you teach one literacy *routine* (a set of steps teachers repeat in lessons), let colleagues practise it, and collect *feedback* (their quick views on what helped). Then you write 300 words on what you learned about leading adults.

**Why it matters.** Literacy improves across a school only when everyone uses the same good routines. Teachers learn best from short, practical sessions with a demonstration and practice, followed up later, not from long lectures. Leading one session well builds your confidence as a subject leader.

**How to do it: seven steps**

1. **Choose one routine**, e.g. explicit vocabulary teaching: say the word, give a pupil-friendly meaning, show examples and non-examples, pupils use it, revisit it later.
2. **Book a time and place** with your head teacher, e.g. the Wednesday staff briefing.
3. **Plan the 20 minutes**: why it matters (3 min), you model the routine (5 min), colleagues practise in pairs with a word from their own subject (8 min), questions and next steps (4 min).
4. **Prepare a one-page handout** with the steps.
5. **Lead the session.** Keep to time. Model it as you would with pupils.
6. **Collect feedback** on a short slip (no names needed): one thing that helped, one question, one thing they will try.
7. **Write your 300 words**: what went well, what was hard about leading adults, and what you would change.

**A finished example (session plan, government secondary school, Calabar, Cross River State)**

| Time | What happens | Who |
| --- | --- | --- |
| 0–3 min | Why vocabulary matters: many JSS pupils cannot read words like "evaporate" or "evaluate" in exam questions | Literacy lead |
| 3–8 min | Model the routine with the word "erosion" | Literacy lead |
| 8–16 min | Pairs practise with a word from their own subject | All teachers |
| 16–20 min | Questions, handout, feedback slips | All |

```howto
app: word
title: Plan a 20-minute colleague session with a feedback slip in Word
file: ske-s11-colleague-session
---
open | Open **Word** and click **Blank document**.
heading Staff session: teaching vocabulary explicitly (20 minutes) | Type the title and apply **Heading 1**.
para Date: ________   Place: ________   Led by: ________ | Add the date, place and your name.
table Time ; What happens ; Who | Insert a 3-column table: **Insert → Table**, **3 columns**.
trow 0–3 min ; Why it matters, with one example from our school ; Literacy lead | Add each part of the session on its own row.
trow 3–8 min ; Model the routine with one word ; Literacy lead | Add the modelling part.
trow 8–16 min ; Pairs practise with a word from their own subject ; All teachers | Add the practice part.
trow 16–20 min ; Questions, handout, feedback slips ; All | Add the close.
heading Feedback slip (no name needed) | Add a heading for the slip you will cut off and hand out.
line One thing that helped me: ________ | Add the first fill-in line.
line One question I still have: ________ | Add the second line.
line One thing I will try this week: ________ | Add the third line.
save | **File → Save As**, *Colleague session plan*. Print the slips and cut them up.
```

**Check yourself.** What should colleagues spend most of the 20 minutes doing? (Practising the routine, not just listening.)

#### C. Maths and Digital Literacy (Task 1): building a misconception bank

**What it is.** A *misconception* is a wrong idea that a pupil believes is right. It is not a careless slip: it comes from a sensible but wrong rule, so the pupil makes the same error again and again. A *misconception bank* is one page listing the ten most important misconceptions in your strand. For each one you write the **error**, **why it happens**, a **diagnostic question** (a question that shows straight away whether a pupil holds the misconception) and a **fix**.

**Words to know**

| Word | Plain meaning | School example |
| --- | --- | --- |
| Misconception | A wrong idea the pupil thinks is right | "0.25 is bigger than 0.3 because 25 is bigger than 3" |
| Slip | A one-off mistake from rushing | Copying 47 as 74 |
| Diagnostic question | A question whose wrong answers reveal a specific misconception | "Which is bigger, 0.25 or 0.3?" |
| Fix | The teaching that corrects the idea | Show both on a number line or as money |

**The subject basics: two worked examples.**

*Maths (decimals).* A pupil says 0.25 is bigger than 0.3. Why? They treat the digits after the point as a whole number (25 > 3). Fix: use money. ₦0.25 is 25 kobo and ₦0.3 is ₦0.30, which is 30 kobo, so 0.3 is bigger. Show both on a number line from 0 to 1.

*Digital literacy (programming).* A pupil thinks `x = x + 1` is impossible "because x cannot equal x + 1". Why? They read `=` as "equals" in maths, not "store this value in". Fix: read it aloud as "x becomes x plus 1", and trace it with a box labelled x: it held 4, now it holds 5.

**Why it matters.** Teachers who know the common misconceptions can plan to prevent them, spot them quickly with one question, and fix them before they spread. In large classes, one good diagnostic question with mini whiteboards or fingers (A, B, C, D) checks 50 pupils in a minute. Your bank also feeds your observed-lesson plans, where misconceptions are marked.

**How to do it: five steps**

1. **Collect errors** from your logs, teaching tasks, pupils' books and checkpoint feedback.
2. **Choose the ten that matter most**: common, and blocking later learning.
3. **For each, write why it happens**: what wrong rule is the pupil following?
4. **Write a diagnostic question**, ideally multiple choice, with one wrong option that matches the misconception.
5. **Write the fix**: a representation, example or explanation that corrects it.

**A finished example (part of a bank, Primary 5 maths, Jos, Plateau State)**

| Error | Why it happens | Diagnostic question | Fix |
| --- | --- | --- | --- |
| 0.25 > 0.3 | Reads decimals as whole numbers | Which is bigger: 0.25 or 0.3? | Money (25 kobo vs 30 kobo) and a number line |
| Multiplying always makes bigger | True for whole numbers only | Is 8 × 0.5 bigger or smaller than 8? | "Half of 8": share 8 oranges between 2 |
| 1/5 > 1/4 | Thinks bigger denominator means bigger fraction | Would you rather have 1/4 or 1/5 of a loaf? | Equal-length bars cut into 4 and 5 |

```howto
app: word
title: Build a misconception bank in Word
file: ske-s11-misconception-bank
---
open | Open **Word** and click **Blank document**.
landscape | Turn the page sideways so the four columns fit: **Layout → Orientation → Landscape**.
heading Misconception bank: ________ (strand) | Type the title with your strand, and apply **Heading 1**.
table Error ; Why it happens ; Diagnostic question ; Fix | Insert a 4-column table: **Insert → Table**, **4 columns**.
trow 0.25 > 0.3 ; Reads decimals as whole numbers ; Which is bigger: 0.25 or 0.3? ; Money (25 kobo vs 30 kobo) and a number line | Type your first misconception across the row.
trow Multiplying always makes bigger ; True for whole numbers only ; Is 8 × 0.5 bigger or smaller than 8? ; Half of 8: share 8 oranges between 2 | Press **Tab** to add a new row, then type the next one.
trow 1/5 > 1/4 ; Bigger denominator seems bigger ; Would you rather have 1/4 or 1/5 of a loaf? ; Equal-length bars cut into 4 and 5 | Add the third.
trow  ;  ;  ;  | Add empty rows until you have ten. Fill them in from your own logs.
trow  ;  ;  ;  | Keep adding rows.
size 11 | Set the table text to **Font size** 11 so it fits on one page.
save | **File → Save As**, *Misconception bank*. Keep it beside you when you plan lessons.
```

**Check yourself.** (1) What makes a question "diagnostic"? (A wrong answer shows exactly which misconception the pupil holds.) (2) Is copying 47 as 74 a misconception? (No, it is a slip.)

#### D. Maths and Digital Literacy (Tasks 2 and 3): closing the last gaps and teaching a rehearsal lesson

**What it is.** *Closing the last gaps* means redoing the practice sets for any unit still rated developing or priority, and writing *explain-it answers* (short explanations of hard ideas, as you would give to pupils). A *rehearsal lesson* is a practice run for your observed lessons: a colleague watches using the lesson observation form (Assignments tab), and you agree two changes.

**Why it matters.** Any unit still rated priority at Checkpoint 4 cannot be used for an observed lesson. A rehearsal shows you, before the real observation, how your teaching looks against the same form your observer will use.

**How to do it: six steps**

1. **Check your development plan** and list units still rated developing or priority.
2. **Redo those practice sets** (Practice Sets tab) and mark them. Write explain-it answers for the hardest ideas.
3. **Ask a colleague** to observe one lesson. Give them the observation form and your plan the day before.
4. **Teach the lesson.** The colleague writes evidence notes (what they saw and heard) for each area.
5. **Discuss the feedback** the same day or the next day, for 15 minutes.
6. **Write down two changes** for your observed lessons.

**A finished example (JSS1 digital literacy, Abuja, FCT)**

| Area (observation form) | Colleague's evidence note | My change |
| --- | --- | --- |
| 2. Explanation and modelling | Clear live coding; spoke quickly and pupils copied without thinking | Pause after each line and ask pupils to predict the next one |
| 3. Questioning | Asked only volunteers | Use mini whiteboards so every pupil answers the hinge question |

```howto
app: word
title: Record rehearsal-lesson feedback in Word
file: ske-s11-rehearsal-feedback
---
open | Open **Word** and click **Blank document**.
heading Rehearsal lesson: feedback and changes | Type the title and apply **Heading 1**.
line Class: ________   Topic: ________   Date: ________ | Add the lesson details.
line Observed by: ________ | Add the colleague's name and role.
table Area ; Evidence note ; My change | Insert a 3-column table: **Insert → Table**, **3 columns**.
trow 1. Subject knowledge ;  ;  | Add a row for each area on the observation form, starting with subject knowledge.
trow 2. Explanation and modelling ; Clear live coding, but spoke quickly ; Pause after each line and ask pupils to predict | Fill in the colleague's evidence and your change.
trow 3. Questioning and checking understanding ; Asked only volunteers ; Mini whiteboards for every pupil | Add the next area.
trow 4. Misconceptions ;  ;  | Add the remaining areas.
trow 5. Practice and engagement ;  ;  | Add area 5.
trow 6. Adaptive teaching ;  ;  | Add area 6.
trow 7. Climate and safety ;  ;  | Add area 7, the last one on the form.
heading My two changes for the observed lessons | Add a heading for your two main changes.
bullet ________ | Add the first change.
bullet ________ | Add the second change.
save | **File → Save As**, *Rehearsal lesson feedback*.
```

**Check yourself.** Can an observed lesson be on a unit still rated priority? (No.)

#### E. The repeat audit: comparing your week 1 and week 32 results (all strands)

**What it is.** The *repeat audit* is the same Subject Knowledge Audit you took in week 1, taken again in week 32 under the same conditions. Comparing the two shows your *gain*: how many more marks you scored in each unit. Each unit gets a *rating* from its percentage score: **secure** (80% or more), **developing** (50–79%) or **priority** (below 50%, or any "not sure" on a core item).

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Score | Marks you got in a unit | 5 out of 6 |
| Percentage | Score divided by marks available, times 100 | 5 ÷ 6 × 100 = 83% |
| Gain | Week 32 score minus week 1 score | 5 − 2 = 3 marks |
| Rating | Secure, developing or priority, from the percentage | 83% is secure |

**Why it matters.** This is the clearest evidence of how far your subject knowledge has grown. The comparison table goes into your final evaluation, and the repeat-audit percentage counts as your Checkpoint 4 score.

**How to do it: six steps**

1. **Take the audit** in one sitting, with the same paper and conditions as week 1. Do not look anything up: the aim is an honest picture.
2. **Wait for your tutor's marks.**
3. **Fill in the table**: week 1 score and rating, week 32 score and rating, for each unit.
4. **Work out the gain** for each unit: week 32 minus week 1.
5. **Look for patterns**: which units grew most, and which least? Why?
6. **Write 300 words** on what changed and why, using the reflection structure from Session 10 (what happened, evidence, why, next steps). Use your tutor's ratings, not your own calculation, if they differ.

**A finished example (Paper P maths, primary teacher, Akure, Ondo State)**

| Unit | Marks available | Week 1 score | Week 1 rating | Week 32 score | Week 32 rating | Gain |
| --- | --- | --- | --- | --- | --- | --- |
| A1 Number and place value | 4 | 3 | Developing | 4 | Secure | 1 |
| A2 Calculation | 6 | 4 | Developing | 5 | Secure | 1 |
| A3 Fractions, decimals, percentages | 6 | 2 | Priority | 5 | Secure | 3 |
| A4 Ratio and proportion | 3 | 1 | Priority | 2 | Developing | 1 |
| Teaching knowledge (Part 2) | 12 | 5 | Priority | 9 | Developing | 4 |

(Shortened: your table has every unit and a total out of 45.)

```howto
app: excel
title: Compare your week 1 and week 32 audit results in Excel
file: ske-s11-audit-comparison
---
open | Open **Excel** and click **Blank workbook**.
row A1 Unit ; Marks available ; Week 1 score ; Week 32 score ; Gain ; Week 32 % ; Week 32 rating | Type the seven headings across row 1.
bold A1:G1 | Select **A1 to G1** and press **Ctrl+B**.
fill A1:G1 #BBF7D0 | Give the headings a light green fill.
row A2 A1 Number and place value ; 4 ; 3 ; 4 | Type the first unit, the marks available, and your two scores.
row A3 A2 Calculation ; 6 ; 4 ; 5 | Add the next unit.
row A4 A3 Fractions, decimals, percentages ; 6 ; 2 ; 5 | Add the next unit. Carry on for every unit on your paper.
row A5 Teaching knowledge (Part 2) ; 12 ; 5 ; 9 | Add Part 2 as its own row.
type E2 =D2-C2 | In **E2** type the formula =D2-C2. It takes the week 1 score from the week 32 score to give the gain.
type F2 =ROUND(D2/B2*100,0) | In **F2** type =ROUND(D2/B2*100,0). It divides the score by the marks available, times 100, and rounds to a whole percentage.
type G2 =IF(F2>=80,"Secure",IF(F2>=50,"Developing","Priority")) | In **G2** type this formula. It writes *Secure* for 80% or more, *Developing* for 50–79%, and *Priority* below 50%.
row E3 =D3-C3 ; =ROUND(D3/B3*100,0) ; =IF(F3>=80,"Secure",IF(F3>=50,"Developing","Priority")) | Copy the three formulas down: select **E2:G2**, press **Ctrl+C**, select **E3:G5**, press **Ctrl+V**.
row E4 =D4-C4 ; =ROUND(D4/B4*100,0) ; =IF(F4>=80,"Secure",IF(F4>=50,"Developing","Priority")) | Excel changes the row numbers for you in each row.
row E5 =D5-C5 ; =ROUND(D5/B5*100,0) ; =IF(F5>=80,"Secure",IF(F5>=50,"Developing","Priority")) | Check the last row has formulas too.
row A6 Total ; =SUM(B2:B5) ; =SUM(C2:C5) ; =SUM(D2:D5) ; =D6-C6 ; =ROUND(D6/B6*100,0) | In row 6, add the totals with =SUM. The total % in **F6** is your Checkpoint 4 score.
width A:G 18 | Widen the columns.
border A1:G6 | Add borders: **Home → Borders → All Borders**.
save | **File → Save As**, *Audit comparison*. Upload it with your 300-word reflection.
```

**Check yourself.** (1) Week 1: 2 out of 6. Week 32: 5 out of 6. What is the gain, and the week 32 rating? (Gain 3 marks; 83%, secure.) (2) Whose rating counts if your sheet and your tutor's differ? (Your tutor's: tutors also read your working and any "not sure" answers.)

#### F. Checkpoint 4: preparing for the readiness tutorial and updating your plan (all strands)

**What it is.** The *readiness tutorial* is a 30-minute meeting where your tutor confirms you are ready for the final teaching task. *Ready* means four things are true: the safeguarding assessment is passed; Planning Assignments 1 and 2 are passed; no unit is still rated priority (or a catch-up plan is agreed and neither observed lesson is on that unit); and both observed lessons have confirmed dates, classes and an observer.

**Why it matters.** If any condition is missing, the final task cannot start on time. Checking it yourself first means the tutorial is short and you leave with a clear plan.

**How to do it: four steps**

1. **Fill in the readiness checklist** (below) before the tutorial, with evidence for each line.
2. **Bring your comparison table** and draft reflection.
3. **In the tutorial**, agree any catch-up plan and note your tutor's decision.
4. **Update your development plan**: write your final ratings and gains (guide E table) and keep it for your final evaluation.

**A finished example (secondary maths teacher, Lokoja, Kogi State)**

| Readiness condition | Status | Evidence |
| --- | --- | --- |
| Safeguarding assessment passed | Yes | Result on the course platform |
| Planning Assignments 1 and 2 passed | Yes | Feedback forms |
| No unit rated priority | No: A7 Statistics is priority | Catch-up plan agreed; observed lessons on A3 and A5 |
| Observed lessons confirmed | Yes | SS1B on 9 June, SS2A on 30 June; observer: head of department |

```howto
app: word
title: Make a Checkpoint 4 readiness checklist in Word
file: ske-s11-readiness-checklist
---
open | Open **Word** and click **Blank document**.
heading Checkpoint 4: readiness checklist | Type the title and apply **Heading 1**.
line Name: ________   Strand: ________   Tutorial date: ________ | Add your details.
table Readiness condition ; Status ; Evidence | Insert a 3-column table: **Insert → Table**, **3 columns**.
trow Safeguarding assessment passed ;  ;  | Add the first condition.
trow Planning Assignments 1 and 2 passed ;  ;  | Add the second.
trow No unit still rated priority (or catch-up plan agreed) ;  ;  | Add the third.
trow Observed lessons: dates, classes and observer confirmed ;  ;  | Add the fourth.
heading Tutor's decision | Add a heading for the outcome.
line Ready for the final teaching task: Yes / Not yet | Add a line for the decision.
line Catch-up plan (if needed): ________ | Add a line for any catch-up plan.
line Tutor signature and date: ________ | Add a signature line.
save | **File → Save As**, *Checkpoint 4 readiness checklist*. Fill it in before the tutorial.
```

**Check yourself.** If one unit is still rated priority, can you still be confirmed ready? (Yes, if the tutor agrees a short catch-up plan and neither observed lesson is on that unit.)

#### G. Finalising both observed-lesson plans, hinge questions and pupil feedback (all strands)

**What it is.** You now turn your Session 10 draft into a final plan for lesson 1, write a plan for lesson 2, prepare resources and *hinge questions*, and get the *pupil feedback* questions ready. A *hinge question* is a quick question at the key point of the lesson (the "hinge") that tells you whether the class is ready to move on. Its wrong answers are chosen so each one shows a particular misconception. *Pupil feedback* is pupils' anonymous answers, at the end of the lesson, to the questions on the observation form.

**Why it matters.** The observed lessons are worth 50% of the course. A strong hinge question lets the observer see you check every pupil's understanding and act on it. Pupil feedback is required evidence, and anonymity lets pupils answer honestly.

**How to do it: six steps**

1. **Revise lesson 1**: act on every tutor comment, and tick each one off.
2. **Plan lesson 2** on the same template. It must show a different part of your strand, or a different class or age group.
3. **Write a hinge question** for each lesson (see the example), and plan what you will do if many pupils choose a wrong answer.
4. **Prepare resources**: worksheets, slides, equipment or code files. Test any technology in the actual room, and have a paper back-up in case of power failure.
5. **Prepare the pupil feedback sheet** using the primary or secondary questions from the observation form, exactly as written. Pupils do not write their names.
6. **Send both final plans** to your tutor and observer at least three working days before each lesson.

**A finished example: a hinge question (Primary 5, Kano State).** "Which fraction is equal to 1/2? A) 2/4 B) 1/4 C) 2/3 D) 3/5." Pupils hold up fingers (1 = A, 2 = B, and so on). Answer A shows understanding. B suggests the pupil doubled only the denominator; C suggests the pupil added 1 to the top and bottom; D suggests guessing. If more than about a quarter of the class choose a wrong answer, reteach with bars before moving on.

```howto
app: word
title: Prepare a primary pupil feedback sheet in Word
file: ske-s11-pupil-feedback-primary
---
open | Open **Word** and click **Blank document**.
heading What did you think of today's lesson? | Type the title and apply **Heading 1**.
center | Click **Home → Centre**.
para Do not write your name. Circle one face for each sentence. | Add the instruction. Read it aloud to younger pupils.
table Sentence ; Happy ; Middle ; Sad | Insert a 4-column table: **Insert → Table**, **4 columns**. Draw or insert the three faces in the heading cells if you can.
trow 1. I knew what we were learning today. ;  ;  ;  | Add the first question, copied exactly from the observation form.
trow 2. My teacher explained things clearly. ;  ;  ;  | Add the second.
trow 3. I could ask for help when I was stuck. ;  ;  ;  | Add the third.
trow 4. I learned something new today. ;  ;  ;  | Add the fourth.
line 5. One thing I learned today was: ________ | Add the last question as a fill-in line.
size 16 | Set the text to **Font size** 16 so young pupils can read it.
save | **File → Save As**, *Pupil feedback (primary)*. Print one copy per pupil. Secondary teachers use the secondary questions from the observation form instead.
```

**Check yourself.** (1) What is a hinge question for? (To check, at the key point, whether the class is ready to move on.) (2) How many working days before each lesson must the final plan reach your tutor and observer? (At least three.)

## Part A: Unit B10 or consolidation (weeks 31–32, 8 hours)

### Strand B: Unit B10, Leading literacy

Every literacy teacher takes this unit. Literacy is the gateway to every subject, so even classroom teachers help shape it beyond their own room.

**Study (3 hours)**

- *Both tracks:* what a whole-school reading culture looks like (daily reading time, adults reading aloud, a wide and diverse stock of books, reading for pleasure); why literacy needs to be planned across the school, not left to the English department; how to support colleagues with literacy in their subjects; effective literacy CPD (P2/L2 principles applied to literacy).
- *Primary track:* leading phonics with fidelity: one programme taught consistently, matched decodable books, regular assessment, same-day keep-up, and training for every adult who teaches reading.
- *Secondary track:* leading disciplinary literacy: subject vocabulary, reading in each subject, writing in each subject, and catch-up support for weaker readers in JSS.

**Key idea to be able to explain.** Literacy improves across a school when everyone uses the same well-evidenced approaches consistently. Individual enthusiasm is not enough.

**Task B10a: audit (2 hours).** Audit reading culture or phonics consistency (primary) or disciplinary literacy (secondary) in your school, using five questions agreed with your tutor. Identify one strength and one priority.

**Task B10b: colleague session (3 hours).** Plan and lead a 20-minute session for colleagues on one literacy routine (e.g. explicit vocabulary teaching, reading aloud, or modelled writing in a subject). Collect brief feedback, and write 300 words on what you learned about leading adults.

### Strands A and C: Consolidation across the strand

**Task 1: misconception bank (3 hours).** Build a one-page bank of the ten most important misconceptions in your strand, drawn from your logs, teaching tasks and checkpoints. For each one, write the error, why it happens, a diagnostic question and a fix.

**Task 2: close the last gaps (3 hours).** Redo the practice sets for any unit still rated developing or priority, and write explain-it answers for the hardest ideas.

**Task 3: rehearsal lesson (2 hours).** Teach a lesson with a colleague observing it using the lesson observation form in the Assignments tab. Discuss the feedback, and note two changes for your observed lessons.

## Part B: Repeat audit and Checkpoint 4 (weeks 32–33, 4 hours)

Checkpoint 4 is the repeat Subject Knowledge Audit plus a readiness tutorial. It counts towards the 20% checkpoint weighting.

**1. Retake the audit (1 hour 15 minutes).** Take the same paper as in week 1 (Paper P or S, plus Part 2), under the same conditions. Your tutor marks it with the same keys.

**2. Compare your results (1 hour 15 minutes).** When your marks come back, complete this table and write 300 words on what changed and why.

| Unit | Week 1 score | Week 1 rating | Week 32 score | Week 32 rating | Gain (marks) |
| --- | --- | --- | --- | --- | --- |
| Unit 1 |  |  |  |  |  |
| Unit 2 |  |  |  |  |  |
| Unit 3 |  |  |  |  |  |
| Unit 4 |  |  |  |  |  |
| Unit 5 |  |  |  |  |  |
| Unit 6 |  |  |  |  |  |
| Unit 7 |  |  |  |  |  |
| Unit 8 / 9 |  |  |  |  |  |
| Teaching knowledge (Part 2) |  |  |  |  |  |
| **Total (out of 42 or 45)** |  |  |  |  |  |

**3. Checkpoint 4 tutorial (30 minutes preparation, 30 minutes tutorial).** Your tutor confirms you are ready for the final teaching task. Readiness means:

- the safeguarding assessment is passed;
- Planning Assignments 1 and 2 are passed;
- no unit is still rated priority. If one is, the tutor agrees a short catch-up plan, and neither observed lesson may be on that unit;
- both observed lessons have confirmed dates, classes and an observer.

**4. Plan update (30 minutes).** Record your final ratings and the gain in your development plan. The comparison table becomes evidence in your final evaluation.

*Tutor note: Checkpoint 4 counts the repeat-audit score as a percentage, averaged with Checkpoints 1–3 to give the 20% checkpoint mark.*

## Part C: Finalising the observed-lesson plans (weeks 32–33, 8 hours)

| Step | Hours | What to do |
| --- | --- | --- |
| 1. Revise lesson 1 | 2 | Act on your tutor's comments on the Session 10 draft |
| 2. Plan lesson 2 | 3 | On the same template. It should show a different part of your strand from lesson 1, or a different class or age group |
| 3. Prepare resources and the hinge questions | 2 | Slides, worksheets, equipment or code files; test any technology in the room you will use |
| 4. Prepare the pupil feedback | 1 | Print or set up the pupil feedback questions from the observation form, in the right version for the age group |

Send both final plans to your tutor and observer at least three working days before each lesson.

**End-of-session checklist**

- [ ] Unit B10 tasks completed (Strand B), or consolidation tasks completed (Strands A and C)
- [ ] Repeat audit taken
- [ ] Comparison table and 300-word reflection uploaded
- [ ] Checkpoint 4 tutorial attended; readiness confirmed
- [ ] Both observed-lesson plans finalised and sent to tutor and observer
- [ ] Pupil feedback materials ready
