import streamlit as st
import PyPDF2
import docx
import cohere
import re

st.set_page_config(page_title="AI Job Analyzer Agent", layout="centered")

# Custom Title Styling
st.markdown("<h1 style='text-align: center; color: #4F46E5;'>💼 AI Job Analyzer Agent</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280;'>Upload your CV to receive an instant, AI-powered quality breakdown and industry readiness score.</p>", unsafe_allow_html=True)
st.write("---")

uploaded_file = st.file_uploader("Upload CV (PDF or DOCX)", type=["pdf", "docx"])

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
    return text

# Initialize V2 Client
co = cohere.ClientV2(api_key=st.secrets["COHERE_API_KEY"])

def analyze_cv_with_ai(cv_text):
    prompt = f"""
    You are an expert technical recruiter and HR auditor AI agent.
    Analyze the following raw CV text thoroughly. Identify missing elements (like clear contact details, clear summaries, metrics-driven outcomes, or professional formatting), detect grammar or narrative errors, and provide a numerical quality score out of 100 based on standard industry rules.

    Format your response exactly like this:
    [SCORE]: <Provide an integer score from 0 to 100 here>

    [ERRORS & MISSING DETAILS]:
    - <Detail 1>
    - <Detail 2>

    [FORMATTING & IMPROVEMENTS]:
    - <Suggestion 1>
    """
    
    response = co.chat(
        model='command-a-03-2025',
        messages=[{"role": "user", "content": prompt + f"\n\nCV Text:\n{cv_text}"}]
    )
    return response.message.content[0].text

if uploaded_file is not None:
    with st.spinner("🔍 Agent is auditing your CV credentials... Please wait."):
        cv_text = ""
        
        if uploaded_file.name.endswith('.pdf'):
            cv_text = extract_text_from_pdf(uploaded_file)
        elif uploaded_file.name.endswith('.docx'):  
            cv_text = extract_text_from_docx(uploaded_file) 

        if cv_text.strip() == "":
            st.error("Could not extract any readable text from this file.")
        else:
            report = analyze_cv_with_ai(cv_text)
            
            # --- ADVANCED UI PARSING LAYER ---
            # Extract score using regex
            score_match = re.search(r"\[SCORE\]:\s*(\d+)", report)
            score = score_match.group(1) if score_match else "N/A"
            
            # Split sections cleanly
            parts = report.split("[FORMATTING & IMPROVEMENTS]:")
            formatting_part = parts[1].strip() if len(parts) > 1 else "No recommendations provided."
            
            error_part_raw = parts[0].split("[ERRORS & MISSING DETAILS]:")
            errors_part = error_part_raw[1].strip() if len(error_part_raw) > 1 else "No structural errors found."
            
            st.success("🎉 Analysis Complete!")
            st.write("---")
            
            # 1. Visual Score Metrics Dashboard
            col1, col2 = st.columns([1, 2])
            with col1:
                st.metric(label="Overall Resume Score", value=f"{score} / 100")
            with col2:
                # Add contextual comment based on score performance
                try:
                    score_int = int(score)
                    if score_int >= 85:
                        st.balloons()
                        st.markdown("<p style='color:green; font-weight:bold; margin-top:25px;'>🔥 Excellent Standout Profile! Your profile is highly competitive.</p>", unsafe_allow_html=True)
                    elif score_int >= 70:
                        st.markdown("<p style='color:orange; font-weight:bold; margin-top:25px;'>📈 Solid Baseline. A few small tweaks will optimize visibility.</p>", unsafe_allow_html=True)
                    else:
                        st.markdown("<p style='color:red; font-weight:bold; margin-top:25px;'>⚠️ Action Required. Essential structural elements are missing.</p>", unsafe_allow_html=True)
                except:
                    st.write("")

            st.write("---")
            
            # 2. Color-Coded Feedback Blocks
            st.subheader("📋 Detailed Feedback Breakdown")
            
            with st.expander("❌ View Structural Errors & Missing Details", expanded=True):
                st.error(errors_part)
                
            with st.expander("💡 View Formatting & Content Improvements", expanded=True):
                st.info(formatting_part)
                
            st.write("---")
            
            # 3. Formatted Action Buttons Block
            col_btn, _ = st.columns([1, 1])
            with col_btn:
                st.download_button(
                    label="📥 Download Audit Report (.txt)",
                    data=report,
                    file_name="cv_analysis_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )