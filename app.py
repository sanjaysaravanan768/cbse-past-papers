import json
import streamlit as st

st.set_page_config(page_title="CBSE Past Papers", page_icon="📚")

st.title("📚 CBSE Past Papers")
st.write("Class 10 and 12 question papers, linked from the official CBSE website")


@st.cache_data
def load_papers():
    with open("data/papers.json") as f:
        return json.load(f)


papers = load_papers()

col1, col2 = st.columns(2)
grade = col1.selectbox("Class", [10, 12])

# Only offer subjects, years and exams that exist for the chosen class
in_grade = [p for p in papers if p["grade"] == grade]
subjects = ["All"] + sorted({p["subject"] for p in in_grade})
years = ["All"] + sorted({p["year"] for p in in_grade}, reverse=True)
exams = ["All"] + sorted({p["exam"] for p in in_grade})

subject = col2.selectbox("Subject", subjects)
col3, col4 = st.columns(2)
year = col3.selectbox("Year", years)
exam = col4.selectbox("Exam", exams)

matches = [
    p for p in in_grade
    if (subject == "All" or p["subject"] == subject)
    and (year == "All" or p["year"] == year)
    and (exam == "All" or p["exam"] == exam)
]

LIMIT = 100
st.write(f"**{len(matches)} paper(s) found**")
if len(matches) > LIMIT:
    st.caption(f"Showing the first {LIMIT}. Pick a subject or year to narrow it down.")

for p in matches[:LIMIT]:
    left, right = st.columns([4, 1])
    left.write(f"Class {p['grade']} · {p['subject']} · {p['year']} · {p['exam']}")
    right.markdown(f"[Download {p['format']}]({p['url']})")