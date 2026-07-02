import json

def calculate_phase2_score(candidate):
    score = 0.0
    profile = candidate.get('profile', {})
    signals = candidate.get('redrob_signals', {})
    
    # Rule 1: Location Match (0 to 20 points)
    # Check if location contains 'Pune' or 'Noida' (case-insensitive),
    # or if willing_to_relocate is True (checking both profile and redrob_signals for safety)
    location = (profile.get('location') or '').lower()
    willing_to_relocate = profile.get('willing_to_relocate') or signals.get('willing_to_relocate') or False
    if 'pune' in location or 'noida' in location or willing_to_relocate is True:
        score += 20.0
        
    # Rule 2: Experience (0 to 20 points)
    # Check if profile.years_of_experience is between 4.0 and 10.0 (inclusive)
    years = profile.get('years_of_experience')
    if years is not None:
        try:
            years = float(years)
            if 4.0 <= years <= 10.0:
                score += 20.0
        except ValueError:
            pass
            
    # Rule 3: Scrappy Coder Signal (0 to 20 points)
    # Check redrob_signals.github_activity_score.
    # If it is greater than 0, add (score * 0.2). If -1 or missing, add 0.
    github_score = signals.get('github_activity_score')
    if github_score is not None:
        try:
            github_score = float(github_score)
            if github_score > 0:
                score += github_score * 0.2
        except ValueError:
            pass
            
    # Rule 4: Systems Built (0 to 40 points)
    # Convert career_history array to a single lowercase string.
    # Check for presence of 'recommendation', 'ranking', 'llm', 'embeddings', 'retrieval', 'fine-tuning'.
    # Add 10 points for each unique keyword found, max 40 points.
    career_history = candidate.get('career_history', [])
    history_str = json.dumps(career_history).lower()
    
    keywords = ['recommendation', 'ranking', 'llm', 'embeddings', 'retrieval', 'fine-tuning']
    unique_words_found = 0
    for kw in keywords:
        if kw in history_str:
            unique_words_found += 1
            
    score += min(40.0, unique_words_found * 10.0)
    
    return score

def main():
    candidates = []
    
    # Read good_candidates.jsonl line-by-line
    with open('good_candidates.jsonl', 'r') as infile:
        for line in infile:
            if not line.strip():
                continue
            try:
                candidate = json.loads(line)
                score = calculate_phase2_score(candidate)
                candidate['phase2_score'] = score
                candidates.append(candidate)
            except json.JSONDecodeError:
                continue
                
    # Sort candidates by phase2_score descending
    candidates.sort(key=lambda x: x.get('phase2_score', 0.0), reverse=True)
    
    # Take the top 300 candidates
    top_300 = candidates[:300]
    
    # Save as a standard JSON list to top_300_candidates.json
    with open('top_300_candidates.json', 'w') as outfile:
        json.dump(top_300, outfile, indent=2)
        
    if top_300:
        print(f"Highest phase2_score achieved: {top_300[0]['phase2_score']:.2f}")
    else:
        print("No candidates found.")

if __name__ == '__main__':
    main()
