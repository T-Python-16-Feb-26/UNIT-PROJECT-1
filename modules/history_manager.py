from models.report import Report
from data.health_ranges import TEST_NAMES

def fetch_user_history(username):
    
    return Report.load_user_history(username)

def display_history_summary(reports):
   
    if not reports:
        return 

    output_lines = []
    output_lines.append("\n  --- RECORD HISTORY ---")
    
    for index, r in enumerate(reports):
        output_lines.append(f"  [Report #{index + 1}]  Date: {r.date}")
        for test_key, val in r.values.items():
         
            test_name = TEST_NAMES.get(test_key, test_key.replace("_", " ").title())
            output_lines.append(f"    - {test_name}: {val}")
        output_lines.append("-" * 35)

    return "\n".join(output_lines)

def analyze_recent_trends(username):
   
    all_reports = fetch_user_history(username)

    if len(all_reports) < 2:
        return 

    prev_report = all_reports[-2]
    latest_report = all_reports[-1]
    trend_analysis = []
    
    trend_analysis.append(f"\n  Comparing report from {prev_report.date} to {latest_report.date}:")
    trend_analysis.append("  " + "=" * 50)

   
    combined_keys = list(dict.fromkeys(
        list(prev_report.values.keys()) + list(latest_report.values.keys())
    ))

    for key in combined_keys:
        name = TEST_NAMES.get(key, key.replace("_", " ").title())
        old_val = prev_report.values.get(key)
        new_val = latest_report.values.get(key)

        if old_val is not None and new_val is not None:
            difference = new_val - old_val
        
            if abs(difference) < 0.01:
                trend_analysis.append(f"    {name}: Stable (no significant change)")
            elif difference > 0:
                trend_analysis.append(f"    {name}: Increased by +{difference:.2f}")
            else:
                trend_analysis.append(f"    {name}: Decreased by {difference:.2f}")
        
        elif new_val is not None:
            trend_analysis.append(f"    {name}: {new_val} (New marker detected)")
        else:
            trend_analysis.append(f"    {name}: Not present in the latest report")

    return "\n".join(trend_analysis)