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
