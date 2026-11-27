<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/banner-dark.svg"><img src="docs/readme/banner-light.svg" width="100%" alt="Form Test Filler. A simulator that fills a Google Form you own with synthetic answers, for practising automation and testing forms."></picture>

<p align="center"><a href="#getting-started">Getting started</a> · <a href="https://github.com/nugrahalabib">More of my work</a> · <a href="https://nugrahalabib.com">nugrahalabib.com</a></p>

## Overview

A Python simulation for coding practice: it opens a Google Form you own in Chrome through Selenium, answers every question with made-up responses, submits, and repeats until a set number is reached. Use it to learn browser automation or to check that required questions, grids and volume behave before a form goes out.

The answer rules are hardcoded to one questionnaire layout, matched on Indonesian question texts. On any other form, questions that do not match those texts get a random answer on the scale, so adapting it means editing the rules in bot.py.

The responses are synthetic and never come from real people. They are for practice and testing only: never use them as research data, for a thesis, an assignment or any analysis, and never submit to forms you do not own. Delete the test responses when you are done.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/features-dark.svg"><img src="docs/readme/features-light.svg" width="100%" alt="What Form Test Filler does: Repeat until N responses, Grid questions, Required field retry, Restart after a crash, Answer profiles, Keyword rules per question."></picture>

## Why it exists

A small Python script that fills a Google Form again and again through a real Chrome browser. Its honest use is testing a form you own before you share it: do the required questions block an empty submit, do the grids accept an answer per row, and does the response sheet cope when many responses arrive. It is not a survey tool and its output is not data about people.

Testing a long form by hand means clicking through every question each time something changes. A script that fills and submits the form many times shows quickly whether validation, grids and the linked response sheet work, and what the summary charts look like with many rows.

Ethics notice: responses made by this script are invented. Using them as survey answers in research, a thesis, a course assignment or any analysis is data fabrication, and submitting them to a form you do not own pollutes someone else's data. Use a test copy of your own form and delete the test responses afterwards.

| Who | What they do with it |
| --- | --- |
| **Form owner** | Runs the script against a test copy of their own form before sending the link out, then deletes the test responses. |
| **Developer adapting it** | Edits the keyword rules in process_answer so the questions of their own form get sensible test answers. |

## Tour

### 1. Running it

Set FORM_URL and TOTAL_RESPONSES at the top of bot.py, then run python bot.py. Each response gets a profile, every question block is answered, and the script reports whether the form confirmed the submit.

- Prints the number of question blocks and sub questions it handled per response.
- Waits for the form's confirmation link before counting a response as sent.
- Closes and reopens Chrome when the browser or driver fails.

<img src="docs/readme/screens/01-terminal-run.jpg" width="100%" alt="A local run with four responses against a test form on 127.0.0.1. The closing line always prints 185, a known defect.">

<sub>A local run with four responses against a test form on 127.0.0.1. The closing line always prints 185, a known defect.</sub>

### 2. What it does in the form

The script reads each question block by its accessibility role, decides whether it is a single question or a grid, and clicks an option. Questions outside its keyword rules get a random point on the scale.

- Single choice questions and each row of a grid are answered separately.
- Short text, paragraph and dropdown questions are not answered by the generic rules.
- The submit button is found by its text: Kirim, Submit or Send.

<img src="docs/readme/screens/02-filled-test-form.jpg" width="100%" alt="The local test form as the script filled it, captured just before it pressed Submit.">

<sub>The local test form as the script filled it, captured just before it pressed Submit.</sub>

### 3. Checking what arrived

The point of a test run is the receiving side. Look at the form's responses tab or linked sheet and check that every required field arrived and the summary still reads well with many rows.

- Run it against a test copy, never the live form people will answer.
- Delete the test responses when you are done.

<img src="docs/readme/screens/03-response-log.jpg" width="100%" alt="The local test form's response log after two short runs (seven responses), every required field present.">

<sub>The local test form's response log after two short runs (seven responses), every required field present.</sub>

## How it is built

One file, bot.py. run_loop creates a Chrome driver through webdriver-manager, picks an answer profile for each response and calls fill_form until the target count is reached. fill_form opens the form, waits for the question blocks, answers each one through process_answer, submits, retries once if a required question message appears, and checks for the confirmation link.

process_answer matches the question title against fixed Indonesian keywords for one questionnaire layout. Matched questions get weighted choices. Everything else falls through to a 1 to 5 scale answer whose weights depend on the profile. Adapting the script to another form means editing these branches.

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/architecture-dark.svg"><img src="docs/readme/architecture-light.svg" width="100%" alt="How Form Test Filler is built."></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/flow-1-dark.svg"><img src="docs/readme/flow-1-light.svg" width="100%" alt="One test response"></picture>

