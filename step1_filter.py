import json
import datetime

def main():
    # Setup today's date dynamically
    today = datetime.date.today()
    
    # Calculate exactly 6 months ago
    month = today.month - 6
    year = today.year
    if month <= 0:
        month += 12
        year -= 1
        
    day = today.day
    while True:
        try:
            six_months_ago = datetime.date(year, month, day)
            break
        except ValueError:
            day -= 1
            
    kept_count = 0
    
    with open('candidates.jsonl', 'r') as infile, open('good_candidates.jsonl', 'w') as outfile:
        for line in infile:
            if not line.strip():
                continue
                
            candidate = json.loads(line)
            
            # Check 1: redrob_signals.last_active_date
            last_active_str = candidate.get('redrob_signals', {}).get('last_active_date', '')
            if not last_active_str:
                continue
                
            try:
                last_active_date = datetime.datetime.strptime(last_active_str, "%Y-%m-%d").date()
            except ValueError:
                continue
                
            if last_active_date < six_months_ago:
                continue
                
            # Check 2: profile.current_title
            current_title = candidate.get('profile', {}).get('current_title', '')
            if not current_title:
                continue
                
            # Skip if the title contains 'HR', 'Marketing', or 'Sales'
            if any(keyword in current_title for keyword in ["HR", "Marketing", "Sales"]):
                continue
                
            # Write to output file
            outfile.write(line)
            kept_count += 1
            
    print(f"Total candidates kept: {kept_count}")

if __name__ == '__main__':
    main()
