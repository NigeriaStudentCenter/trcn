# Session 8 Guide: Unit 7 and Planning Assignment 2 (weeks 22–24)

## Session overview

Session 8 runs over weeks 22–24 and takes about 20 hours. Teachers study unit 7, then teach their Planning Assignment 2 sequence and submit it at the end of week 24. There is no new core module this session, so the time goes on teaching and collecting evidence.

**Objectives.** By the end of Session 8 you will:

1. Have secure subject knowledge of your strand's seventh unit.
2. Have taught a three-lesson sequence, adapting it in response to assessment.
3. Have submitted Planning Assignment 2 with evidence of pupils' learning.

**Time plan**

| Part | Activity | Hours | Week |
| --- | --- | --- | --- |
| A | Subject unit 7: study (4 h), practice (3 h), teaching task (3 h) | 10 | 22–23 |
| B | Planning Assignment 2: finalise plans (2 h), teach and collect evidence (3 h), write the annotations and evidence summary (5 h) | 10 | 22–24 |
|  | **Total** | **20** |  |

The unit 7 teaching task can be one of the lessons in your Assignment 2 sequence if the topics match. Agree this with your tutor.

## Start here: the basics, step by step

This part assumes you have never done these tasks before. Each guide explains **what** the task is, **why** it matters, **how** to do it step by step, and shows a **finished example**. Guides A, B and C teach the subject basics behind unit 7: read the one for your strand (Maths, Literacy or Digital Literacy). Guides D, E and F take you through Planning Assignment 2, and are for everyone. You can do every task on paper; the Word and Excel guides show the computer version, with an animation you can play and a template you can download.

#### A. Maths (unit A7): statistics and probability, and a class data investigation

**What it is.** *Statistics* is collecting information (data), organising it, and using it to answer a question. *Probability* is how likely something is to happen, on a scale from impossible (0) to certain (1). In the teaching task, the class asks a question, collects its own data, shows it in a chart and explains what it found.

**Words to know**

| Word | Plain meaning | School example |
| --- | --- | --- |
| Data | Facts or numbers collected to answer a question | How each pupil travels to school |
| Tally | Marks in groups of five to count as you go | IIII for four; a fifth line drawn across makes a "gate" of five: ~~IIII~~ |
| Frequency | How many times something happens | 12 pupils walk to school |
| Mean | Add all the values and divide by how many there are | The "fair share" average |
| Median | The middle value when the data is put in order | The middle pupil in a line from shortest to tallest |
| Mode | The value that appears most often | The most common shoe size |
| Range | Biggest value minus smallest value: how spread out the data is | 40 minutes − 5 minutes = 35 minutes |
| Probability | How likely an event is, from 0 (impossible) to 1 (certain) | Getting a head when tossing a coin: ½ |

**The basics you must be able to explain**

1. **The statistics cycle.** Ask a question → collect data → represent it (table or chart) → interpret it (what does it tell us?) → often, ask a new question.
2. **The three averages, with one data set.** Eleven pupils in Primary 6 said how many minutes it takes them to get to school: 5, 10, 10, 15, 20, 10, 25, 30, 15, 10, 40.
   - Put them in order first: 5, 10, 10, 10, 10, 15, 15, 20, 25, 30, 40.
   - **Mean:** total 190 ÷ 11 pupils = about 17.3 minutes.
   - **Median:** the 6th value of 11 (the middle one) = 15 minutes.
   - **Mode:** 10 minutes (appears four times). The mode is the *value*, 10, not the *count*, 4.
   - **Range:** 40 − 5 = 35 minutes.
   - One pupil who lives far away (40 minutes) pulls the mean up, but does not change the median. That is why the median is often better for data with one very large value.
3. **Charts.** A *pictogram* uses pictures (one picture = 2 pupils). A *bar chart* has bars of equal width, with gaps, for categories (walk, keke, okada, bus, car). A *line graph* shows change over time (rainfall each month). A *pie chart* shows parts of a whole.
4. **Probability.** If all outcomes are equally likely, probability = number of ways it can happen ÷ total number of outcomes. A fair die: P(6) = 1 ÷ 6. A bag with 3 red and 7 blue bottle tops: P(red) = 3 ÷ 10.
5. **Experiment and theory.** Toss a coin 10 times and you may get 7 heads. Toss it 1,000 times and the proportion of heads gets close to ½. The coin has no memory: after five heads, the next toss is still ½.
6. **Secondary basics.** Grouped data goes in class intervals (0–9, 10–19…). On a histogram with unequal widths, the *area* of a bar shows the frequency. Quartiles split ordered data into four equal parts; the interquartile range (upper quartile − lower quartile) measures the spread of the middle half. For two events that overlap, P(A or B) = P(A) + P(B) − P(A and B).

**Why it matters.** Pupils meet statistics in news, prices and health information every day, and BECE, WAEC and NECO papers always include it. Collecting their own data makes averages meaningful. Probability experiments challenge beliefs like "6 is the hardest number to roll", which can lead to poor decisions about betting and risk later in life.

**How to teach a class data investigation: six steps**

1. **Agree a question** that pupils care about and can answer in class: "How do we travel to school?" or "How long does it take us to get to school?"
2. **Plan how to collect.** A show of hands with a tally on the board works for 50 pupils.
3. **Collect** the data and record it in a frequency table.
4. **Represent** it: pupils draw a bar chart or pictogram in their books.
5. **Interpret**: "Which is most common? What is the range? What surprised you?"
6. **Ask a new question**: "Would the answer be the same in the dry season and the rainy season?"

**A finished example (Primary 6, public primary school, Jos, Plateau State, 48 pupils)**

