# 🤖 AI-Powered ATS + Resume Optimizer

An intelligent Applicant Tracking System (ATS) that analyzes resumes against job descriptions and generates optimized resumes using Google Gemini AI.

## Features

- 📄 **Resume Parsing** – Supports PDF and DOCX file formats
- 📊 **ATS Score** – TF-IDF cosine similarity scoring against job descriptions
- 🧠 **AI Feedback** – Gemini-powered analysis of missing skills, weak areas, and suggestions
- ✍️ **Resume Optimization** – AI-rewritten resume tailored for ATS compatibility
- 📥 **Download** – Export your optimized resume as a `.txt` file

## Project Structure

```
.
├── main.py           # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Setup & Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API Key

Replace the hardcoded API key in `main.py` with an environment variable for security:

```python
api_key = os.getenv("GEMINI_API_KEY")
```

Then set the environment variable:

```bash
# macOS/Linux
export GEMINI_API_KEY="your_api_key_here"

# Windows
set GEMINI_API_KEY=your_api_key_here
```

> Get your free API key at: https://aistudio.google.com/app/apikey

### 5. Run the app

```bash
streamlit run main.py
```

The app will open at `http://localhost:8501`

## Usage

1. **Upload** your resume (PDF or DOCX)
2. **Paste** the job description into the text area
3. Click **Analyze & Optimize Resume**
4. Review your **ATS score**, **AI feedback**, and **optimized resume**
5. **Download** the optimized resume

## ATS Score Interpretation

| Score | Rating |
|-------|--------|
| 80%+ | 🔥 Excellent Match |
| 60–79% | 👍 Good Match |
| Below 60% | ⚠️ Needs Improvement |

## Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web UI framework |
| `pdfplumber` | PDF text extraction |
| `python-docx` | DOCX text extraction |
| `google-generativeai` | Gemini AI API |
| `scikit-learn` | TF-IDF & cosine similarity scoring |

## Notes

- The AI will **not** fabricate experience — it only improves wording and keyword alignment
- For best results, paste the full job description including requirements and responsibilities
- Larger resumes may take a few seconds longer to process
