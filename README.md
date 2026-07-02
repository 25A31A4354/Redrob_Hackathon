# Redrob Candidate Discovery Pipeline

An automated, intelligent 3-stage recruitment pipeline built to filter, score, and rank candidates for AI/ML and Data Engineering positions based on activity, background, coding signals, and experience building large-scale systems.

---

## ⚙️ Architecture Overview

The discovery pipeline is structured into three discrete stages, ensuring both memory-efficiency when handling large datasets and clear segregation of concerns:

### 1. Stage 1: Candidate Filtering (`step1_filter.py`)
Processes `candidates.jsonl` line-by-line to minimize RAM usage when dealing with large datasets (e.g., 400MB+). It applies two key filters:
* **Recency Filter**: Evaluates `redrob_signals.last_active_date`. Candidates whose last activity is older than 6 months from the processing date are skipped.
* **Role Filter**: Evaluates `profile.current_title`. Candidates whose current title includes **HR**, **Marketing**, or **Sales** are skipped.
* **Output**: Writes matching profiles to `good_candidates.jsonl`.

### 2. Stage 2: Feature-Based Scoring (`step2_scorer.py`)
Computes a custom multi-dimensional `phase2_score` (ranging from 0 to 100 points) for every remaining candidate using the following rubric:
* **Location/Relocation Match (20 pts)**: Awarded if the location contains "Pune" or "Noida" (case-insensitive) OR if the candidate is willing to relocate.
* **Experience Fit (20 pts)**: Awarded if the candidate has between 4.0 and 10.0 years of experience (inclusive).
* **GitHub Activity Score (Up to 20 pts)**: If `github_activity_score > 0`, adds `score * 0.2` to the total points.
* **Systems Built Keyword Check (Up to 40 pts)**: Evaluates the entire career history array for target industry terms (`'recommendation', 'ranking', 'llm', 'embeddings', 'retrieval', 'fine-tuning'`). Awarded 10 points per unique keyword found.
* **Output**: Sorts all processed candidates descending by score and exports the **Top 300** to `top_300_candidates.json`.

### 3. Stage 3: Ranking & Final Formatting (`step3_final_csv.py`)
Prepares the final submission file:
* **Selection**: Selects the Top 100 candidates.
* **Score Scaling**: Divides `phase2_score` by 100 to map it to a float between 0.0 and 1.0 (rounded to 4 decimal places).
* **Reasoning Summaries**: Dynamically creates a summary explanation: `[current_title] with [years_of_experience] yrs experience. Location: [location]. Strong GitHub activity and proven experience building ML/Data systems.`
* **Output**: Generates `team_submission.csv` with headers `candidate_id, rank, score, reasoning`.

---

## 🚀 How to Run the Pipeline

### Prerequisites
Make sure you have Python 3.9+ and the package requirements installed:
```bash
pip install -r requirements.txt
```

### Running Locally via Terminal
You can run the stages in sequence from your command line:
```bash
python step1_filter.py
python step2_scorer.py
python step3_final_csv.py
```

### Running the Streamlit App (Recommended)
Launch the interactive Streamlit user interface locally to execute the pipeline visually:
```bash
streamlit run streamlit_app.py
```
This launches a browser window where you can:
1. View the pipeline architecture.
2. Click **Execute Ranking Pipeline** to run the execution logic in order.
3. Review the execution outputs of each step in real time.
4. Interact with the resulting Top 100 candidates table.
5. Download `team_submission.csv` directly with a single click.

---

## 📽️ Demo Video
[Insert Link to Demo Video Here]