| How we travel to school | Tally | Frequency |
| --- | --- | --- |
| Walk | ~~IIII~~ ~~IIII~~ ~~IIII~~ ~~IIII~~ ~~IIII~~ | 25 |
| Okada (motorcycle) | ~~IIII~~ ~~IIII~~ | 10 |
| Keke (tricycle) | ~~IIII~~ II | 7 |
| School bus or car | IIII | 4 |
| Other | II | 2 |
| **Total** | | **48** |

*Interpretation written by pupils:* "Walking is the mode. More than half of us walk. Only 4 come by bus or car."

**Recording it in Excel.** Excel works out all three averages and the range instantly, so you can check your pupils' answers and your own practice set.

```howto
app: excel
title: Find the averages and range of class data in Excel
file: ske-s8-class-data-averages
---
open | Open **Excel** and click **Blank workbook**.
type A1 Minutes to get to school (one pupil per cell) | In **A1** type a heading that says what the data is.
bold A1 | Click **A1** and press **Ctrl+B**.
row A2 5 ; 10 ; 10 ; 15 ; 20 ; 10 ; 25 ; 30 ; 15 ; 10 ; 40 | In row 2 type the 11 values, one per cell from **A2 to K2**, pressing **Tab** after each. They do not need to be in order.
row A4 Mean ; Median ; Mode ; Range | In **A4 to D4** type the four headings.
bold A4:D4 | Select **A4 to D4** and press **Ctrl+B**.
fill A4:D4 #FDE68A | Give the headings a light yellow fill: **Home → Fill Colour**.
type A5 =ROUND(AVERAGE(A2:K2),1) | In **A5** type `=ROUND(AVERAGE(A2:K2),1)`. AVERAGE finds the mean, and ROUND gives one decimal place (17.3).
type B5 =MEDIAN(A2:K2) | In **B5** type `=MEDIAN(A2:K2)`. Excel puts the values in order and finds the middle one (15).
type C5 =MODE(A2:K2) | In **C5** type `=MODE(A2:K2)`. It finds the most common value (10).
type D5 =MAX(A2:K2)-MIN(A2:K2) | In **D5** type `=MAX(A2:K2)-MIN(A2:K2)`: the biggest value minus the smallest (35).
width A:K 10 | Select columns **A to K** and set a comfortable width.
border A4:D5 | Select **A4 to D5** and click **Home → Borders → All Borders**.
save | **File → Save As**, *Class data averages*. Type new values in row 2 for any new data set.
```

**Check yourself.** (1) Data: 3, 7, 7, 8, 10. What are the mode, median and range? (Mode 7; median 7; range 7.) (2) A pupil says "after four heads, tails is more likely". Is that right? (No: each toss is still ½.)

#### B. Literacy (unit B7): literature basics, book talk and the analytical paragraph

**What it is.** *Literature* is stories, poems and plays written with care for their language and meaning. At primary level, you choose good books, read them aloud well and lead *book talk*: a guided class conversation about a book. At secondary level, you teach pupils to *analyse*: to explain how a writer's choices create meaning and effect, with evidence.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Character | A person (or animal) in a story | Chike, the boy in Chinua Achebe's *Chike and the River* |
| Setting | Where and when the story happens | The town of Onitsha, on the River Niger |
| Theme | A big idea the text explores | Courage; growing up; greed |
| Narrator | The voice telling the story (not the same as the author) | "I" in a first-person story |
| Imagery | Words that create a picture in the reader's mind | "The dust swallowed the road" |
| Book talk | A class conversation about likes, puzzles and patterns in a book | "What surprised you? What does it remind you of?" |
| Analytical paragraph | A paragraph that makes a point, quotes evidence and explains its effect | Point, Evidence, Analysis (PEA) |

**The basics you must be able to explain**

1. **Choosing books.** Pick books with rich language, a story worth talking about and pictures that add meaning. Include Nigerian and other African writers so pupils see their own world in books.
2. **Reading aloud well.** Read the book yourself first. Change your voice for characters, slow down at exciting moments, pause for pupils to predict, and show the pictures.
3. **Book talk.** Ask open questions: "What did you like? What puzzled you? Did you notice any patterns? What does it remind you of?" Accept different answers if pupils give a reason from the book.
4. **Analysis is not retelling.** Retelling says *what happens*. Analysis says *how and why the writer shows it*.
5. **Naming a technique is not enough.** "This is personification" is only the start. Say what effect it has and why the writer used it here.
6. **Writer, narrator, character.** A character's opinion is not necessarily the author's opinion.

**A worked analytical paragraph (secondary).** Short passage: *"The harmattan wind crept through the broken louvres, and Mama Nkechi pulled her wrapper tighter. Outside, the dust swallowed the road."*

| Move | Sentence |
| --- | --- |
| Point | The writer presents the harmattan as a threatening force that invades the family's home. |
| Evidence | The wind "crept through the broken louvres", and "the dust swallowed the road". |
| Analysis of effect | The verb "crept" personifies the wind as something sly and unwelcome, and "swallowed" suggests the road has been eaten up, so the outside world feels lost. |
| Link to theme or context | The "broken louvres" hint at poverty: the family cannot keep the cold out, so the weather also reveals their hardship. |

**Why it matters.** Book talk builds a love of reading, which strongly supports pupils' progress in every subject. In WAEC and NECO Literature-in-English, essays that only retell the plot score poorly; examiners reward analysis supported by evidence.

**How to plan a read-aloud and book-talk session (primary): five steps**

1. **Choose the book** and read it yourself twice.
2. **Mark three stopping points** where pupils can predict or react.
3. **Write four book-talk questions**: one each on likes, puzzles, patterns and connections.
4. **Read aloud** with expression, showing the pictures (walk around if the class is large).
5. **Talk.** Pairs discuss each question first, then share with the class. Write key ideas on the board.

**How to teach the analytical paragraph (secondary): five steps**

