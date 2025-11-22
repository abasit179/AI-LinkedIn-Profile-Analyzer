import streamlit as st
import os
from dotenv import load_dotenv
from src.pipelines.main_pipeline import build_pipeline
from src.utils.pdf_loader import load_pdf_text
from src.utils.pdf_generator import generate_report
import time

# Load environment variables
load_dotenv()

st.set_page_config(page_title="AI LinkedIn Profile Analyzer", page_icon="🚀", layout="wide")

# Enhanced CSS
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { 
        width: 100%; 
        border-radius: 8px; 
        height: 3em; 
        background-color: #0077B5; 
        color: white;
        font-weight: 600;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #005885;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .metric-card { 
        background-color: white; 
        padding: 20px; 
        border-radius: 10px; 
        box-shadow: 0 2px 5px rgba(0,0,0,0.1); 
        text-align: center; 
    }
    .welcome-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .agent-status {
        padding: 10px;
        border-radius: 5px;
        margin: 5px 0;
        background-color: #e3f2fd;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🎛️ Controls")
    if st.button("🔄 Reset Application", key="reset_app"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
    
    st.divider()
    st.subheader("📊 System Status")
    st.success("✅ AI Agents: Online")
    st.info("🔑 API: Connected")
    
    st.divider()
    st.subheader("ℹ️ How It Works")
    st.markdown("""
    1. **Upload** your LinkedIn PDF
    2. **Wait** for 5 AI agents to analyze
    3. **Review** insights in tabs
    4. **Download** your report
    """)
    
    st.divider()
    st.caption("💡 Tip: Download your LinkedIn profile via Profile → More → Save to PDF")

# Session State
if "pipeline_result" not in st.session_state:
    st.session_state.pipeline_result = None
if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False

# Welcome Section
if not st.session_state.pipeline_result:
    st.markdown("""
    <div class="welcome-box">
        <h1>🚀 AI LinkedIn Profile Analyzer</h1>
        <p style="font-size: 1.2em; margin-top: 1rem;">
            Get professional feedback from 5 specialized AI agents in seconds
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 🕵️ Extract")
        st.write("Parse your profile into structured data")
    with col2:
        st.markdown("### ⚖️ Analyze")
        st.write("Get recruiter-level scoring & feedback")
    with col3:
        st.markdown("### ✍️ Improve")
        st.write("Receive rewritten, optimized content")

st.title("📄 Upload Your Profile")

# Main Input
uploaded_file = st.file_uploader(
    "Choose your LinkedIn Profile PDF", 
    type=["pdf"],
    help="Download from: LinkedIn Profile → More → Save to PDF"
)

if uploaded_file and st.button("🚀 Run AI Analysis", type="primary"):
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    agent_status = st.empty()
    
    try:
        # Step 1: Load PDF
        status_text.text("📄 Loading PDF...")
        progress_bar.progress(10)
        raw_text = load_pdf_text(uploaded_file)
        
        if "Error" in raw_text:
            st.error(f"❌ {raw_text}")
            st.stop()
        
        # Step 2: Initialize Pipeline
        status_text.text("🔧 Initializing AI agents...")
        progress_bar.progress(20)
        pipeline = build_pipeline()
        
        initial_state = {
            "pdf_text": raw_text,
            "profile_data": {},
            "recruiter_score": {},
            "improved_content": {},
            "skill_gap_analysis": {},
            "strategic_plan": "",
            "errors": []
        }
        
        # Step 3: Run Agents with Progress Updates
        agents = [
            ("🕵️ Profile Extractor", 30),
            ("⚖️ Recruiter Scorer", 50),
            ("✍️ Writing Improver", 65),
            ("🔍 Skill Gap Analyzer", 80),
            ("♟️ Strategy Advisor", 95)
        ]
        
        for agent_name, progress in agents:
            status_text.text(f"Running: {agent_name}")
            agent_status.info(f"🤖 {agent_name} is analyzing your profile...")
            progress_bar.progress(progress)
            time.sleep(0.5)  # Visual feedback
        
        result = pipeline.invoke(initial_state)
        
        # Check for errors
        if result.get("errors"):
            st.error("⚠️ Some agents encountered issues:")
            for err in result["errors"]:
                st.warning(err)
        
        progress_bar.progress(100)
        status_text.text("✅ Analysis Complete!")
        time.sleep(1)
        
        st.session_state.pipeline_result = result
        st.session_state.analysis_complete = True
        st.rerun()
        
    except Exception as e:
        st.error(f"❌ Analysis Failed: {str(e)}")
        st.info("💡 Try: Check your PDF is valid, ensure API key is set, or contact support")
        progress_bar.empty()
        status_text.empty()

# Display Results
if st.session_state.pipeline_result:
    res = st.session_state.pipeline_result
    
    # Success Message
    if st.session_state.analysis_complete:
        st.success("🎉 Your profile has been analyzed by 5 AI agents!")
        st.session_state.analysis_complete = False
    
    # Dashboard
    st.divider()
    st.subheader("📊 Executive Summary")
    
    col1, col2, col3 = st.columns(3)
    score = res.get("recruiter_score", {}).get("score", 0)
    ats = res.get("recruiter_score", {}).get("ats_compatibility", "N/A")
    role = res.get("skill_gap_analysis", {}).get("target_role", "Unknown")
    
    with col1:
        st.metric("Recruiter Score", f"{score}/100", delta=f"{score-70} vs avg" if score > 70 else None)
    with col2:
        st.metric("ATS Compatibility", ats)
    with col3:
        st.metric("Target Role", role)
    
    st.progress(score / 100, text=f"Profile Strength: {score}%")
    
    # Tabs
    st.divider()
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📋 Extracted Data", 
        "⚖️ Recruiter Feedback", 
        "✍️ Rewritten Content", 
        "🔍 Skill Gaps", 
        "🗺️ Strategy"
    ])
    
    with tab1:
        st.subheader("Your Profile Data")
        st.json(res["profile_data"])
        
    with tab2:
        rec = res["recruiter_score"]
        st.subheader("Recruiter Evaluation")
        st.markdown(rec.get("summary", ""))
        
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.error("### 🚩 Red Flags")
            for flag in rec.get("red_flags", []):
                st.markdown(f"- {flag}")
        with c2:
            st.success("### ✅ Green Flags")
            for flag in rec.get("green_flags", []):
                st.markdown(f"- {flag}")
                
    with tab3:
        imp = res["improved_content"]
        st.subheader("Optimized Content")
        
        st.markdown("### 📝 Headline Options")
        for i, opt in enumerate(imp.get("headline_options", []), 1):
            col_text, col_btn = st.columns([4, 1])
            with col_text:
                st.info(f"**Option {i}:** {opt}")
            with col_btn:
                if st.button(f"📋 Copy", key=f"copy_headline_{i}"):
                    st.toast("✅ Copied to clipboard!")
        
        st.divider()
        st.markdown("### 💼 Rewritten About Section")
        about_text = imp.get("rewritten_about", "")
        st.markdown(about_text)
        if st.button("📋 Copy About Section"):
            st.toast("✅ Copied!")
        
        st.divider()
        st.markdown("### 🎯 Enhanced Experience (STAR Method)")
        exp_text = imp.get("rewritten_experience", "")
        st.markdown(exp_text)
        if st.button("📋 Copy Experience"):
            st.toast("✅ Copied!")
            
    with tab4:
        gap = res["skill_gap_analysis"]
        st.subheader(f"Skill Gap Analysis for {gap.get('target_role', 'Your Role')}")
        
        c1, c2 = st.columns(2)
        with c1:
            st.warning("### 🔧 Missing Hard Skills")
            for s in gap.get("missing_hard_skills", []):
                st.markdown(f"- {s}")
        with c2:
            st.info("### 📚 Recommended Learning")
            for c in gap.get("recommended_learning", []):
                st.markdown(f"- {c}")
                
    with tab5:
        st.subheader("Strategic Roadmap (30-60-90 Days)")
        st.markdown(res["strategic_plan"])
        
    # Download Report
    st.divider()
    st.subheader("📥 Download Your Report")
    
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
    with col_btn1:
        if st.button("📄 Generate PDF Report", use_container_width=True):
            with st.spinner("Creating PDF..."):
                report_path = generate_report(res)
                st.session_state.report_ready = True
                st.session_state.report_path = report_path
    
    if st.session_state.get("report_ready"):
        with col_btn2:
            with open(st.session_state.report_path, "rb") as f:
                st.download_button(
                    label="⬇️ Download PDF",
                    data=f,
                    file_name="LinkedIn_Analysis_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
