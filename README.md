# 📚 CBSE Past Papers Finder

Find CBSE **Class 10** and **Class 12** past question papers by class, subject, year and exam type. Every download link points to the **official CBSE website**. No papers are stored in this repository.

**Live site:** https://sanjaysaravanan768.github.io/cbse-past-papers/

> The first load takes a few seconds because the app runs Python inside your browser.

## What it does

- Choose a **class** (10 or 12), then narrow down by **subject**, **year** and **exam** (Regular, Compartment, or Second Board Exam).
- Subject, year and exam options update to match the class you pick.
- Each result links straight to the file on `cbse.gov.in`.

## What's included

- **1,499 question paper links** across **164 subjects**
- Years **2022 to 2026**
- Regular exams, compartment exams, and the 2026 Class 10 second board exam

Most links download a **ZIP file** containing all the question paper sets for that subject. A few are PDFs.

**Not included yet:** marking schemes, and papers from before 2022.

## Important notes

- This is an **unofficial** project and is not affiliated with or endorsed by CBSE.
- All question papers belong to CBSE. This project only links to them.
- Links can break if CBSE reorganises its website. If you find a dead link, please [open an issue](../../issues).
- Subject names were tidied up where CBSE's own spellings were inconsistent (for example "Telgu" and "Telugu"), so a name here may differ slightly from the one on the CBSE page.

## How it works

The app is written in Python with [Streamlit](https://streamlit.io) and runs entirely in the browser using [stlite](https://github.com/whitphx/stlite), so it can be hosted for free on GitHub Pages with no server.

| File | Purpose |
|---|---|
| `app.py` | The app: filters, dropdowns and results |
| `data/papers.json` | The list of papers and their official links |
| `index.html` | A small launcher that loads stlite and runs `app.py` |

Each entry in `data/papers.json` looks like this:

```json
{
  "grade": 10,
  "subject": "Agriculture",
  "year": 2026,
  "exam": "Regular",
  "type": "Question Paper",
  "format": "ZIP",
  "url": "https://www.cbse.gov.in/cbsenew/question-paper/2026/X/Agriculture.zip"
}
```

The links were collected from CBSE's [Previous Years' Question Papers](https://www.cbse.gov.in/cbsenew/question-paper.html) page.

## What I learned

This was my first GitHub project and my first time using Streamlit.

- Streamlit turns a Python script into a web page. Each `st.` line draws something (a heading, a dropdown, a link), and the whole script re-runs from the top whenever a user changes a widget.
- Dropdown options are built from the data itself with a set, for example `sorted({p["subject"] for p in papers})`, so new papers show up automatically.
- GitHub Pages can only host static files, so I used stlite to run Streamlit inside the browser.

## Run it on your computer

You only need Python 3 installed.

```bash
git clone https://github.com/sanjaysaravanan768/cbse-past-papers.git
cd cbse-past-papers
python3 -m http.server 8000
```

Then open http://localhost:8000 in your browser.

(Opening `index.html` by double-clicking won't work, because browsers block loading the data file that way.)

## Contributing

Contributions are welcome, especially:

- Fixing dead or wrong links in `data/papers.json`
- Adding marking schemes or older years (please link to official CBSE sources only)
- Improving subject names or the app's design

To suggest a change, fork the repo, edit the files, and open a pull request. For data changes, keep the same fields as the existing entries and check that each link opens before submitting.

## License

The code in this repository is released under the [MIT License](LICENSE). The question papers themselves are not covered by this license; they belong to CBSE.