1. **Choose a short extract** from a set text you teach (8–12 lines).
2. **Model live.** Write a PEA paragraph on the board, saying your thinking aloud.
3. **Annotate** your paragraph: label each move (Point, Evidence, Analysis, Link).
4. **Pupils write** their own paragraph on a different quotation.
5. **Check** with a partner: "Have I explained the *effect*, not just named the technique?"

**A finished example (Primary 3, public primary school, Owerri, Imo State, 40 pupils)**

| Stage | What happens |
| --- | --- |
| Before reading | Show the cover. "What do you think this story is about?" |
| Stop 1 | After the main character has a problem: "What would you do?" |
| Stop 2 | Before the ending: "How do you think it will end? Why?" |
| Book talk | Likes: "My favourite part was…"; Puzzles: "I didn't understand why…"; Patterns: "Something that happened more than once…"; Connections: "This reminds me of…" |
| After | Pupils draw their favourite part and write one sentence explaining why |

```howto
app: word
title: Plan a read-aloud and book-talk session in Word
file: ske-s8-book-talk-plan
---
open | Open **Word** and click **Blank document**.
heading Read-aloud and book-talk plan | Type the title and apply **Home → Heading 1**.
line Book: ________ Author: ________ Class: ________ Date: ________ | Type the details line with blanks.
para Why I chose this book: ________ | Write one sentence on why this book is worth reading together.
table Stage ; What I will say or do ; Page | Click **Insert → Table**, choose **3 columns**, and type the headings.
trow Before reading ; Show the cover. Ask: what do you think this story is about? ; Cover | Press **Tab** for a new row and fill in the first stage.
trow Stop 1 ; Ask: what would you do? ; ________ | Add the first stopping point and its page number.
trow Stop 2 ; Ask: how do you think it will end? Why? ; ________ | Add the second stopping point.
trow Book talk: likes ; What was your favourite part? ; | Add the first book-talk question.
trow Book talk: puzzles ; Was there anything that puzzled you? ; | Add the second.
trow Book talk: patterns ; Did anything happen more than once? ; | Add the third.
trow Book talk: connections ; What does this story remind you of? ; | Add the fourth.
trow After reading ; Draw your favourite part and write one sentence about it ; | Add the follow-up activity.
save | **File → Save As**, *Book-talk plan*. Print it and keep it inside the book.
```

```howto
app: word
title: Annotate a model analytical paragraph in Word
file: ske-s8-analytical-paragraph
---
open | Open **Word** and click **Blank document**.
heading Model analytical paragraph | Type the title and apply **Heading 1**.
line Text: ________ Extract (page or lines): ________ | Type the details line.
para Question: How does the writer present the harmattan? | Type the essay question the paragraph answers.
table Move ; My sentence ; What this move does | Click **Insert → Table** and choose **3 columns**. Type the headings.
trow Point ; The writer presents the harmattan as a threatening force that invades the family's home. ; Answers the question directly | Fill in the Point row.
trow Evidence ; The wind "crept through the broken louvres". ; A short quotation, embedded in the sentence | Fill in the Evidence row.
trow Analysis of effect ; The verb "crept" personifies the wind as sly and unwelcome. ; Explains how the word creates an effect on the reader | Fill in the Analysis row. This is the most important move.
trow Link ; The broken louvres hint at the family's poverty. ; Links to a theme or context | Fill in the Link row.
para Check: Have I explained the effect, not just named the technique? | Under the table, add the self-check question for pupils.
bold | Make the check question bold: select it and press **Ctrl+B**.
save | **File → Save As**, *Analytical paragraph model*. Use it to model live, then share it with pupils.
```

**Check yourself.** (1) "In this chapter, Okonkwo goes to the farm." Is that analysis? (No: it is retelling.) (2) What must follow "This is a metaphor"? (What effect it has, and why the writer chose it.)

#### C. Digital Literacy (unit C7): online safety and cybersecurity, and teaching pupils how to report

**What it is.** *Online safety* is behaving in ways that protect you and others on the internet: guarding personal information, being kind, and telling a trusted adult when something worries you. *Cybersecurity* is protecting devices, accounts and data from attack.

**Safeguarding first.** Online safety lessons can lead a pupil to tell you something worrying. Before you teach this unit, re-read Safeguarding units S3 and S5, and know your Designated Safeguarding Lead (DSL). If a pupil discloses, follow S3: listen calmly, do not ask leading questions, never promise to keep it secret, write down the pupil's own words, and tell the DSL the same day. If you learn that an image of a pupil is being shared, do not view, copy, forward or delete it: report to the DSL straight away (S5). Do not investigate yourself.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Personal information | Facts that identify you or where to find you | Full name, home address, school, phone number, photos in school uniform |
| Digital footprint | Everything you leave online, which others can find later | Posts, comments, photos, tags |
| Privacy settings | Choices that control who sees what you post | Setting a profile to "contacts only" |
| Phishing | A fake message that tricks you into giving passwords, money or details | An SMS saying "Your BVN is blocked, click this link" |
| Malware | Harmful software that damages a device or steals data | A "free game" that steals contacts |
| Multi-factor authentication (MFA) | A second check, such as a code sent to your phone, as well as the password | A one-time code (OTP) to approve a bank transfer |
| Social engineering | Tricking a person, not hacking a machine | A caller pretending to be from the bank |

**The basics you must be able to explain**

1. **Most attacks target people, not machines.** That is why we teach behaviour: *pause, check, report*.
2. **Spot phishing.** Warning signs: urgency ("within 24 hours"), threats ("your account will be closed"), offers too good to be true ("you have won ₦500,000"), requests for a PIN, password or OTP, spelling mistakes, and links that do not match the real organisation. Banks do not ask for your PIN or OTP.
3. **Strong passwords.** Long is strong: three random words plus a number (*MangoRadioCloud47*). Never reuse the same password; turn on MFA where you can.
4. **The padlock (https)** means the connection is encrypted. It does **not** mean the website is honest.
5. **Once shared, it is out of your control.** Screenshots and forwards mean a deleted post may still exist.
6. **The law (secondary).** The Nigeria Data Protection Act 2023 protects people's personal data. The Cybercrimes Act 2015 makes online fraud, cyberstalking and similar acts crimes.
7. **For primary pupils:** keep personal information private, be kind online, and *tell a trusted adult* about anything that worries you.

