#!/usr/bin/env python3
"""
Collect PFF data for all 2025 NFL QBs
This file tracks the progress of data collection
"""

# Data collected so far
qb_grades = {
    "Sam Darnold": {"grade": 92.0, "rank": "1/58", "url": "https://www.pff.com/nfl/players/sam-darnold/29048"},
    "Josh Allen": {"grade": 85.9, "rank": "5/58", "url": "https://www.pff.com/nfl/players/josh-allen/46601"},
    "Jalen Hurts": {"grade": 84.0, "rank": "7/58", "url": "https://www.pff.com/nfl/players/jalen-hurts/40291"},
    "Jayden Daniels": {"grade": 76.5, "rank": "14/58", "url": "https://www.pff.com/nfl/players/jayden-daniels/97993"},
    "Patrick Mahomes": {"grade": 74.8, "rank": "19/58", "url": "https://www.pff.com/nfl/players/patrick-mahomes/11765"},
    "Jared Goff": {"grade": 66.5, "rank": "31/58", "url": "https://www.pff.com/nfl/players/jared-goff/10635"},
    "C.J. Stroud": {"grade": 62.9, "rank": "39/58", "url": "https://www.pff.com/nfl/players/cj-stroud/129759"},
}

# QBs still need to find
qbs_to_find = [
    "Joe Burrow",
    "Lamar Jackson",
    "Matthew Stafford",
    "Justin Herbert",
    "Geno Smith",
    "Brock Purdy",
    "Jordan Love",
    "Baker Mayfield",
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
    "Russell Wilson",
    "Justin Fields",
    "Joe Flacco",
    "Anthony Richardson",
    "Mason Rudolph",
    "Tyler Shough",
    "Cooper Rush",
    "Carson Wentz",
    "Mac Jones",
    "Jake Browning",
    "Tyrod Taylor",
    "Jacoby Brissett",
    "Marcus Mariota",
    "Dillon Gabriel",
]

print(f"Collected: {len(qb_grades)} QBs")
print(f"Remaining: {len(qbs_to_find)} QBs")
print(f"Total: {len(qb_grades) + len(qbs_to_find)} QBs")
