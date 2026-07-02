import json
import csv

def main():
    # Load the top_300_candidates.json file
    with open('top_300_candidates.json', 'r') as infile:
        candidates = json.load(infile)
        
    # Take ONLY the first 100 candidates
    top_100 = candidates[:100]
    
    # Create and write to team_submission.csv
    with open('team_submission.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['candidate_id', 'rank', 'score', 'reasoning']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        
        for idx, candidate in enumerate(top_100):
            rank = idx + 1
            candidate_id = candidate.get('candidate_id', '')
            
            # Calculate score (phase2_score divided by 100, rounded to 4 decimal places)
            raw_score = candidate.get('phase2_score', 0.0)
            score = round(raw_score / 100.0, 4)
            
            # Safely extract profile details
            profile = candidate.get('profile', {})
            current_title = profile.get('current_title', 'Candidate')
            years_exp = profile.get('years_of_experience', 0)
            location = profile.get('location', 'Unknown')
            
            # Generate reasoning string exactly as specified
            reasoning = f"{current_title} with {years_exp} yrs experience. Location: {location}. Strong GitHub activity and proven experience building ML/Data systems."
            
            writer.writerow({
                'candidate_id': candidate_id,
                'rank': rank,
                'score': score,
                'reasoning': reasoning
            })
            
    print('Success! team_submission.csv has been created.')

if __name__ == '__main__':
    main()