**Why it matters.** Nigerian children increasingly use phones, often shared with family, and meet scams, cyberbullying and strangers online. Teachers are often the first trusted adult a child tells. A clear lesson, with a clear reporting route, protects pupils.

**How to teach an online safety lesson with scenarios: six steps**

1. **Write three short, anonymised scenarios** (no real pupils, names or events from your school).
2. **Start by saying who pupils can talk to**: you, the class teacher, the DSL (by name), a parent or carer.
3. **Read each scenario.** In pairs, pupils answer: "What is the risk? What should the person do? Who should they tell?"
4. **Share and agree** one safe action for each scenario.
5. **Agree class rules** (primary: the charter below) or a phishing guide (secondary).
6. **End by repeating the reporting route.** If any pupil tells you something worrying afterwards, follow S3 and tell the DSL the same day.

**A finished example: primary class online safety charter (Primary 5, Port Harcourt, Rivers State)**

| Our rule | Why |
| --- | --- |
| 1. We keep our full name, address, school and phone number private online. | Strangers can use them to find us. |
| 2. We only talk online to people we know in real life. | People online may not be who they say they are. |
| 3. We are kind online, and we do not share mean messages or photos. | Words and pictures online can hurt, and they stay. |
| 4. We ask before we post a photo of someone else. | It is their picture and their choice. |
| 5. If anything online worries us, we tell a trusted adult. | Adults can help. Telling is never "getting into trouble". |

**A finished example: secondary phishing analysis (SS1, Abuja, FCT)**

| Message | Warning signs | What to do |
| --- | --- | --- |
| SMS: "Your BVN has been blocked. Click ________ within 24 hours to restore it." | Urgency; threat; unknown link; banks do not text links for this | Do not click. Contact the bank through its official app or branch |
| WhatsApp: "Congratulations! You won ₦500,000 in a promo. Send ₦5,000 to claim." | Too good to be true; you never entered; asks you to pay first | Delete and block. Tell an adult |
| Email from "Schooi Admin": "Your password expires today. Log in here." | Misspelt sender; urgency; login link | Do not log in from the link. Report to the ICT teacher |

```howto
app: word
title: Make a class online safety charter in Word
file: ske-s8-online-safety-charter
---
open | Open **Word** and click **Blank document**.
heading OUR CLASS ONLINE SAFETY CHARTER | Type the title and apply **Home → Heading 1**.
center | Click **Home → Centre** to put the title in the middle.
table Our rule ; Why | Click **Insert → Table** and choose **2 columns**. Type the headings.
trow 1. We keep our full name, address, school and phone number private online. ; Strangers can use them to find us. | Press **Tab** for a new row and type the first rule, in pupils' own words.
trow 2. We only talk online to people we know in real life. ; People online may not be who they say they are. | Add the second rule.
trow 3. We are kind online. ; Words and pictures online can hurt, and they stay. | Add the third rule.
trow 4. We ask before we post a photo of someone else. ; It is their picture and their choice. | Add the fourth rule.
trow 5. If anything online worries us, we tell a trusted adult. ; Adults can help. Telling is never getting into trouble. | Add the fifth rule. This one must always be there.
para Trusted adults in our school: Class teacher ________ and DSL ________ | Under the table, write the names of the people pupils can tell.
size 16 | Select everything and set **Font size** to 16 so it can be read from the back of the class.
para Signed by the class: ________ | Add a line for pupils to sign.
save | **File → Save As**, *Online safety charter*. Print it, sign it together and display it.
```

```howto
app: word
title: Write a phishing warning-signs guide in Word
file: ske-s8-phishing-guide
---
open | Open **Word** and click **Blank document**.
heading Spot the scam: a guide for students | Type the title and apply **Heading 1**.
para Pause. Check. Report. Most scams try to rush you. | Type the key message under the title.
bullet Urgency or threats: within 24 hours, your account will be closed | Click **Home → Bullets** and list the first warning sign.
bullet Prizes you never entered for, or requests to pay first | Add the next sign.
bullet Requests for your PIN, password or OTP. Banks never ask for these. | Add the next sign.
bullet Misspelt names and strange links | Add the last sign.
table Message ; Warning signs ; What to do | Insert a **3-column table** for worked examples.
trow BVN blocked SMS with a link ; Urgency, threat, unknown link ; Do not click. Contact the bank through its official app or branch | Add the first example.
trow WhatsApp prize, pay ₦5,000 to claim ; Too good to be true, pay first ; Delete, block and tell an adult | Add the second example.
trow Email from Schooi Admin asking you to log in ; Misspelt sender, urgency ; Report to the ICT teacher | Add the third example.
para If a message or contact online upsets or worries you, tell a trusted adult or the DSL. | End with the reporting route.
save | **File → Save As**, *Phishing guide*. Print copies for the class.
```

**Check yourself.** (1) Does the padlock in the address bar prove a website is honest? (No: it only shows the connection is encrypted.) (2) After an online safety lesson, a pupil tells you someone online asked them to keep a secret and send photos. What do you do? (Listen, do not promise secrecy, write down their words and tell the DSL the same day; do not ask to see any images.)

#### D. Finalising your three lesson plans and the assessment plan (Planning Assignment 2, step 1)

