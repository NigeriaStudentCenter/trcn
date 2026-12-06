# Assignments and marking rubrics

## Start here: the basics, step by step

This part assumes you have never written a formal lesson plan, an annotation or an evaluation before, and never collected evidence for an assessed course. Each guide explains **what** the task is, **why** it matters, **how** to do it step by step, and shows a **finished example**. Guide A explains how the assignments are graded. Guides B to D take you through the two planning assignments. Guides E and F cover the final teaching task and keeping your evidence. You can do every task on paper; the Word and Excel guides show the computer version, with an animation you can play and a template you can download.

#### A. How the assignments fit together, and how your grade is worked out

**What it is.** The course has three marked pieces of work, plus the checkpoints and the safeguarding assessment. Each piece of work is marked with a *rubric*: a table that describes what Not yet, Pass, Merit and Distinction look like for each *criterion*.

**Words to know**

| Word | Plain meaning | Example in this course |
| --- | --- | --- |
| Assignment | A piece of work you submit for marking | Planning Assignment 1: one annotated lesson plan |
| Criterion (plural: criteria) | One thing the marker judges | Criterion 1: Subject knowledge |
| Weight | How much a criterion or component counts, as a percentage | Subject knowledge is 30% of Assignment 1 |
| Rubric | The marking table with a description for each level | The table under each assignment below |
| Level | Not yet = 0, Pass = 1, Merit = 2, Distinction = 3 | Merit on criterion 2 scores 2 |
| Weighted score | The level multiplied by the weight | Merit (2) × 20% = 0.4 |
| Resubmit | Correct your work and hand it in again | Within two weeks if criterion 1 is Not yet |

**The three pieces of work**

| Piece of work | Due | Worth | What you hand in |
| --- | --- | --- | --- |
| Planning Assignment 1 | End of week 15 | 15% | One lesson plan, 1,000–1,500 words of annotations, resources |
| Planning Assignment 2 | End of week 24 | 15% | Three lesson plans, a sequence overview, an assessment plan, 1,500–2,000 words of annotations, an evidence summary |
| Final teaching task | Weeks 34–42 | 50% | Two observed lessons, an evidence pack, a 2,000–2,500-word evaluation |

The checkpoints make up the other 20%, and the safeguarding assessment must be passed. **Subject knowledge (criterion 1) must reach Pass in every piece of work**, or it cannot pass.

**Why it matters.** When you know how the marks work, you know where to spend your time. Subject knowledge carries the most weight and must be accurate, so check your explanations first. A grade tracker also stops you missing a deadline in a busy term.

**How to work out a score: four steps**

1. **Turn each level into a number:** Not yet 0, Pass 1, Merit 2, Distinction 3.
2. **Multiply each number by its weight** (as a decimal: 30% = 0.3).
3. **Add the results.** The total is a score out of 3.
4. **Read off the grade:** below 1.0 Not yet; 1.0–1.79 Pass; 1.8–2.49 Merit; 2.5 or more Distinction.

**A finished example (JSS1 Digital Technologies teacher, Rivers State)**

Mrs Briggs, in a public junior secondary school in Port Harcourt, gets her Assignment 1 marks back:

| Criterion | Weight | Level | Number | Weighted score |
| --- | --- | --- | --- | --- |
| 1. Subject knowledge | 0.30 | Pass | 1 | 0.30 |
| 2. Misconceptions | 0.20 | Merit | 2 | 0.40 |
| 3. Lesson design | 0.20 | Merit | 2 | 0.40 |
| 4. Assessment and adaptation | 0.15 | Pass | 1 | 0.15 |
| 5. Annotation and reflection | 0.15 | Distinction | 3 | 0.45 |
| **Total** |  |  |  | **1.70: Pass** |

She is close to Merit. Her tutor's targets are on subject knowledge and assessment, so she puts both in her development plan.

At the end of the course the same method gives the overall grade. Suppose her checkpoint average is 72% (which converts to 2), Assignment 1 is 1.70, Assignment 2 is 2.10 and the final task is 2.30: 2 × 0.2 + 1.70 × 0.15 + 2.10 × 0.15 + 2.30 × 0.5 = 0.40 + 0.255 + 0.315 + 1.15 = 2.12, which is **Merit**.

**How to record it.** Excel fits, because you calculate. On paper, copy the table above and use a calculator.

```howto
app: excel
title: Build an assignment score calculator in Excel
file: ske-assign-grade-calculator
---
open | Open **Excel** and click **Blank workbook**.
row A1 Criterion ; Weight ; Level (0-3) ; Weighted score | Click **A1** and type the four headings across row 1, pressing **Tab** between them.
bold A1:D1 | Select **A1** to **D1** and press **Ctrl+B**.
fill A1:D1 #DDD6FE | Click **Home → Fill Colour** and choose a light purple.
width A:D 26 | Select columns **A** to **D** and drag a column edge to widen them.
row A2 1. Subject knowledge ; 0.3 ; 1 ; =B2*C2 | Type the first criterion, its weight as a decimal (30% = 0.3) and the level number (0 Not yet, 1 Pass, 2 Merit, 3 Distinction). In **D2** the formula =B2*C2 multiplies the weight by the level.
row A3 2. Misconceptions ; 0.2 ; 2 ; =B3*C3 | Type criterion 2 and its formula. Copy the weights from the rubric for the assignment you are checking.
row A4 3. Lesson design ; 0.2 ; 2 ; =B4*C4 | Type criterion 3. Each row multiplies its own weight and level.
row A5 4. Assessment and adaptation ; 0.15 ; 1 ; =B5*C5 | Type criterion 4.
row A6 5. Annotation and reflection ; 0.15 ; 3 ; =B6*C6 | Type criterion 5.
dropdown C2:C6 0,1,2,3 | Make the level a drop-down: select **C2 to C6**, **Data → Data Validation**, **Allow: List**, Source *0,1,2,3*, then **OK**.
row C7 Total out of 3 ; =SUM(D2:D6) | In **C7** type a label, and in **D7** type =SUM(D2:D6): it adds up the five weighted scores. Here it shows 1.7.
type C8 Grade | In **C8** type *Grade*.
type D8 =IF(C2=0,"Not yet",IF(D7>=2.5,"Distinction",IF(D7>=1.8,"Merit",IF(D7>=1,"Pass","Not yet")))) | In **D8** type this formula. It first checks that subject knowledge (C2) is not 0, then reads the grade from the boundaries. Here it shows *Pass*.
border A1:D8 | Select **A1:D8** and click **Home → Borders → All Borders**.
save | **File → Save As**, *Assignment score calculator*. Change the levels when your marks come back.
```

