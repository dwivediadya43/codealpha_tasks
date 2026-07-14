import csv

new_rows = [
    ["When is the submission deadline?", "The deadline for the submission is the end of the month."],
    ["What is the deadline?", "The deadline for the submission is the end of the month."],
    ["Submission deadline", "The deadline for the submission is the end of the month."],
    ["What is the eligibility criteria?", "The eligibility criteria is mentioned on the official site."],
    ["Who is eligible?", "The eligibility criteria is mentioned on the official site."],
    ["Eligibility criteria", "The eligibility criteria is mentioned on the official site."]
]

filepath = "faq_data.csv"

with open(filepath, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    for row in new_rows:
        writer.writerow(row)

print("Added new submission and eligibility entries.")