**What it is.** You turn your agreed outline (from Session 7) into **three full lesson plans** on the Assignment 1 template, plus one **assessment plan** that shows where you will check understanding and what you will do with the results.

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Lesson plan | A written plan of one lesson: aim, steps, timings, checks | The Assignment 1 template with ten sections |
| Assessment plan | A table showing each check and the decision you will make after it | "If most are secure, move on; if not, reteach with squares" |
| "If… then…" decision | A plan made in advance for each possible result | If fewer than 20 of 45 get it right, then reteach the whole class |
| Adaptive teaching | Changing support so all pupils can reach the same goal | Extra squared-paper help for one group; a harder problem for another |

**Why it matters.** Criterion 3 of the rubric (25%) marks the assessment plan. Questions that diagnose specific misconceptions, with clear decisions, reach Merit. Deciding in advance means you act quickly in the lesson instead of guessing.

**How to do it: six steps**

1. **Read your tutor's comments** on your outline and change the plan where they suggest.
2. **Write lesson 1 in full** on the template: context, objective, prior knowledge, subject knowledge summary, vocabulary, misconceptions, timed lesson sequence, adaptive teaching, assessment, safeguarding.
3. **Write lessons 2 and 3.** They may be shorter, but fill in every section.
4. **Write each hinge question** with its four options (see Session 7, guide D).
5. **Fill in the assessment plan**: for each check, what you will do if most pupils are secure, if some are not, and if most are not.
6. **Check** that lesson 2 uses lesson 1, and lesson 3 uses lesson 2.

**A finished example: assessment plan (Primary 5, Ibadan, Oyo State: area)**

| Lesson | Check (when and how) | Expected misconception | If most pupils are secure… | If some pupils are not… | If most pupils are not… |
| --- | --- | --- | --- | --- | --- |
| 1 | Hinge question at 25 min, cards A–D | Counting the edge instead of inside | Move on to larger shapes | Small group shades squares with me | Reteach with a shaded grid on the board |
| 2 | Hinge question at 20 min, mini-whiteboards | Adding the sides | Move on to word problems | Small group counts rows on squared paper | Whole class repeats rows-of-squares activity |
| 3 | Hinge question at 25 min, fingers 1–4 | Forgetting to halve | Extension: compound shapes | Paper-cutting with me | Reteach with paper rectangles cut in half |
| End check | Five questions, last 10 min of lesson 3 | Mixing area and perimeter | Plan next topic | Fix-it task next lesson | Reteach the most common error before moving on |

```howto
app: word
title: Write the Assignment 2 assessment plan in Word
file: ske-s8-assessment-plan
---
open | Open **Word** and click **Blank document**.
landscape | Turn the page sideways so the six columns fit: **Layout → Orientation → Landscape**.
heading Planning Assignment 2: assessment plan | Type the title and apply **Heading 1**.
line Topic: ________ Class: ________ Number of pupils: ________ | Type the details line.
table Lesson ; Check (when and how) ; Expected misconception ; If most pupils are secure ; If some pupils are not ; If most pupils are not | Click **Insert → Table**, choose **6 columns**, and type the headings.
trow 1 ; Hinge question at 25 min, cards A–D ; Counting the edge instead of inside ; Move on to larger shapes ; Small group shades squares with me ; Reteach with a shaded grid | Press **Tab** for a new row and fill in lesson 1.
trow 2 ; Hinge question at 20 min, mini-whiteboards ; Adding the sides ; Move on to word problems ; Small group counts rows ; Whole class repeats rows activity | Fill in lesson 2.
trow 3 ; Hinge question at 25 min, fingers 1–4 ; Forgetting to halve ; Extension: compound shapes ; Paper-cutting with me ; Reteach with paper rectangles | Fill in lesson 3.
trow End check ; Five questions, last 10 min of lesson 3 ; Mixing area and perimeter ; Plan next topic ; Fix-it task next lesson ; Reteach the most common error | Fill in the end-of-sequence check.
para Secure means: at least ________ of ________ pupils choose the correct option. | Under the table, write the number you will count as "most pupils".
save | **File → Save As**, *Assignment 2 assessment plan*.
```

```howto
app: word
title: Set up the lesson plan template in Word
file: ske-s8-lesson-plan-template
---
open | Open **Word** and click **Blank document**.
heading Lesson plan: lesson ___ of 3 | Type the title and apply **Heading 1**. Make one copy for each lesson.
table Section ; My plan | Click **Insert → Table** and choose **2 columns**. Type the headings.
trow Context ; Class, age, NERDC topic, place in the scheme of work, number of pupils, any pupils with SEND | Press **Tab** for a new row. Replace the hint with your details.
trow Learning objective ; One sentence: what pupils will know or be able to do | Add the objective row.
trow Prior knowledge ; What pupils must already know, and how I will check it | Add prior knowledge.
trow Subject knowledge summary ; My own explanation of the key idea (150–250 words) | Add the subject knowledge summary.
trow Vocabulary ; Key words with pupil-friendly meanings | Add vocabulary.
trow Misconceptions ; At least two, and how the lesson prevents or reveals each | Add misconceptions.
trow Lesson sequence ; Timed stages: starter, explanation and worked example, guided practice, hinge question, independent practice, check | Add the timed sequence.
trow Adaptive teaching ; Support for pupils who struggle, stretch for those who are secure, same goal for all | Add adaptive teaching.
trow Assessment ; How I will know the objective has been met | Add assessment.
trow Safeguarding and online safety ; Any relevant points | Add the last section.
save | **File → Save As**, *Lesson plan template*. Save a copy as *Lesson 1*, *Lesson 2* and *Lesson 3*.
```

**Check yourself.** (1) How many decisions does each row of the assessment plan need? (Three: most secure, some not, most not.) (2) Can lessons 2 and 3 leave sections blank? (No: they can be shorter, but every section must be completed.)

#### E. Teaching the sequence and collecting evidence, with pupil work anonymised (step 2)

**What it is.** You teach the three lessons. After each one, you record what the hinge question showed and what you changed for the next lesson. You also collect 3–6 samples of pupil work, with names and faces removed (*anonymised*).

