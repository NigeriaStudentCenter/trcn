# Translation brief: TRCN CPD courses into Hausa, Yoruba and Igbo

These are draft translations. Language experts will review every file before it is final, so aim for
accurate, natural, plain language a Nigerian teacher reads easily. Never leave a string in English
unless a rule below says to keep a word.

## What you translate
Source: `content/i18n/src/<course>/<id>.json`, a flat object `{ "path": "English text" }`.
Translate every value. Keep every key exactly as it is.

## How to write it (the files are long, so work in parts)
1. Run `python3 tools/i18n.py todo <lang> <course> <id>` to list the keys still to do, with word counts.
2. Translate a group of keys (up to about 1,500 English words at a time) and write them with the Write tool to
   `content/i18n/tmp/<lang>/<course>/<id>/NN.json` (NN = 01, 02, 03 …), as a JSON object `{ "key": "translation" }`.
   Long markdown values may be a part on their own.
3. Repeat until `todo` prints nothing.
4. Run `python3 tools/i18n.py merge <lang> <course> <id>`. It must say "complete".
5. Run `python3 tools/i18n.py check` and fix any problem it reports for your files.

## Rules
- **Markdown must survive exactly:** headings (#), bold (**), lists, numbered lists, block quotes (>), links,
  and tables. A table keeps the same number of rows and the same number of `|` columns in every row.
  Keep the `---` separator rows as they are.
- **Do not translate:** people's names (Mr Danjuma, Aisha, Mrs Okonkwo), place and school names, organisation names
  and acronyms (TRCN, NERDC, UBEC, SUBEB, NIN, BVN, LGA, JSS1, SS2, PTA, SBMC, DSL), activity codes (B1, P2, M3, D1),
  numbers, dates, times, money, maths expressions, URLs, file names, and template names in quotes.
- **Stage names:** keep "Beginner", "Proficient", "Mentor", "Distinguished" in English, followed the first time in
  each value by the translation in brackets, e.g. Hausa "Beginner (Mafari)". These are TRCN's official labels.
- **Quoted TRCN standards text** (in quotation marks): translate it, and keep the quotation marks.
- **Terminology:** use the module's glossary terms (in `content/modules.json` / `content/leadership.json`,
  under `modules.<id>.glossary`) when they are given. If a term is "panel to agree", choose the clearest
  everyday term and put the English after it in brackets the first time, e.g. "… (lesson plan)".
- **Orthography:** Hausa in standard Boko with hooked letters (ɓ, ɗ, ƙ, ƴ) and ' for the glottal stop where
  standard. Yoruba in standard orthography with full tone marks and under-dots (ẹ, ọ, ṣ). Igbo in standard
  orthography with dotted letters (ị, ọ, ụ, ṅ); tone marks only where needed to avoid ambiguity.
- **Register:** respectful, clear, practical; address the teacher directly as the English does. Short sentences
  are better than literal long ones. Keep every fact, number, step and instruction; do not add or remove content.
- **Safeguarding text:** translate faithfully and completely. Never soften, shorten, reorder or add to any
  safeguarding procedure, reporting step, timescale or role. If a sentence is hard to render, keep the English
  sentence in brackets after your translation so the reviewer can check it.
- **Video simulations:** dialogue lines (`video.scenes.N.lines.N.text`) are spoken by characters in a Nigerian
  school. Make them sound natural in speech. Narration and pause-point questions stay instructional.
- Valid JSON only: escape double quotes inside strings as \" and new lines as \n.

## Agreed stage names (use exactly these; panel to confirm)
| English | Hausa | Yoruba | Igbo |
|---|---|---|---|
| Beginner | Mafari | Olùbẹ̀rẹ̀ | Onye mbido |
| Proficient | Ƙwararre | Akọ́ṣẹ́mọṣẹ́ | Onye nwere nka |
| Mentor | Jagora | Olùtọ́sọ́nà | Onye ndụmọdụ |
| Distinguished | Fitacce | Ògbóǹtarìgì | Onye pụrụ iche |

## More rules learned in batch 1
- Each split piece (`…~0`, `…~1`) must start and end with exactly the same line breaks as the English piece, or paragraphs run together when the site joins them.
- In Excel/Word how-to steps, keep the command half (cell text, drop-down values, formulas, menu names, file names) in English
  wherever a formula tests for those words; give the meaning in brackets in the instruction text.
- English words that a Literacy lesson is teaching stay in English.
