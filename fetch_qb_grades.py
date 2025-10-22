#!/usr/bin/env python3
"""
Fetch PFF grades for 2025 NFL quarterbacks
Uses web search to find PFF URLs and scrape grades
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
import re
from typing import List, Dict, Optional

# List of all QBs who have played in 2025 NFL season
QBS = [
    # Starting QBs
    "Patrick Mahomes",
    "Joe Burrow",
    "Lamar Jackson",
    "Josh Allen",
    "Jalen Hurts",
    "Jayden Daniels",
    "Matthew Stafford",
    "Justin Herbert",
    "Jared Goff",
    "Geno Smith",
    "Brock Purdy",
    "Jordan Love",
    "Baker Mayfield",
    "C.J. Stroud",
    "Kyler Murray",
    "Trevor Lawrence",
    "Dak Prescott",
    "Tua Tagovailoa",
    "Bo Nix",
    "Bryce Young",
    "J.J. McCarthy",
    "Drake Maye",
    "Michael Penix Jr.",
    "Caleb Williams",
    "Cameron Ward",
    "Sam Darnold",
    "Russell Wilson",
    "Justin Fields",
    "Joe Flacco",
    "Anthony Richardson",
    "Mason Rudolph",
    "Tyler Shough",
    # Backup QBs who have started
    "Cooper Rush",
    "Carson Wentz",
    "Mac Jones",
    "Jake Browning",
    "Tyrod Taylor",
    "Jacoby Brissett",
    "Marcus Mariota",
    "Dillon Gabriel",
]

def fetch_pff_grade_from_url(url: str, player_name: str) -> Optional[float]:
    """Fetch PFF grade from a player's PFF URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        print(f"  Fetching: {url}")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        # Look for the grade - it's usually in a specific element
        # Try multiple patterns as PFF's structure may vary

        # Pattern 1: Look for "Overall Grade '25" or similar
        grade_elements = soup.find_all(['div', 'span', 'p'], string=re.compile(r"'25|2025"))

        # Pattern 2: Look for large numbers that could be grades (typically 0-100)
        # Common PFF grade format
        grade_pattern = re.compile(r'\b([0-9]{1,2}(?:\.[0-9])?)\b')

        # Try to find the overall grade
        # PFF grades are typically shown prominently near the top

        # Look for specific class names or data attributes
        # This is a simplified approach - real scraping would need inspection
        grade_divs = soup.find_all(['div', 'span'], class_=re.compile(r'grade|score|rating', re.I))

        for div in grade_divs[:5]:  # Check first few matches
            text = div.get_text(strip=True)
            match = re.search(r'\b([0-9]{1,3}(?:\.[0-9])?)\b', text)
            if match:
                potential_grade = float(match.group(1))
                # PFF grades are typically 0-100
                if 0 <= potential_grade <= 100:
                    print(f"  Found grade: {potential_grade}")
                    return potential_grade

        # If we can't find it automatically, print the page for debugging
        print(f"  Could not automatically extract grade for {player_name}")
        print(f"  URL: {url}")
        return None

    except Exception as e:
        print(f"  Error fetching grade: {e}")
        return None

def main():
    """Main function to fetch all QB grades and write to CSV"""
    print("=" * 60)
    print("PFF QB Grades Fetcher - 2025 NFL Season")
    print("=" * 60)
    print(f"\nFetching grades for {len(QBS)} quarterbacks...")
    print("\nNOTE: This script requires the PFF player URLs.")
    print("You'll need to manually search or provide URLs for each player.")
    print("\nFor now, creating template CSV with QB names...")

    results = []

    # For demonstration, let's try Sam Darnold as an example
    example_url = "https://www.pff.com/nfl/players/sam-darnold/29048"
    example_grade = fetch_pff_grade_from_url(example_url, "Sam Darnold")

    # Create initial results list
    for qb in QBS:
        results.append({
            'name': qb,
            'grade': None,  # Will be filled in
            'pff_url': ''   # Will be filled in
        })

    # Write to CSV
    output_file = 'qb_pff_grades_2025.csv'
    with open(output_file, 'w', newline='') as csvfile:
        fieldnames = ['name', 'grade', 'pff_url']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for result in results:
            writer.writerow(result)

    print(f"\n✓ Template CSV created: {output_file}")
    print(f"  Contains {len(QBS)} quarterbacks")
    print("\nNext steps:")
    print("  1. Need to find PFF URLs for each QB")
    print("  2. Fetch grades from each URL")
    print("  3. Update CSV with grades")
    print("  4. Sort by grade")

if __name__ == "__main__":
    main()
