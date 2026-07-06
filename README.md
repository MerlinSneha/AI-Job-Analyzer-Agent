# 💼 AI Job Analyzer Agent (Exercise 1)

An automated, AI-powered HR audit agent built with **Streamlit** and the **Cohere LLM API (v2)**. This tool extracts raw text from uploaded resumes (PDF/DOCX), processes the metadata layout, evaluates professional standards, and delivers a dynamic, color-coded readiness score alongside structural feedback.

---

## 🚀 Key Features
* **Multi-Format Extraction:** Seamlessly parses text data from both `.pdf` and `.docx` professional formats.
* **Intelligent Resume Auditing:** Utilizes advanced LLMs to audit structural gaps, missing metrics, and layout inconsistencies.
* **Interactive Dashboard UI:** Implements custom color-coded status banners, dynamic metric counters (`st.metric`), and clean drop-down expanders.
* **Secure Architecture:** Built with isolated environment variable controls using Streamlit's hidden token mapping to prevent API key exposure.
* **One-Click Export:** Instantly downloads structured text audit records straight to your local system.

---

## 🛠️ Tech Stack & Architecture
* **Frontend UI:** Streamlit Framework
* **AI Orchestration Engine:** Cohere API (ClientV2 (`command-a-03-2025`))
* **Text Extraction Pipelines:** PyPDF2 & python-docx
* **Data Validations:** Regular Expressions (`re`) & Pydantic structural parsing

---

## ⚙️ How It Works (Local Setup)

To test or run this pipeline locally on your machine, follow these steps:

### 1. Clone the repository
```bash
git clone [https://github.com/YOUR_USERNAME/AI-Job-Analyzer-Agent.git](https://github.com/YOUR_USERNAME/AI-Job-Analyzer-Agent.git)
cd AI-Job-Analyzer-Agent
-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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
