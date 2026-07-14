import csv

typo_rows = [
    ["eligiblity", "The eligibility criteria is mentioned on the official site."],
    ["eliglity", "The eligibility criteria is mentioned on the official site."],
    ["eliglibity", "The eligibility criteria is mentioned on the official site."],
    ["submisiion", "The deadline for the submission is the end of the month."],
    ["submision", "The deadline for the submission is the end of the month."],
    ["submision deadline", "The deadline for the submission is the end of the month."],
    ["eligiblity criteria", "The eligibility criteria is mentioned on the official site."]
]

filepath = "faq_data.csv"

with open(filepath, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    for row in typo_rows:
        writer.writerow(row)

print("Added typo variations.")