**Check yourself.** (1) An assignment is Distinction on every criterion except subject knowledge, which is Not yet. Does it pass? (No. Criterion 1 must reach Pass; correct the error and resubmit within two weeks.) (2) Which piece of work counts most? (The final teaching task, 50%.)

#### B. Planning a lesson for Planning Assignment 1

**What it is.** A *lesson plan* is a written description of one lesson before you teach it: what pupils will learn, what you will do and say, what pupils will do, and how you will check they have learned it. Assignment 1 asks for one lesson plan on the course template, with *annotations* explaining **why** you made each decision.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Learning objective | What pupils will know or be able to do by the end, in one sentence | "Pupils can find fractions equal to 1/2 and 1/4." |
| Prior knowledge | What pupils must already know | Pupils know 1/2 and 1/4 of a shape |
| NERDC topic and scheme of work | The national curriculum topic, and the school's plan of topics week by week | Primary 4 Mathematics: fractions, week 6 of first term |
| Misconception | A wrong idea pupils often hold | "2/6 is bigger than 1/2 because 6 is bigger than 2" |
| Retrieval starter | A short quiz at the start on things learned before | Three questions on last week's halves and quarters |
| Worked example | A problem you solve on the board, explaining each step aloud | Shading 1/2 and 2/4 of the same strip |
| Guided and independent practice | Pupils try with your help, then on their own | Pairs fold paper strips, then answer 6 questions alone |
| Hinge question | One quick question, at the key point, whose wrong answers reveal a misconception | "Which is equal to 2/3? A 3/4, B 4/6, C 2/6, D 5/6" |
| Adaptive teaching | Adjusting support so every pupil reaches the same goal | Fraction strips for pupils who need them; a harder challenge for those who finish |
| SEND | Special educational needs and disabilities | A pupil with poor eyesight sits at the front |
| Tier 2 and Tier 3 words | Useful academic words (Tier 2), and subject-specific words (Tier 3) | Tier 2: *compare*. Tier 3: *denominator* |
| Annotation | A note explaining why you planned something that way | "I start with the bread picture because pupils know it (P1)." |

**The subject basics behind the example: what a fraction is.** A fraction is a number of **equal** parts of a whole. Cut a loaf of agege bread into 4 equal pieces: each piece is one quarter, written 1/4. The bottom number (*denominator*) says how many equal parts the whole is cut into; the top number (*numerator*) says how many parts you have. If you eat 2 of the 4 pieces you have eaten 2/4, which is the same amount as half the loaf, 1/2. Fractions that are the same amount, like 1/2 and 2/4, are *equivalent fractions*. You make one by multiplying (or dividing) the top and bottom by the same number. In naira: ₦50 is 1/2 of ₦100, and it is also 2/4 of ₦100, because ₦100 shared into 4 is ₦25 each, and 2 of those is ₦50.

**Why it matters.** In a large class with little time, a lesson without a clear plan drifts. A plan makes you think in advance about what pupils will find hard, so you can prevent it. Writing your own explanation of the key idea (the *subject knowledge summary*) shows your tutor that your knowledge is secure, which is criterion 1 and the one you must pass.

**How to do it: eight steps**

1. **Agree the topic with your tutor.** Choose a lesson from your real timetable, 35 to 80 minutes, in your strand.
2. **Write the objective first,** in one sentence that starts "Pupils can…".
3. **Write your subject knowledge summary** (150–250 words): explain the key idea as you would to a colleague. Check it against your session notes and practice sets.
4. **List two or more misconceptions** and how the lesson will prevent or reveal each one.
5. **Plan the sequence with timings:** retrieval starter, explanation and worked example, guided practice, hinge question, independent practice, final check.
6. **Write the hinge question** so each wrong answer matches a misconception. Plan what you will do if many pupils choose a wrong answer.
7. **Plan support and stretch** that keep the same objective for everyone. Add any safeguarding or online safety points.
8. **Annotate** (guide C) and, if you can, teach the lesson and write the post-lesson note.

**A finished example (Primary 4, Oyo State, public primary school, 45 pupils)**

