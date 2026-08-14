import streamlit as st
import os

from database.save_curriculum import save_course_info
from database.save_objectives import save_objectives
from extractor.objective_extractor import extract_course_objectives
from extractor.unit_extractor import extract_units
from extractor.outcome_extractor import extract_course_outcomes
from extractor.textbook_extractor import extract_textbooks
from extractor.reference_book_extractor import extract_reference_books
from extractor.web_url_extractor import extract_web_urls
from extractor.experiment_extractor import extract_experiments
from extractor.entity_extractor import extract_course_info
from parser.text_cleaner import clean_text
from parser.pdf_parser import extract_text_from_pdf

st.set_page_config(
    page_title="Curriculum Intelligence Engine",
    layout="wide"
)

st.title("📚 AI-Powered Curriculum Intelligence Engine")

uploaded_file = st.file_uploader(
    "Upload Curriculum PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    os.makedirs("uploads", exist_ok=True)

    file_path = os.path.join("uploads", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("PDF Uploaded Successfully ✅")

    raw_text = extract_text_from_pdf(file_path)

    text = clean_text(raw_text)
    from builder.curriculum_builder import build_curriculum_json

    curriculum = build_curriculum_json(text)
    curriculum_id = save_course_info(
    curriculum["course_info"]
    )

    save_objectives(
    curriculum_id,
    curriculum["course_objectives"]
    )
    st.success("✅ Course information saved to PostgreSQL.")

    st.subheader("📘 Extracted Course Information")

    st.json(curriculum["course_info"])
    st.subheader("🎯 Course Objectives")
    st.json(curriculum["course_objectives"])
  
    st.subheader("📚 Units")
    st.json(curriculum["units"])

    st.subheader("🎓 Course Outcomes")
    st.json(curriculum["course_outcomes"])

    st.subheader("📖 Text Books")
    st.json(curriculum["textbooks"])
    st.subheader("📚 Reference Books")
    st.json(curriculum["reference_books"])
    st.subheader("🌐 Web URLs")
    st.json(curriculum["web_urls"])

    st.subheader("🧪 Experiments")
    st.json(curriculum["experiments"])
    with st.expander("📄 View Extracted Raw Text"):
         st.text_area(
           "",
           value=text,
           height=500
         )

    