**Words to know**

| Word | Plain meaning | Example |
| --- | --- | --- |
| Evidence | Records that show what pupils learned | Hinge-question counts; photos of exercise-book pages |
| Anonymise | Remove anything that identifies a pupil | Cover the name; label the work *Pupil A* |
| Personal data | Information about an identifiable person | A pupil's name, photo or test score |
| Nigeria Data Protection Act 2023 | The law that protects people's personal data in Nigeria | Do not share pupils' names or photos without a lawful reason |

**Why it matters.** The strongest submissions show a real change of plan in response to evidence. Pupils' privacy is protected by law and by your school's policy; the course must never receive identifiable pupil work.

**How to do it: seven steps**

1. **Teach lesson 1.** Ask the hinge question and count each option straight away (see Session 7, guide D).
2. **Within the same day, log the result** and decide what you will change in lesson 2.
3. **Repeat for lessons 2 and 3**, and give the end-of-sequence check.
4. **Choose 3–6 pieces of pupil work** that show learning or a misconception, ideally before-and-after from the same pupils.
5. **Anonymise them.** Fold or cover the name with paper before you photograph or photocopy. Do not include faces, uniforms with names, or the school name. Label them *Pupil A*, *Pupil B*.
6. **Store the originals** in line with your school's data protection policy. Never keep a list linking *Pupil A* to a real name in the same folder you upload.
7. **Back up your log** and photos in one folder named *Assignment 2 evidence*.

**A finished example: evidence log (Primary 5, Ibadan, Oyo State, 42 pupils)**

| Lesson | Date | Hinge question | Correct | Pupils | % correct | Most common wrong answer | What I changed next |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 03/03/27 | Area of a shape on squares | 23 | 42 | 55 | B: counted the edge (14) | Started lesson 2 by shading squares inside, row by row |
| 2 | 05/03/27 | 6 × 4 rectangle | 33 | 42 | 79 | B: perimeter (6) | Small group with squared paper during practice |
| 3 | 08/03/27 | Triangle base 8, height 5 | 30 | 41 | 73 | C: forgot to halve (9) | Paper-cutting demonstration repeated for that group |

```howto
app: excel
title: Keep an Assignment 2 evidence log in Excel
file: ske-s8-evidence-log
---
open | Open **Excel** and click **Blank workbook**.
row A1 Lesson ; Date ; Hinge question ; Correct ; Pupils ; % correct ; Most common wrong answer ; What I changed next | Type the eight headings across row 1.
bold A1:H1 | Select **A1 to H1** and press **Ctrl+B**.
fill A1:H1 #BBF7D0 | Give the headings a light green fill: **Home → Fill Colour**.
width A:H 18 | Select columns **A to H** and widen them.
wrap A1:H10 | Select **A1 to H10** and click **Home → Wrap Text**.
row A2 1 ; 03/03/27 ; Area of a shape on squares ; 23 ; 42 | Type lesson 1: the number who got it right, and how many answered.
type F2 =ROUND(D2/E2*100,0) | In **F2** type `=ROUND(D2/E2*100,0)`. It divides correct by pupils and turns it into a percentage (55).
row G2 B: counted the edge (14) ; Started lesson 2 by shading squares inside | In **G2** and **H2** type the most common wrong answer and what you changed.
row A3 2 ; 05/03/27 ; 6 × 4 rectangle ; 33 ; 42 | Type lesson 2 in row 3.
type F3 =ROUND(D3/E3*100,0) | In **F3** type the same formula for row 3 (79).
row G3 B: perimeter (6) ; Small group with squared paper | Fill in **G3** and **H3**.
row A4 3 ; 08/03/27 ; Triangle base 8, height 5 ; 30 ; 41 | Type lesson 3 in row 4.
type F4 =ROUND(D4/E4*100,0) | In **F4** type the formula for row 4 (73).
row G4 C: forgot to halve (9) ; Paper-cutting repeated for that group | Fill in **G4** and **H4**.
border A1:H4 | Select **A1 to H4** and click **Home → Borders → All Borders**.
save | **File → Save As**, *Assignment 2 evidence log*. Fill in each row on the day you teach.
```

**On paper:** rule the same eight columns across a double page of your planning book.

**Check yourself.** (1) A photo of a pupil's book shows their name on the cover. Can you upload it? (No: cover or remove the name and retake the photo.) (2) When should you log each lesson's results? (The same day, before planning the next lesson.)

#### F. Writing the evidence summary and annotations, then checking and submitting (steps 3 to 5)

**What it is.** The *evidence summary* (up to 500 words) tells the story of what your assessment showed, what you changed and what pupils learned. The *annotations* (1,500–2,000 words) explain **why** you made your main planning decisions, using ideas from the core modules: P1 How pupils learn, P2 Subject and curriculum, P3 Classroom practice, P4 Adaptive teaching, P5 Assessment and feedback.

**Why it matters.** Criterion 5 (15%) rewards explanation, not description, and Merit needs your decisions justified by P1–P5. A summary with real numbers and a real change of plan also lifts criterion 3.

**How to write the evidence summary: four parts**

1. **What the checks showed** (with numbers): "In lesson 1, 14 of 42 pupils chose option B, which showed they were counting the edge."
2. **What I changed** as a result.
3. **The impact**: compare results across the lessons and quote the pupil work (*Pupil A* before and after).
4. **What next** for these pupils.

**How to write the annotations: four steps**

1. **List your 6–8 biggest decisions** (the order of the lessons, the hinge questions, the use of squared paper, the support group).
2. **For each, write a short paragraph**: the decision, why you made it, and which P1–P5 idea supports it ("I started with counting squares because new ideas are best built on what pupils already know (P1)").
3. **Be honest** about what did not work.
4. **Count the words** (Word shows the count in the bottom-left corner).

**How to check and submit: five steps**

