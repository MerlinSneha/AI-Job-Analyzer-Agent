# 💼 AI Job Analyzer Agent (Exercise 1)

AI Job Analyzer Agent is a Streamlit app that audits resumes for structure and impact using a large language model (Cohere). It extracts text from PDF/DOCX files, evaluates key sections, and generates a readiness score plus actionable feedback for candidates and HR teams.[page:1]

---

## Quickstart

Follow these steps to run the app locally in a few minutes.

### 1. Clone the repository

```bash
git clone https://github.com/MerlinSneha/AI-Job-Analyzer-Agent.git
cd AI-Job-Analyzer-Agent
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

Make sure you have Python 3.10+ installed, then run:

```bash
pip install -r requirements.txt
```

### 4. Set your Cohere API key

Create a `.env` file in the project root and add your key:

```env
COHERE_API_KEY=your_cohere_api_key_here
```

Or set it as an environment variable in your system / terminal.

### 5. Run the Streamlit app

```bash
streamlit run Job_analyzer.py
```

Then open the local URL that Streamlit shows (usually http://localhost:8501) in your browser.[page:1]

Upload a resume (PDF or DOCX), click **Analyze**, and review the readiness score, structural feedback, and downloadable report.

---
**Requirements**

streamlit
cohere
pypdf2
python-docx
pydantic
python-dotenv
pandas
---

## Project highlights

- **Problem**: Candidates often struggle to understand whether their resume is “ATS‑ready” and structured in a way HR teams expect. Manual review is slow and inconsistent.[page:1]
- **Solution**: An AI agent that ingests resumes in multiple formats, evaluates key sections (summary, experience, skills, education, achievements), and outputs a readiness score with specific improvement suggestions.[page:1]
- **Tech stack**:
  - Frontend: Streamlit (interactive dashboard, file upload, color‑coded banners and metrics).[page:1]
  - AI: Cohere Command model (`command-a-03-2025`) for structured evaluation and feedback.[page:1]
  - Parsing: PyPDF2 & python‑docx for text extraction from PDF/DOCX resumes.[page:1]
  - Data & validation: Pydantic for structured outputs and safe handling of LLM responses.[page:1]

### Key features

- Upload resumes in PDF or DOCX and automatically extract clean text.
- AI‑generated “resume readiness” score with section‑wise commentary (missing sections, weak bullets, formatting issues).
- Downloadable text report summarizing strengths, gaps, and prioritized action items.
- Secure API key management via environment variables / `.env` file.
---

**Sample Output: **
The downloaded audit report of the resume
[SCORE]: 85

[ERRORS & MISSING DETAILS]:

- **Contact Details**: While contact details are present, they could be more clearly separated and formatted for better readability.  
- **Summary**: The summary is detailed but could be more concise and focused on key achievements and skills.  
- **Metrics-Driven Outcomes**: Some metrics are present (e.g., 50+ programs, 1,20,000 learners), but more specific, quantifiable outcomes could be added to strengthen impact.  
- **Grammar and Narrative Errors**: Minor grammatical issues (e.g., inconsistent use of tenses, awkward phrasing like "1,20,000 learners" instead of "120,000 learners").  
- **Professional Formatting**: Inconsistent use of bullet points, spacing, and section headers; lacks clear separation between sections.  
- **Missing Elements**: No clear career objective or professional goal statement.  

[FORMATTING & IMPROVEMENTS]:  
- **Contact Details**: Move contact details to the top in a clear, separate section (e.g., Name | Email | Phone | LinkedIn).  
- **Summary**: Condense the summary into 3-4 bullet points highlighting key skills, achievements, and career goals.  
- **Metrics-Driven Outcomes**: Add more specific metrics (e.g., "% increase in efficiency," "cost savings") to quantify achievements.  
- **Grammar and Narrative**: Standardize numerical formats (e.g., use commas for large numbers) and ensure consistent tense usage.  
- **Professional Formatting**: Use consistent bullet styles, spacing, and section headers. Add clear section dividers for better readability.  
- **Career Objective**: Include a brief career objective at the top to align the CV with specific job goals.  
- **Skills Section**: Organize skills into subcategories (e.g., Technical Skills, Soft Skills) for clarity.  
- **Achievements Section**: Highlight key achievements with bold or italics to make them stand out.  
- **Education Section**: Add graduation dates for degrees and certifications.  
- **Languages Section**: Combine with Additional Qualifications or move to the end for better flow.
