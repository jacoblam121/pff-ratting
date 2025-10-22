#!/usr/bin/env python3
"""
Sort QB PFF grades CSV by grade (descending)
"""

import csv
from operator import itemgetter

# Read the CSV
with open('qb_pff_grades_2025.csv', 'r') as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Separate rows with grades from rows without
with_grades = []
without_grades = []

for row in data:
    if row['grade'] == 'N/A':
        without_grades.append(row)
    else:
        # Convert grade to float for sorting
        row['grade_float'] = float(row['grade'])
        with_grades.append(row)

# Sort by grade (descending)
with_grades.sort(key=lambda x: x['grade_float'], reverse=True)

# Remove the temporary grade_float field
for row in with_grades:
    del row['grade_float']

# Combine sorted with_grades and without_grades
sorted_data = with_grades + without_grades

# Write sorted CSV
with open('qb_pff_grades_2025_sorted.csv', 'w', newline='') as f:
    fieldnames = ['name', 'grade', 'rank', 'pff_url']
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()
    for row in sorted_data:
        writer.writerow(row)

print("✓ Sorted CSV created: qb_pff_grades_2025_sorted.csv")
print(f"\nTop 10 QBs by PFF Grade (2025 Season):")
print("=" * 50)
for i, row in enumerate(with_grades[:10], 1):
    print(f"{i:2}. {row['name']:20} - {row['grade']:5} (Rank {row['rank']})")

print(f"\n\nQBs with missing data: {len(without_grades)}")
for row in without_grades:
    print(f"  - {row['name']}")
