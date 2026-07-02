import streamlit as st
import pandas as pd
import subprocess
import os
import sys

# Page Config
st.set_page_config(
    page_title="Redrob Candidate Discovery",
    page_icon="🎯",
    layout="centered"
)

# Custom Styling
st.markdown("""<style>
.main-header {
    font-size: 2.5rem;
    font-weight: 700;
    color: #1E3A8A;
    margin-bottom: 0.5rem;
}
.sub-header {
    font-size: 1.1rem;
    color: #4B5563;
    margin-bottom: 2rem;
}
.stage-card {
    background-color: #F3F4F6;
    padding: 1.2rem;
    border-radius: 8px;
    border-left: 5px solid #2563EB;
    margin-bottom: 1rem;
}
.stage-title {
    font-weight: 600;
    color: #1E3A8A;
    margin-bottom: 0.3rem;
}
.stage-desc {
    font-size: 0.9rem;
    color: #374151;
}
</style>""", unsafe_allow_html=True)

# App Title & Description
st.markdown('<div class="main-header">🎯 Redrob Candidate Discovery</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">An automated 3-stage intelligence pipeline to filter, score, and rank candidates for ML & data engineering roles.</div>', unsafe_allow_html=True)

# Display Pipeline Stages
st.write("### ⚙️ Pipeline Architecture")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""<div class="stage-card">
    <div class="stage-title">1. Filter</div>
    <div class="stage-desc">
        Removes candidates inactive for > 6 months or working in HR, Marketing, or Sales roles.
    </div>
</div>""", unsafe_allow_html=True)

with col2:
    st.markdown("""<div class="stage-card">
    <div class="stage-title">2. Score</div>
    <div class="stage-desc">
        Calculates weights for location matches, experience (4-10 yrs), GitHub score, and career history.
    </div>
</div>""", unsafe_allow_html=True)

with col3:
    st.markdown("""<div class="stage-card">
    <div class="stage-title">3. Export</div>
    <div class="stage-desc">
        Selects the top 100 profiles, normalizes scores, generates summary reasonings, and exports to CSV.
    </div>
</div>""", unsafe_allow_html=True)

st.markdown("---")

# Execution Area
st.write("### 🚀 Pipeline Execution")

# Check if candidates.jsonl is present and display error if missing
dataset_missing = not os.path.exists("candidates.jsonl")
if dataset_missing:
    st.error("❌ **Dataset Missing**: `candidates.jsonl` was not found in the current directory.")
    st.info("💡 **How to solve**: Upload your `candidates.jsonl` file below to enable running the pipeline on Streamlit Cloud.")
    
    uploaded_file = st.file_uploader("Upload candidates.jsonl (supports up to 1GB)", type=["jsonl"])
    if uploaded_file is not None:
        with st.spinner("Saving uploaded file to directory (this may take a few moments)..."):
            with open("candidates.jsonl", "wb") as f:
                f.write(uploaded_file.getbuffer())
        st.success("🎉 File uploaded successfully! Ready to execute.")
        st.rerun()

if st.button("Execute Ranking Pipeline", type="primary", use_container_width=True, disabled=dataset_missing):
    # Use st.status to show step-by-step execution progress nicely
    with st.status("Executing pipeline stages...", expanded=True) as status:
        
        # Stage 1 Execution
        status.update(label="Stage 1: Filtering candidates...", state="running")
        res1 = subprocess.run([sys.executable, "step1_filter.py"], capture_output=True, text=True)
        if res1.returncode != 0:
            st.error(f"Error in step1_filter.py (Exit Code: {res1.returncode})")
            st.code(res1.stderr, language="bash")
            status.update(label="Pipeline failed at Stage 1", state="error")
            st.stop()
        st.write("✔️ **Stage 1 (Filter) Completed:**")
        st.code(res1.stdout.strip())
        
        # Stage 2 Execution
        status.update(label="Stage 2: Scoring and sorting candidates...", state="running")
        res2 = subprocess.run([sys.executable, "step2_scorer.py"], capture_output=True, text=True)
        if res2.returncode != 0:
            st.error(f"Error in step2_scorer.py (Exit Code: {res2.returncode})")
            st.code(res2.stderr, language="bash")
            status.update(label="Pipeline failed at Stage 2", state="error")
            st.stop()
        st.write("✔️ **Stage 2 (Scorer) Completed:**")
        st.code(res2.stdout.strip())
        
        # Stage 3 Execution
        status.update(label="Stage 3: Generating final ranked CSV...", state="running")
        res3 = subprocess.run([sys.executable, "step3_final_csv.py"], capture_output=True, text=True)
        if res3.returncode != 0:
            st.error(f"Error in step3_final_csv.py (Exit Code: {res3.returncode})")
            st.code(res3.stderr, language="bash")
            status.update(label="Pipeline failed at Stage 3", state="error")
            st.stop()
        st.write("✔️ **Stage 3 (Export) Completed:**")
        st.code(res3.stdout.strip())
        
        status.update(label="Pipeline execution completed successfully!", state="complete")
        
    st.success("🎉 Pipeline executed successfully!")

st.markdown("---")

# Load and display results automatically if they exist
csv_file = "team_submission.csv"
if os.path.exists(csv_file):
    st.write("### 📊 Final Ranked Candidates (Top 100)")
    df = pd.read_csv(csv_file)
    st.dataframe(df, use_container_width=True)
    
    # Download Button
    with open(csv_file, "rb") as file:
        st.download_button(
            label="📥 Download team_submission.csv",
            data=file,
            file_name="team_submission.csv",
            mime="text/csv",
            use_container_width=True
        )
else:
    st.info("No submission results found yet. Run the pipeline locally to generate and commit the results.")