| Section | What Mr Ogunleye wrote |
| --- | --- |
| Context | Primary 4, Ibadan; 45 pupils; Mathematics, fractions, week 6; one pupil with poor eyesight sits at the front |
| Learning objective | Pupils can find fractions equal to 1/2 and 1/4, using strips and by multiplying top and bottom by the same number |
| Prior knowledge | Halves and quarters of shapes; checked with a 3-question starter |
| Subject knowledge summary | Equivalent fractions are the same amount of the whole written differently… (180 words) |
| Vocabulary | Tier 3: numerator, denominator, equivalent. Tier 2: compare, equal |
| Misconceptions | (1) Bigger numbers mean a bigger fraction, so 2/4 > 1/2. Revealed by the hinge question; addressed with strips side by side. (2) Adding the same number to top and bottom (1/2 = 2/3). Shown to be false with strips |
| Lesson sequence | 5 min starter; 10 min explanation with agege bread picture and paper strips; 10 min pairs folding strips; 2 min hinge question on mini-whiteboards or fingers (A–D); 15 min independent questions; 3 min exit question |
| Adaptive teaching | Strips stay on desks for pupils who need them; early finishers find three fractions equal to 3/4 |
| Assessment | Hinge question answers; exit question "Write two fractions equal to 1/2" |
| Safeguarding and online safety | No devices used. Paper and scissors handed out and collected by monitors |

**How to record it.** Write the plan in **Word**, because it is a document people read (guide C shows how). On paper, rule the same two-column table across two pages.