1. Read the rubric and give yourself a level for each criterion.
2. Check every plan for subject knowledge errors: criterion 1 must reach Pass.
3. Check all pupil work is anonymised.
4. Put everything in one folder: overview, three plans, assessment plan, evidence summary, annotations, pupil work.
5. Upload by the end of week 24.

**A finished example: evidence summary opening**

> In lesson 1, only 23 of 42 pupils (55%) found the area of a shape drawn on squares; 14 chose option B, counting the squares round the edge. I therefore began lesson 2 by shading the inside squares row by row. In lesson 2's hinge question, 33 of 42 (79%) were correct, and only 6 still gave the perimeter. Pupil A's work shows this change: in lesson 1 they wrote "14 squares" for a 4 × 3 rectangle; in lesson 2 they wrote "3 rows of 4 = 12 squares".

```howto
app: word
title: Write the Assignment 2 evidence summary in Word
file: ske-s8-evidence-summary
---
open | Open **Word** and click **Blank document**.
heading Planning Assignment 2: evidence summary | Type the title and apply **Heading 1**.
line Topic: ________ Class: ________ Dates taught: ________ | Type the details line.
para 1. What the checks showed | Type the first sub-heading. Under it, give the hinge-question numbers for each lesson.
bold | Make the sub-heading bold: select it and press **Ctrl+B**.
para 2. What I changed as a result | Type the second sub-heading. Say exactly what you changed and in which lesson.
bold | Make it bold.
para 3. The impact on pupils' learning | Type the third sub-heading. Compare results and refer to Pupil A, B and C's work.
bold | Make it bold.
para 4. What next | Type the fourth sub-heading. Write the next steps for the class and for any group still not secure.
bold | Make it bold.
para Word count: ________ (up to 500) | Check the word count in the bottom-left corner of Word.
save | **File → Save As**, *Assignment 2 evidence summary*.
```

```howto
app: excel
title: Check Assignment 2 against the rubric in Excel
file: ske-s8-rubric-self-check
---
open | Open **Excel** and click **Blank workbook**.
row A1 Criterion ; Weight ; My level ; Score (0–3) ; Weighted score ; What I will improve | Type the six headings across row 1.
bold A1:F1 | Select **A1 to F1** and press **Ctrl+B**.
dropdown C2:C6 Not yet,Pass,Merit,Distinction | Make **C2 to C6** a drop-down: **Data → Data Validation → List**, source *Not yet,Pass,Merit,Distinction*.
row A2 1. Subject knowledge ; 0.25 ; Pass ; 1 | Type criterion 1, its weight (25% = 0.25), your level and its score (Not yet 0, Pass 1, Merit 2, Distinction 3).
row A3 2. Sequencing and coherence ; 0.2 ; Merit ; 2 | Criterion 2, weight 0.2.
row A4 3. Assessment plan ; 0.25 ; Merit ; 2 | Criterion 3, weight 0.25.
row A5 4. Adaptive teaching ; 0.15 ; Pass ; 1 | Criterion 4, weight 0.15.
row A6 5. Annotation and evidence ; 0.15 ; Pass ; 1 | Criterion 5, weight 0.15.
type E2 =B2*D2 | In **E2** type `=B2*D2` to multiply the weight by the score. Type the same in **E3 to E6**, changing the row number.
type E3 =B3*D3 | Row 3.
type E4 =B4*D4 | Row 4.
type E5 =B5*D5 | Row 5.
type E6 =B6*D6 | Row 6.
type D7 Total | In **D7** type *Total*.
type E7 =SUM(E2:E6) | In **E7** type `=SUM(E2:E6)`. 1.0–1.79 is Pass, 1.8–2.49 Merit, 2.5 or more Distinction (here 1.45).
width A:F 22 | Widen columns **A to F**.
save | **File → Save As**, *Rubric self-check*. Fill in column F before you submit.
```

**After submitting.** Update your development plan with your unit 7 progress, using the same steps as in Session 7, guide G.

**Check yourself.** (1) "I used a hinge question" or "I used a hinge question because one wrong answer per misconception shows me who needs which reteach (P5)": which is annotation? (The second: it explains why, with a P-module link.) (2) Which criterion must reach Pass? (Criterion 1, subject knowledge.)

## Part A: Subject unit 7 (weeks 22–23, 10 hours)

Follow the track for your strand. If the unit is rated secure, take the light-review route.

### Strand A: Unit A7, Statistics and probability

**Study (4 hours)**

- *Primary track:* the statistics cycle (ask a question, collect data, represent it, interpret it); tally charts and tables; pictograms, bar charts, line graphs and pie charts; mean, median, mode and range; the language of probability, from impossible to certain.
- *Secondary track:* types of data; sampling; grouped frequency tables; histograms; cumulative frequency curves (ogives), quartiles and the interquartile range; mean deviation and standard deviation; theoretical and experimental probability; sample spaces; combined events, tree diagrams and Venn diagrams; independent and mutually exclusive events.

**Key idea to be able to explain.** Each average is a different way of summarising data, chosen to suit the data and the question. Probability is the proportion of equally likely outcomes, and over many trials the relative frequency gets closer to it.

**Common pupil misconceptions to plan for**

| Misconception | What pupils do | Fix |
| --- | --- | --- |
| The mode is the frequency | Give "5" (how many times) rather than the value | Circle the value, not the count, in a frequency table |
| The median is the middle of the unsorted list | Skip ordering | Physically line up data cards in order |
| "6 is the hardest number to roll" | Believe some outcomes on a fair die are less likely | Class experiment: 300 rolls, tallied |
| Gambler's fallacy | "After five heads, tails is due" | Coin tosses are independent; simulate it |
| (Secondary) Always adding probabilities | P(A or B) = P(A) + P(B) for events that overlap | Venn diagram that shows the overlap being counted twice |
| (Secondary) Histograms are bar charts | Read frequency from bar height when widths are unequal | Area represents frequency; compare a chart with equal and unequal widths |