### Security

- No credentials, keys or personal data are in the repository.
- The script talks only to the form URL you set, plus the one time ChromeDriver download by webdriver-manager.
- It turns off Chrome's automation banner (excludeSwitches enable-automation). Testing your own form does not need that, so the option can be removed.

### Decisions

| Decision | Why |
| --- | --- |
| Real browser, not HTTP posts | Driving Chrome exercises the same validation and grid behaviour a person sees, which is what a form test is for. |
| Roles over class names | The form's accessibility roles stay stable while its generated class names change. |

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/stack-dark.svg"><img src="docs/readme/stack-light.svg" width="100%" alt="Form Test Filler stack."></picture>

### Highlights

- Questions are found through the accessibility roles a Google Form renders (listitem, radiogroup, radio), not through generated class names.
- A click that is blocked falls back to a JavaScript click after scrolling the element into view.
- Known defects are listed openly in Getting started: a duplicate function definition, a closing line that always prints 185 and an unused dependency.

## Getting started

> **Ethics notice.** This script submits made up responses. Use it only on a Google Form you own, ideally a test copy, to check that the form works. Do not use it to produce responses for research, a thesis, a course assignment, a report or any analysis, and do not point it at a form you do not own. Delete the test responses when you are done.

### What you need

- Python 3. Nothing in the repo pins a version. The local check below used Python 3.14.0.
- Google Chrome. On the first run webdriver-manager downloads a matching ChromeDriver, so the first run needs internet access.
- A Google Form you own. The success check and the submit button are matched on Indonesian or English form texts (Kirim, Submit, Send and the "submit another response" link).

### Install

```bash
git clone https://github.com/nugrahalabib/data-fabricator.git
cd data-fabricator
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### Configure and run

There are no environment variables. Open `bot.py` and set the two constants at the top:

```python
FORM_URL = "https://docs.google.com/forms/d/e/<your test form>/viewform"
TOTAL_RESPONSES = 20   # the file ships with 183
```

Then run:

```bash
python bot.py
```

A Chrome window opens, fills the form, submits and repeats until `TOTAL_RESPONSES` confirmed submits are reached. Check the form's Responses tab or linked sheet, then delete the test responses.

### Adapting it to your form

The rules in `process_answer` are written for one questionnaire layout and match Indonesian question titles (campus, year, gender, spending, housing, campus activity and drinking water habits). On another form those branches do not match, and every radio, checkbox or grid row falls through to a 1 to 5 scale answer chosen by the active profile. To test your own form properly, replace those keyword branches with rules for your questions.

What the generic rules do not answer: short text, paragraph and dropdown questions. If those are required in your form, add a rule for them first.

### What was actually run for this README

On 26 Nov 2026, in a copy of the repo outside the project folder:

1. Created a virtual environment on Python 3.14.0 and ran `pip install -r requirements.txt` (selenium 4.54.0, webdriver-manager 4.1.2, faker 40.63.0 were installed).
2. Started a small local test page on 127.0.0.1 that copies the roles a Google Form uses (four required questions, one of them a grid).
3. Ran `bot.py` unchanged through a small wrapper that only set `FORM_URL` to that local page and `TOTAL_RESPONSES` to 4, and started Chrome headless so no window opened.
4. All 4 responses were submitted with every required field filled. No real Google Form was used.

### Known defects

- `process_answer` is defined twice in `bot.py`. The first definition is an empty stub that the second one replaces.
- The closing line always prints `SELESAI 185 RESPONDEN`, whatever `TOTAL_RESPONSES` is.
- `faker` is listed in `requirements.txt` but never imported.
- Chrome is started with its automation banner switched off. Testing your own form does not need that, and the option can be removed.
- No tests.

### Corrections to the previous README

- The clone URL pointed to a placeholder repository. The real one is above.
- The project is not AI. Answers are rule based weighted random choices.
- The Python 3.14 badge was removed. No version is pinned.
- Wording about producing survey data for statistical analysis was removed. That use is data fabrication.

### Project structure

```text
data-fabricator/
├── bot.py            # the whole script: config, driver, form filling, answer rules, loop
├── requirements.txt  # selenium, webdriver-manager, faker (unused)
├── README.md
└── .gitignore
```

### License

Released under the MIT License. See [LICENSE](LICENSE).

---

<sub>Made by [Nugraha Labib Mujaddid](https://github.com/nugrahalabib) · [nugrahalabib.com](https://nugrahalabib.com) · [nugrahalabib@gmail.com](mailto:nugrahalabib@gmail.com)</sub>