**Check yourself.** (1) Which part of the lesson plan shows your own subject knowledge most directly? (The subject knowledge summary.) (2) What makes a good hinge question? (Each wrong answer matches a misconception, so pupils' answers tell you what to do next.)

#### C. Writing up your lesson plan and annotations in Word

**What it is.** *Writing up* means typing your plan onto the course template and adding the annotations, so it is neat, complete and easy to mark. *Annotations* are numbered notes that explain the reasons for your decisions.

**Why it matters.** A clear, typed plan is easier for your tutor to mark and for you to reuse. The annotations are 15% of the grade, and they are where you show you understand *why* the lesson works, not just *what* happens.

**How to do it: seven steps**

1. **Make the template** in Word (howto below): one row for each section of the course template.
2. **Type your plan** into the right-hand column. Keep it short: notes and timings, not long paragraphs.
3. **Number the decisions** you will explain: put [1], [2], [3]… in the plan next to each one.
4. **Write the annotations** under a heading *Annotations*, one paragraph per number. Say what you decided, why, and which course idea supports it (at least two ideas from P1 How pupils learn and P2 Subject and curriculum).
5. **Check the length:** click **Review → Word Count**. Annotations must be 1,000–1,500 words.
6. **Highlight the hinge question** in your resources: select it and click **Home → Text Highlight Colour**.
7. **Save and name it clearly,** for example *A1 Lesson plan Ogunleye P4 fractions*, and upload it with your resources.

**A finished annotation (from the Oyo example)**

> [3] I explain with a picture of agege bread cut into 4 and then 8 pieces before I use the symbols 1/2 and 2/4. Pupils know bread from daily life, so the new idea links to what they already know (P1: new learning builds on prior knowledge). The bread is cut into **equal** pieces, because a fraction only makes sense with equal parts (P2: precise subject knowledge). I move to paper strips next because every pupil can fold one, even in a class of 45.

```howto
app: word
title: Make a lesson plan template in Word
file: ske-assign-lesson-plan
---
open | Open **Word** and click **Blank document**.
heading Planning Assignment 1: Lesson plan | Type the title, select it and click **Home → Heading 1**.
line Teacher: ________ School: ________ Date: ________ | Press **Enter** and type a line for your name, school and date.
table Section ; My plan | Click **Insert → Table**, choose **2 columns**, and type these headings in the first row.
trow Context (class, age, NERDC topic, place in scheme of work, number of pupils, pupils with SEND) ; | Press **Tab** in the last cell to add a row. Type the first section name in the left column.
trow Learning objective (one sentence) ; | Add the next section.
trow Prior knowledge, and how I will check it ; | Add the next section.
trow Subject knowledge summary (150-250 words) ; | Add the next section. This is your own explanation of the key idea.
trow Vocabulary (Tier 2 and Tier 3, with pupil-friendly meanings) ; | Add the next section.
trow Misconceptions (at least two, and how the lesson deals with each) ; | Add the next section.
trow Lesson sequence (timed: starter, explanation and worked example, guided practice, hinge question, independent practice, check) ; | Add the next section.
trow Adaptive teaching (support and stretch) ; | Add the next section.
trow Assessment (how I will know the objective is met) ; | Add the next section.
trow Safeguarding and online safety ; | Add the last section.
heading Annotations | Below the table, type *Annotations* and apply a heading style from **Home → Styles**. Write one numbered paragraph for each [number] in your plan.
heading Post-lesson note (up to 300 words, recommended) | Add one more heading for the note you write after teaching the lesson.
save | **File → Save As**, for example *A1 Lesson plan [your name] [class] [topic]*. Use **Review → Word Count** to check your annotation length.
```

**Check yourself.** Your annotations are 820 words. What do you do? (Add more explanation of your decisions, with links to P1 and P2, until they reach at least 1,000 words.)

#### D. Planning Assignment 2: a three-lesson sequence and an "if… then…" assessment plan

**What it is.** A *sequence* is a set of lessons that build on each other, so pupils' understanding grows step by step. An *assessment plan* says how you will check understanding in each lesson, and what you will do next depending on the answers. These "if… then…" decisions are planned before you teach.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Sequence overview | One page showing the topic, class, NERDC reference and each lesson's objective | Lessons 1–3 on equivalent, then comparing, then adding fractions |
| End check | A short test after the last lesson | Five questions covering all three lessons |
| "If… then…" decision | What you will do for each possible result | If most pupils are not secure, then reteach with strips before lesson 2 |
| Evidence summary | Up to 500 words saying what the checks showed and what you changed | "Only 18 of 44 were secure after the hinge question, so I…" |
| Anonymised | With names removed so no pupil can be identified | Pupil work labelled Pupil A, Pupil B |

**Why it matters.** Pupils rarely learn something fully in one lesson. Planning three lessons together makes you think about what comes first and what each lesson needs from the one before. The "if… then…" plan means you respond to what pupils actually show, instead of moving on regardless. This assignment must be taught, so it also gives you real practice for the final task.

**How to do it: six steps**

1. **Choose a topic big enough for three lessons,** and write the sequence overview: one objective per lesson, and how each builds on the last.
2. **Plan the three lessons** on the Assignment 1 template (guide C). Lessons 2 and 3 may be shorter, but fill in every section.
3. **Write a hinge question for each lesson** and an end-of-sequence check.
4. **Fill in the assessment plan table:** for each check, the misconception you expect and what you will do if most, some or few pupils are secure.
5. **Teach the sequence.** After each check, write down how many pupils were secure and what you changed. Keep 3 or more anonymised samples of pupil work (guide F).
6. **Write the annotations** (1,500–2,000 words, linked to P1–P5) and the evidence summary (up to 500 words).

**A finished example (JSS2 English, Enugu State, 52 pupils): assessment plan, lesson 1**

| Lesson | Check (when and how) | Expected misconception | If most pupils are secure… | If some pupils are not… | If most pupils are not… |
| --- | --- | --- | --- | --- | --- |
| 1: main and subordinate clauses | Minute 25: hinge question, 4 sentences, pupils show A–D on fingers | Any clause starting with a capital letter is a main clause | Move on to independent practice | Group them at the front with the teacher for 5 minutes while others start practice | Reteach with two new examples, then a second hinge question |

**How to record it.** Use **Word** for the plans and the assessment plan, because they are read and marked. Turn the page to landscape so the six columns fit.

```howto
app: word
title: Make an assessment plan in Word
file: ske-assign-assessment-plan
---
open | Open **Word** and click **Blank document**.
landscape | The table has six columns, so turn the page sideways first: **Layout → Orientation → Landscape**.
heading Planning Assignment 2: Assessment plan | Type the title and apply **Heading 1**.
line Topic: ________ Class: ________ NERDC reference: ________ | Add a line for the topic, class and curriculum reference.
table Lesson ; Check (when and how) ; Expected misconception ; If most pupils are secure ; If some pupils are not ; If most pupils are not | Click **Insert → Table**, choose **6 columns**, and type these headings.
trow 1 ; Minute 25: hinge question, pupils show A-D on fingers ; Any clause starting with a capital letter is a main clause ; Move on to independent practice ; Small group with teacher for 5 minutes ; Reteach with two new examples, then a second hinge question | Press **Tab** for a new row and fill in lesson 1. This example row shows the level of detail needed.
trow 2 ; ; ; ; ; | Add a row for lesson 2.
trow 3 ; ; ; ; ; | Add a row for lesson 3.
trow End check ; ; ; ; ; | Add a row for the end-of-sequence check.
size 11 | Select the table and set the **Font size** to 11 so it fits the page.
heading Evidence summary (up to 500 words) | Below the table, add this heading. After teaching, write what the checks showed and what you changed.
save | **File → Save As**, *A2 Assessment plan [your name]*.
```

**Check yourself.** Only 10 of 50 pupils answer the hinge question correctly. Which column of your plan do you follow? ("If most pupils are not…")

#### E. The final teaching task: observed lessons, pupil feedback and the evaluation

**What it is.** You plan and teach **two** lessons that are *observed*: an experienced person watches and fills in the lesson observation form. You collect anonymous *pupil feedback* at the end of each lesson. Then you write a *self-reflective evaluation*: an honest, evidence-based account of how your subject knowledge and teaching developed.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Observer | The school-based person who watches and rates your lesson | Your head teacher or head of department |
| Evidence notes | What the observer actually saw and heard | "Teacher asked 6 pupils why 2/4 = 1/2; all explained using strips" |
| Pupil feedback | Pupils' anonymous answers to short questions about the lesson | 31 of 40 circled the happy face for "My teacher explained things clearly" |
| Self-reflective evaluation | Your written analysis of your learning and teaching, with evidence | 2,000–2,500 words covering the five points listed below |
| Tally | Counting answers with marks or numbers | Happy 31, middle 6, sad 3 |

**Why it matters.** This task is worth 50% of the course and shows its central aim: secure subject knowledge, taught well. Planning ahead (booking the observer, preparing feedback slips, tallying results) means you can concentrate on teaching on the day.

**How to do it: nine steps**

1. **Check you are ready** (Checkpoint 4 confirmed: safeguarding passed, both planning assignments passed).
2. **Book your observer** and agree a date. Give them a blank lesson observation form and your lesson plan the day before. Agree with your tutor how they will watch at least one lesson (live, in person or on video).
3. **If you video,** get your school's permission, point the camera at yourself and the board, not pupils' faces, and upload only to the course platform.
4. **Prepare feedback slips:** copy the primary or secondary pupil questions onto small slips, one per pupil, with no names.
5. **Teach lesson 1.** In the last few minutes, read the questions aloud (primary) and collect the slips from the whole class or at least 10 pupils.
6. **Tally the slips** (howto below) and meet your observer within 2 working days to discuss the form.
7. **Teach lesson 2,** acting on the lesson 1 feedback. Collect and tally slips again.
8. **Write the evaluation** using the five headings below.
9. **Build the evidence pack** (guide F) and submit by the end of week 42.

**A plan for the evaluation (2,000–2,500 words)**

| Heading | What to write | About |
| --- | --- | --- |
| 1. My subject knowledge journey | Week 1 audit results, what changed, evidence from the repeat audit, checkpoints and assignments | 400 words |
| 2. Analysis of each lesson | What went well and what did not, using the observation forms, pupil feedback and pupil work; where your explanations were accurate and clear, and where they were not | 900 words |
| 3. Impact on pupils | What pupils learned, and how you know | 400 words |
| 4. Links to evidence | Use P1–P5 to explain your choices and their effects (you can also weave this into sections 2 and 3) | 300 words |
| 5. Next steps | Three specific targets and how you will keep improving | 300 words |

**A finished example (Primary 6, Kano State, 48 pupils): pupil feedback tally, lesson 1**

| Question | Happy | Middle | Sad | Total | % happy |
| --- | --- | --- | --- | --- | --- |
| I knew what we were learning today | 39 | 6 | 3 | 48 | 81 |
| My teacher explained things clearly | 35 | 9 | 4 | 48 | 73 |
| I could ask for help when I was stuck | 22 | 15 | 11 | 48 | 46 |
| I learned something new today | 41 | 5 | 2 | 48 | 85 |

The third row is lowest, so for lesson 2 the teacher plans a clear way for pupils to ask for help (for example, a "help" card on the desk) and checks whether that row improves.

```howto
app: excel
title: Tally pupil feedback in Excel
file: ske-assign-pupil-feedback-tally
---
open | Open **Excel** and click **Blank workbook**.
row A1 Question ; Happy ; Middle ; Sad ; Total ; % happy | Type the six headings across row 1. Secondary teachers can use *Agree* and *Disagree* columns instead.
bold A1:F1 | Select **A1:F1** and press **Ctrl+B**.
fill A1:F1 #FED7AA | Click **Home → Fill Colour** and choose light orange.
width A:A 40 | Make column **A** wide so the questions fit: drag the edge of the **A** column letter to the right.
row A2 I knew what we were learning today ; 39 ; 6 ; 3 ; =SUM(B2:D2) ; =ROUND(B2/E2*100,0) | Type the first question and the number of slips with each face (count the slips into three piles first). In **E2** the SUM formula adds the three counts. In **F2** the formula =ROUND(B2/E2*100,0) gives the happy faces as a percentage of all slips.
row A3 My teacher explained things clearly ; 35 ; 9 ; 4 ; =SUM(B3:D3) ; =ROUND(B3/E3*100,0) | Type the second question, its counts and the same two formulas for row 3.
row A4 I could ask for help when I was stuck ; 22 ; 15 ; 11 ; =SUM(B4:D4) ; =ROUND(B4/E4*100,0) | Type the third question, its counts and the formulas for row 4.
row A5 I learned something new today ; 41 ; 5 ; 2 ; =SUM(B5:D5) ; =ROUND(B5/E5*100,0) | Type the fourth question, its counts and the formulas for row 5. The lowest % shows what to improve in lesson 2.
border A1:F5 | Select **A1:F5** and click **Home → Borders → All Borders**.
save | **File → Save As**, *Pupil feedback lesson 1*. Make a copy for lesson 2. Write the written answers (question 5) in a short list in your evaluation notes, with no names.
```

**Check yourself.** (1) Who should the camera point at if you video your lesson? (Yourself and the board, not pupils' faces.) (2) Within how many days do you discuss the observation with your observer? (2 working days.)

#### F. Keeping your evidence safe, anonymised and organised

**What it is.** *Evidence* is anything that shows what you did and what pupils learned: plans, resources, observation forms, feedback tallies, samples of pupil work, your audit comparison table. An *evidence log* is a list of every item, so nothing is lost and you can find it quickly.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Evidence pack | Everything you submit for the final task, together | Two observation forms, feedback summary, 3–6 work samples per lesson, audit comparison table |
| Pupil work sample | A copy or photo of a pupil's written work | A photo of Pupil C's fractions exercise |
| Anonymise | Remove or cover anything that identifies a pupil | Cover the name with a sticky note before the photo; label it Pupil C |
| Personal data | Information about an identifiable person | A pupil's name, photo of their face, class list |

**Why it matters.** Lost evidence means lost marks. Pupils' work and details are personal data, protected by the Nigeria Data Protection Act 2023: never share them with names on, and never post them on social media or messaging apps. Good habits now protect your pupils and you.

**How to do it: seven steps**

1. **Make one folder for the course,** on your computer, phone or a flash drive, with a sub-folder for each assignment. On paper, use one large envelope per assignment.
2. **Anonymise before you copy.** Cover the pupil's name with paper or a sticky note before you photograph or photocopy the work. Label it with a code: Pupil A, Pupil B.
3. **Keep the key on paper only.** If you need to remember which code is which pupil, write that list on paper and keep it locked away. Never put it in a file you share.
4. **Do not photograph pupils' faces.**
5. **Log every item** the same day (howto below): what it is, which assignment and lesson, where it is saved, and whether it is anonymised.
6. **Back it up** once a week: copy the folder to a second place (a flash drive, or the course platform).
7. **Before you submit,** check the log against the list of what to submit. Upload only to the course platform.

**A finished example (SS1 Mathematics, Lagos State)**

| No. | Date | Assignment | Lesson | Item | Anonymised? | Saved where |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 03/06/27 | Final task | 1 | Lesson plan, quadratic equations | Not needed | Final task folder |
| 2 | 05/06/27 | Final task | 1 | Observation form signed by HOD | Not needed | Final task folder |
| 3 | 05/06/27 | Final task | 1 | Pupil work sample, Pupil C | Yes | Final task folder, photo 3 |
| 4 | 05/06/27 | Final task | 1 | Pupil feedback tally | Yes | Final task folder |

```howto
app: excel
title: Keep an evidence log in Excel
file: ske-assign-evidence-log
---
open | Open **Excel** and click **Blank workbook**.
row A1 No. ; Date ; Assignment ; Lesson ; Item ; Anonymised? ; Saved where | Type the seven headings across row 1.
bold A1:G1 | Select **A1:G1** and press **Ctrl+B**.
fill A1:G1 #A7F3D0 | Click **Home → Fill Colour** and choose a light green.
width A:G 20 | Select columns **A** to **G** and widen them.
dropdown C2:C60 Assignment 1,Assignment 2,Final task | Make *Assignment* a drop-down: select **C2:C60**, **Data → Data Validation**, **Allow: List**, Source *Assignment 1,Assignment 2,Final task*.
dropdown F2:F60 Yes,No,Not needed | Make *Anonymised?* a drop-down with *Yes,No,Not needed*. Anything that shows a pupil must say *Yes* before you submit it.
row A2 1 ; 03/06/27 ; Final task ; 1 ; Lesson plan, quadratic equations ; Not needed ; Final task folder | Type your first item in row 2.
row A3 2 ; 05/06/27 ; Final task ; 1 ; Observation form signed by HOD ; Not needed ; Final task folder | Add the observation form.
row A4 3 ; 05/06/27 ; Final task ; 1 ; Pupil work sample, Pupil C ; Yes ; Final task folder, photo 3 | Add a pupil work sample. Use a code, never the pupil's name.
wrap A1:G60 | Select the table and click **Home → Wrap Text** so long descriptions fit.
border A1:G20 | Click **Home → Borders → All Borders**.
freeze A2 | **View → Freeze Panes → Freeze Top Row** keeps the headings in view.
filter A1:G1 | Click **Data → Filter**. Now you can show only the *Final task* items, or only items marked *No*.
save | **File → Save As**, *Evidence log*. Add a row every time you collect evidence.
```

**Check yourself.** (1) You want to photograph a pupil's exercise book. What do you do first? (Cover the name and label the work with a code, such as Pupil C.) (2) Where do you upload your evidence? (Only to the course platform.)

## Planning Assignment 1: one annotated lesson plan (due end of week 15)

Teachers plan one lesson in their strand and annotate it to show the subject knowledge and teaching decisions behind it. It is worth 15% of the course. The assignment assesses the teacher's planning, not pupils' results.

**Requirements**

- One lesson of 35–80 minutes, from your own timetable, on the topic agreed with your tutor.
- The completed lesson plan template (below).
- Annotations of 1,000–1,500 words explaining why you made each main decision. Refer to at least two ideas from P1 How pupils learn and P2 Subject and curriculum.
- Any resources you will use (slides, worksheets, code files), with your hinge question highlighted.
- *Recommended:* teach the lesson before submitting, and add a post-lesson note of up to 300 words. Teachers who do this gain the credit in criterion 5.

**Lesson plan template**

| Section | What to include |
| --- | --- |
| Context | Class, age, NERDC topic, place in the scheme of work, number of pupils, any pupils with SEND |
| Learning objective | What pupils will know or be able to do by the end, in one sentence |
| Prior knowledge | What pupils must already know, and how you will check it |
| Subject knowledge summary | Your own explanation of the key idea, written as you would explain it to a colleague (150–250 words) |
| Vocabulary | Key Tier 2 and Tier 3 words, with pupil-friendly definitions |
| Misconceptions | At least two expected misconceptions, and how the lesson prevents or reveals each one |
| Lesson sequence | Timed stages: retrieval starter, explanation and modelling (with a worked example), guided practice, hinge question, independent practice, check for understanding |
| Adaptive teaching | How you will support pupils who struggle and stretch those who are secure, without lowering expectations |
| Assessment | How you will know whether the objective has been met |
| Safeguarding and online safety | Any relevant points (e.g. use of devices or online sources) |

## Planning Assignment 1: marking rubric

The tutor marks each criterion at one of four levels, and the score converts to a grade. **Criterion 1 must reach Pass:** an assignment with a subject knowledge error in the plan or explanation cannot pass, whatever its other strengths. The teacher corrects the error and resubmits within two weeks.

| Criterion (weight) | Not yet | Pass | Merit | Distinction |
| --- | --- | --- | --- | --- |
| 1. Subject knowledge (30%) | Contains errors, or the explanation is vague | Accurate throughout; the key idea is explained correctly | Accurate and precise; the explanation shows why, not just how | Expert; links the idea to what comes before and after in the curriculum |
| 2. Misconceptions (20%) | Missing or generic | Two relevant misconceptions, each with a planned response | Misconceptions are specific to the topic and built into the lesson design | The hinge question would reliably separate pupils who understand from those who hold the misconception |
| 3. Lesson design (20%) | Activities with no clear sequence | Clear sequence with a worked example and practice | Small steps, retrieval and faded support are used deliberately | Every stage is justified by evidence about how pupils learn |
| 4. Assessment and adaptation (15%) | No check for understanding | Some checks; basic support for weaker pupils | Checks at key points; support keeps expectations high | Responsive plan: clear decision points for what to do depending on pupils' answers |
| 5. Annotation and reflection (15%) | Describes, but doesn't explain | Explains main decisions | Explains decisions with reference to P1 and P2 | Critical and honest; post-lesson note shows what changed and why |

**Score and grade.** Not yet = 0, Pass = 1, Merit = 2, Distinction = 3 for each criterion. Multiply each by its weight and add them up, giving a score out of 3. Below 1.0 is Not yet; 1.0–1.79 is Pass; 1.8–2.49 is Merit; 2.5 or more is Distinction.

**Feedback.** The tutor returns marks within 10 working days, with one strength and two targets, at least one of them on subject knowledge. The targets go into the teacher's development plan.

## Planning Assignment 2: a three-lesson sequence with an assessment plan (due end of week 24)

Teachers plan three consecutive lessons in their strand and show how assessment shapes the teaching across them. It is worth 15% of the course. Assignment 1 showed one well-planned lesson; this one shows the teacher can build knowledge over time and respond to what pupils show.

**Requirements**

- A sequence overview (one page): the topic, class, NERDC reference, objective for each lesson, and how each lesson builds on the one before.
- Three lesson plans on the Assignment 1 template. Lessons 2 and 3 may be shorter, but every section must be completed.
- An assessment plan: at least one hinge question per lesson, an end-of-sequence check, and "if… then…" decisions for what you will do when pupils have not understood.
- Annotations of 1,500–2,000 words, referring to P1–P5 where relevant, especially P4 Adaptive teaching and P5 Assessment and feedback.
- *Required:* teach the sequence, and include an evidence summary of up to 500 words. Show what the hinge questions and end check revealed, what you changed as a result, and samples of pupil work (anonymised).

**Assessment plan template**

| Lesson | Check (when and how) | Expected misconception | If most pupils are secure… | If some pupils are not… | If most pupils are not… |
| --- | --- | --- | --- | --- | --- |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| End check |  |  |  |  |  |

## Planning Assignment 2: marking rubric

The levels, scoring and grade boundaries are the same as for Assignment 1. **Criterion 1 must reach Pass.**

| Criterion (weight) | Not yet | Pass | Merit | Distinction |
| --- | --- | --- | --- | --- |
| 1. Subject knowledge (25%) | Errors in the plans or explanations | Accurate throughout | Accurate and precise, with explanations of why | Expert; shows how the sequence fits the wider curriculum |
| 2. Sequencing and coherence (20%) | Three unconnected lessons | Each lesson builds on the last | Prerequisites are planned; key ideas are revisited and deepened | Sequence reflects a clear model of how understanding develops in this topic |
| 3. Assessment plan (25%) | Checks are missing or vague | A hinge question in each lesson and an end check | Questions are designed to diagnose specific misconceptions, with clear decisions | Assessment drives the sequence; the evidence shows the plan was changed in response |
| 4. Adaptive teaching (15%) | No adaptation, or lowered expectations | Support for pupils who struggle | Support and stretch keep the same ambitious goal | Adaptations are precise, pupil-specific and evaluated |
| 5. Annotation and evidence (15%) | Describes, but doesn't explain | Explains decisions; evidence summary included | Uses P1–P5 to justify decisions; pupil work is analysed | Critical evaluation of impact, with clear next steps |

**Feedback** is returned within 10 working days, with one strength and two targets. The targets feed the teacher's preparation for the final observed lessons.

## Final teaching task (weeks 34–42)

Teachers plan, teach and evaluate two observed lessons in their new or strengthened subject. The task is worth 50% of the course, and shows the programme's central outcome: secure subject knowledge, delivered effectively. It assesses the teacher, using pupils' responses as evidence.

**Before you start.** You must have been confirmed ready at Checkpoint 4: safeguarding passed, Planning Assignments 1 and 2 passed, no unit still rated priority, and the observation arrangements confirmed.

**What you submit**

| Component | Requirements |
| --- | --- |
| 1. Two lesson plans | On the Assignment 1 template, with resources and hinge questions. The two lessons must cover different units of your strand, or different classes or ages |
| 2. Two observed lessons | Each observed by a school-based observer (head teacher, head of department or experienced colleague) using the lesson observation form. Your tutor also watches at least one: live online, in person, or on video |
| 3. Pupil feedback | Collected at the end of each lesson using the pupil questions on the observation form, anonymously, from the whole class or at least 10 pupils |
| 4. Evidence pack | Both completed observation forms; a summary of pupil feedback; 3–6 samples of pupil work per lesson (anonymised); your audit comparison table from Session 11 |
| 5. Self-reflective evaluation | 2,000–2,500 words (see below) |

**The self-reflective evaluation must cover**

1. **Your subject knowledge journey:** where you started (week 1 audit), what changed, and the evidence (repeat audit, checkpoints, assignments).
2. **Analysis of each lesson:** what went well and what didn't, using the observation forms, pupil feedback and pupil work. Be specific about subject knowledge: where your explanations were accurate and clear, and where they were not.
3. **Impact on pupils:** what pupils learned, and how you know.
4. **Links to evidence:** use the core modules (P1–P5) to explain your choices and their effects.
5. **Next steps:** three specific targets for your continued development, and how you will keep improving your subject teaching after the course.

**Timeline**

| Weeks | Activity |
| --- | --- |
| 34–37 | Teach and evaluate observed lesson 1; feedback discussion with the observer within 2 days |
| 38–40 | Teach and evaluate observed lesson 2, acting on the lesson 1 feedback |
| 41–42 | Write the evaluation; submit the full evidence pack by the end of week 42 |

**Video, consent and safeguarding.** Video only with your school's permission and in line with its policy. Point the camera at yourself and the board, not at pupils' faces. Upload only to the course platform, never to social media or messaging apps. Recordings are deleted once your result is confirmed.

## Lesson observation form

The observer completes one form per lesson and discusses it with the teacher within 2 working days. Rate each area at one of four levels: **Not yet**, **Pass**, **Merit** or **Distinction** (the same levels as the rubrics). Write evidence notes, meaning what you saw and heard, not general impressions.

**Lesson details**

| Item | Details |
| --- | --- |
| Teacher |  |
| School |  |
| Strand and pathway |  |
| Class and number of pupils |  |
| Topic (NERDC reference) |  |
| Date and time |  |
| Observer name and role |  |
| Observation mode | In person / live online / video |

**Observation record**

| Area | What to look for | Rating | Evidence notes |
| --- | --- | --- | --- |
| 1. Subject knowledge | Accurate content, precise vocabulary, confident answers to pupils' questions, no errors |  |  |
| 2. Explanation and modelling | New content in small steps, linked to prior knowledge; clear worked example or modelling; thinking aloud |  |  |
| 3. Questioning and checking understanding | Questions to the whole class; thinking time; a hinge question; the teacher acts on what pupils show |  |  |
| 4. Misconceptions | Expected misconceptions anticipated, revealed and addressed accurately |  |  |
| 5. Practice and engagement | Enough well-designed practice; most pupils working and thinking for most of the lesson |  |  |
| 6. Adaptive teaching | Support and stretch without lowering expectations; pupils with SEND included |  |  |
| 7. Climate and safety | Calm, respectful classroom where mistakes are part of learning; safe use of equipment and technology |  |  |

**Summary**

| Item | Observer's comments |
| --- | --- |
| Two main strengths |  |
| Two targets for the next lesson |  |
| Any concerns (including safeguarding) | Safeguarding concerns are reported to the school's DSL immediately, not only written here |
| Observer signature and date |  |
| Teacher signature and date |  |

### Pupil feedback questions

Pupils answer anonymously at the end of the lesson. Read the questions aloud for younger pupils.

**Primary version** (pupils circle a happy, middle or sad face):

1. I knew what we were learning today.
2. My teacher explained things clearly.
3. I could ask for help when I was stuck.
4. I learned something new today.
5. One thing I learned today was: \_\_\_\_\_\_

**Secondary version** (strongly agree / agree / disagree / strongly disagree):

1. I understood what we were trying to learn.
2. The teacher's explanations and examples were clear.
3. The questions and tasks made me think.
4. I could get help when I needed it.
5. I can now do something I could not do before the lesson.
6. What helped you learn most today? \_\_\_\_\_\_
7. What would have helped you learn more? \_\_\_\_\_\_

## Final teaching task: marking rubric

The tutor marks the whole evidence pack, drawing on both observation forms, the pupil feedback and the evaluation. The levels, scoring method and grade boundaries are the same as for the planning assignments. **Criterion 1 must reach Pass in both lessons.** A subject knowledge error that goes uncorrected in a lesson means the task cannot pass.

| Criterion (weight) | Not yet | Pass | Merit | Distinction |
| --- | --- | --- | --- | --- |
| 1. Subject knowledge in planning and teaching (30%) | Errors in a plan or lesson, or explanations that confuse pupils | Accurate throughout both lessons; pupils' questions answered correctly | Precise and confident; explains why, not just how; misconceptions handled accurately | Expert command; connects ideas across the curriculum; makes difficult ideas clear |
| 2. Quality of teaching (20%) | Unclear explanations; little modelling or checking | Clear explanation and modelling, with checks for understanding | Small steps, worked examples, whole-class questioning and practice used well together | Consistently high-quality teaching in which every part of the lesson serves the learning |
| 3. Assessment and responsiveness (15%) | No checks, or checks ignored | Hinge questions used; some response to pupils' answers | The teacher adapts in the moment based on what pupils show | Assessment visibly drives the lesson; lesson 2 shows clear learning from lesson 1 |
| 4. Adaptive teaching and climate (10%) | Some pupils excluded, or expectations lowered | Support for pupils who struggle; a safe, orderly climate | Support and stretch keep the same ambitious goal; pupils with SEND fully included | Every pupil is challenged and supported; an exceptionally positive learning culture |
| 5. Self-reflective evaluation (25%) | Descriptive; little evidence | Honest analysis using the observations, pupil feedback and audit results | Critical analysis linked to P1–P5; clear evidence of impact on pupils | Insightful, evidence-rich evaluation; precise next steps; shows a commitment to keep developing |

**Scoring.** Not yet = 0, Pass = 1, Merit = 2, Distinction = 3 for each criterion, multiplied by its weight and added up (out of 3). Below 1.0 is Not yet; 1.0–1.79 is Pass; 1.8–2.49 is Merit; 2.5 or more is Distinction. Criteria 1–4 are judged across both lessons, with lesson 2 given more weight where the two differ.

**Resubmission.** A teacher who does not pass may resubmit once within 6 weeks: one new observed lesson and a revised evaluation. The final task grade is then capped at Pass.

## Overall course grade

| Component | Weight | Requirement |
| --- | --- | --- |
| Safeguarding assessment | — | Must pass (quiz 80%+ and flowchart) |
| Checkpoints 1–4 | 20% | Average percentage score across the four checkpoints |
| Planning Assignment 1 | 15% | Must pass; subject knowledge criterion at Pass or above |
| Planning Assignment 2 | 15% | Must pass; subject knowledge criterion at Pass or above |
| Final teaching task | 50% | Must pass; subject knowledge criterion at Pass or above |

**Converting to a course grade.** The checkpoint average converts to the 0–3 scale: below 50% = 0, 50–64% = 1, 65–79% = 2, 80% or more = 3. Each component's 0–3 score is multiplied by its weight and added up. The overall grade uses the same boundaries: **Pass** 1.0–1.79, **Merit** 1.8–2.49, **Distinction** 2.5 or more.

**Certificate.** Teachers who pass receive a certificate naming their strand (Mathematics, Literacy or Digital Literacy), pathway (primary or secondary), grade, and study hours (about 220 plus the final task). It also notes the leadership modules if completed, and TRCN MCPD credit points once accreditation is granted.