**Practice (3 hours).** Complete the A7 practice set. Secondary teachers also draw a cumulative frequency curve from a grouped table and read off the median and interquartile range.

**Teaching task (3 hours).** Teach a short data investigation: the class asks a question, collects data, represents it and interprets it. Or teach a probability experiment comparing experimental and theoretical results. Write 300 words of reflection.

*Light-review route:* do the secondary practice task only, and teach the lesson to two classes.

### Strand B: Unit B7, Literature

**Study (4 hours)**

- *Primary track:* choosing high-quality children's literature, including Nigerian and other African authors; reading aloud well; how pictures and words work together in picture books; performing poetry; "book talk" that invites pupils to share likes, puzzles and patterns in a text.
- *Secondary track:* analysing prose, poetry and drama: narrative voice, characterisation, setting, structure, theme, language and imagery, poetic forms, dramatic techniques; reading texts in their context, including colonial and postcolonial literature; the WAEC/NECO Literature-in-English set texts and paper structure; writing analytical essays with embedded quotations.

**Key idea to be able to explain.** Analysis explains how a writer's choices create meaning and effect, with evidence from the text. Retelling the plot is not analysis, and neither is naming a technique without its effect.

**Common misconceptions to plan for**

| Misconception | What pupils do | Fix |
| --- | --- | --- |
| Plot retelling counts as analysis | Essays that summarise the story | Model the move from "what happens" to "how and why the writer shows it" |
| Feature-spotting | "This is alliteration." Full stop. | Always ask: what effect does it have, and why here? |
| There is one right interpretation | Pupils wait for the teacher's answer | Accept alternative readings that are supported by evidence |
| The narrator is the author | "Achebe thinks…" for a character's view | Distinguish writer, narrator and character |

**Practice (3 hours).** *Primary:* plan a read-aloud and book-talk session for a picture book or short novel. *Secondary:* write a model analytical paragraph on a current set text, then annotate it to show its moves (point, evidence, analysis of effect, link to context or theme).

**Teaching task (3 hours).** *Primary:* teach the book-talk session. *Secondary:* teach a close-reading lesson in which you model an analytical paragraph live, then pupils write their own. Write 300 words of reflection.

*Light-review route:* do the practice task only, and teach the lesson to two classes.

### Strand C: Unit C7, Online safety and cybersecurity

**Study (4 hours)**

- *Primary track:* personal information and privacy settings; digital footprint; being kind online; recognising and reporting things that worry you; age ratings; healthy screen use.
- *Secondary track:* threats (malware, phishing, social engineering, brute-force attacks, denial of service, SQL injection in concept, weak passwords); prevention (strong passwords and multi-factor authentication, updates, antivirus, firewalls, encryption, backups, access levels, penetration testing); the Nigeria Data Protection Act 2023 and the Cybercrimes Act 2015; online harms (cyberbullying, scams, misinformation).

**Key idea to be able to explain.** Most attacks target people, not machines. That is why online safety is taught as behaviour (pausing, checking, reporting) as well as technology.

**Safeguarding link.** Online safety lessons can lead to disclosures. Before teaching this unit, re-read Safeguarding units S3 and S5, and know your DSL route.

**Common pupil misconceptions to plan for**

| Misconception | What pupils do | Fix |
| --- | --- | --- |
| "I have nothing worth stealing" | Reuse weak passwords | Show what accounts, photos and contacts are worth to criminals |
| Private browsing makes you anonymous | Assume nothing is recorded | Explain what private mode does and does not hide |
| A padlock means the site is safe | Trust any https site | The padlock means the connection is encrypted, not that the site is honest |
| Deleted means gone | Share images believing they can be removed | Screenshots, copies and backups: once shared, it is out of your control |

**Practice (3 hours).** *Primary:* draft a class online safety charter with five pupil-friendly rules. *Secondary:* analyse three sample phishing messages, list the warning signs in each, and write a short guide for pupils.

**Teaching task (3 hours).** Teach an online safety lesson using real-life (anonymised) scenarios. Make sure pupils know how and to whom to report. Write 300 words of reflection.

*Light-review route:* do the practice task only, and teach the lesson to two classes.

## Part B: Teaching and completing Planning Assignment 2 (weeks 22–24, 10 hours)

Use the brief, assessment plan template and rubric in the Assignments tab.

| Step | Hours | What to do |
| --- | --- | --- |
| 1. Finalise the plans | 2 | Complete all three lesson plans and the assessment plan, using your tutor's comments on your outline |
| 2. Teach and collect evidence | 3 | Teach the three lessons. After each one, record the hinge-question results and what you changed for the next lesson. Collect 3–6 samples of pupil work (anonymised) |
| 3. Write the evidence summary | 2 | Up to 500 words: what the assessment showed, what you changed, and the impact on pupils' learning |
| 4. Write the annotations | 3 | 1,500–2,000 words explaining your decisions, with reference to P1–P5 |
| 5. Check and submit | — | Check accuracy against the rubric. Due by the end of week 24 |

**Tip.** The strongest submissions show a real change of plan: "In lesson 1, 14 of 30 pupils chose option C, which showed… so in lesson 2 I…". A sequence taught exactly as planned, with no adjustments, is unlikely to reach Merit on criterion 3.

**Pupil work and privacy.** Remove names and faces from all pupil work and photos before uploading. Store originals in line with your school's data protection policy.

**End-of-session checklist**

- [ ] Unit 7 study and practice completed
- [ ] Unit 7 teaching task taught, with the 300-word reflection uploaded
- [ ] Planning Assignment 2 sequence taught
- [ ] Evidence summary and anonymised pupil work collected
- [ ] Planning Assignment 2 submitted by the end of week 24
- [ ] Development plan updated with Unit 7 progress
