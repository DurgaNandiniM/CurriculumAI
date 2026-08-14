# 📚 CurriculumAI

An AI-powered Curriculum Intelligence Engine that extracts, organizes, and stores academic curriculum data from syllabus documents.

## 🎯 About the Project

CurriculumAI is designed to convert unstructured curriculum and syllabus documents into structured academic information.

The system extracts important curriculum components such as:

- Course Information
- Course Objectives
- Units and Topics
- Course Outcomes
- Text Books
- Reference Books
- Web Resources
- Experiments

The extracted information is structured as JSON and can also be stored in a PostgreSQL database for further use.

## ✨ Key Features

- 📄 Curriculum PDF upload and text extraction
- 🧹 Text cleaning and preprocessing
- 📘 Automatic course information extraction
- 🎯 Course objective extraction
- 📚 Unit and topic extraction
- 🎓 Course outcome extraction
- 📖 Text book and reference book extraction
- 🌐 Web URL extraction
- 🧪 Experiment extraction
- 🔄 Structured curriculum JSON generation
- 🗄️ PostgreSQL database integration
- 🖥️ Streamlit-based user interface

## ⚙️ Technologies Used

- **Python**
- **Streamlit**
- **PostgreSQL**
- **psycopg2**
- **PyPDF**
- **Regular Expressions (Regex)**
- **JSON**

## 🏗️ Project Structure

```text
CurriculumAI/
│
├── app.py
├── requirements.txt
│
├── builder/
│   └── curriculum_builder.py
│
├── database/
│   ├── db.py
│   ├── save_curriculum.py
│   └── save_objectives.py
│
├── extractor/
│   ├── entity_extractor.py
│   ├── experiment_extractor.py
│   ├── json_generator.py
│   ├── objective_extractor.py
│   ├── outcome_extractor.py
│   ├── reference_book_extractor.py
│   ├── textbook_extractor.py
│   ├── unit_extractor.py
│   └── web_url_extractor.py
│
├── parser/
│   ├── pdf_parser.py
│   └── text_cleaner.py
│
└── utils/
    └── section_parser.py

🔄 How It Works

Curriculum / Syllabus PDF
          ↓
     PDF Extraction
          ↓
      Text Cleaning
          ↓
   Section Identification
          ↓
    Data Extraction
          ↓
   Structured JSON Output
          ↓
   PostgreSQL Database

📌 Current Scope
The current implementation focuses on extracting and structuring curriculum information from syllabus PDF documents and storing the extracted data in PostgreSQL.

🔮 Future Enhancements
Support for multiple document formats such as DOCX and images
AI-powered curriculum analysis
Curriculum comparison
Dashboard and analytics
Export options
Complete curriculum management
Advanced curriculum intelligence features

👩‍💻 Author
Durga Nandini M
Computer Science and Engineering Student