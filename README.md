# Student Marks Analyzer

A Python program that reads student marks from a CSV file and
creates a result report for a class teacher.

## What it does
- Calculates the total and average marks
- Counts how many students passed (35 or more) and failed
- Finds the topper
- Gives each student a grade: A (80+), B (60-79), C (35-59), Fail (below 35)
- Lists the names of the students who failed
- Saves a summary to report.txt

## Input format
A CSV file with a header line:
...
name,marks
susheel,95
raju,88

## How to run
1. Keep students.csv and marks_analyzer.py in the same folder.
2. Run: python marks_analyzer.py

## Example output
Total: 645
Average: 64.5
Passed: 8
Failed: 2
Topper: susheel (95)
Failed names: ['krishna', 'mittu']

## What I learned
- I learned to read a CSV file and loop through each row.
- A mistake I made was adding the mark instead of adding 1 to the counter.
- Next I want to learn Pandas and SQL.
