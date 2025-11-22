
"""GradeBook Analyzer - gradebook.py
Author: Vibhash Kumar Giri
Roll No: 2501010069
Course: B. Tech CSE Core Section B
Assignment: Programming for Problem Solving using Python - GradeBook Analyzer
"""

import csv
import statistics
import sys

def print_welcome():
    print("""\nGradeBook Analyzer
By: Vibhash Kumar Giri (Roll: 2501010069)
Options:
1) Manual entry of student names and marks
2) Load students from a CSV file (name,marks)
3) Exit
""")


def read_manual_entries():
    print("Enter student data. Type 'done' as name when finished.")
    marks = {}
    while True:
        name = input("Student name: ").strip()
        if name.lower() == 'done':
            break
        if not name:
            print("Name cannot be empty.")
            continue
        try:
            score = float(input("Marks (0-100): ").strip())
        except ValueError:
            print("Please enter a numeric score.")
            continue
        marks[name] = max(0, min(100, score))
    return marks

def read_csv_file(path):
    marks = {}
    try:
        with open(path, newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if not row:
                    continue
                name = row[0].strip()
                try:
                    score = float(row[1])
                except Exception:
                    # skip invalid rows
                    continue
                marks[name] = max(0, min(100, score))
    except FileNotFoundError:
        print(f"CSV file not found: {path}")
    return marks

# Task 3 functions
def calculate_average(marks_dict):
    if not marks_dict:
        return 0.0
    return statistics.mean(marks_dict.values())

def calculate_median(marks_dict):
    if not marks_dict:
        return 0.0
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    if not marks_dict:
        return (None, 0.0)
    max_name = max(marks_dict, key=lambda k: marks_dict[k])
    return (max_name, marks_dict[max_name])

def find_min_score(marks_dict):
    if not marks_dict:
        return (None, 0.0)
    min_name = min(marks_dict, key=lambda k: marks_dict[k])
    return (min_name, marks_dict[min_name])

# Task 4: grading
def assign_grades(marks_dict):
    grades = {}
    distribution = {'A':0,'B':0,'C':0,'D':0,'F':0}
    for name, score in marks_dict.items():
        if score >= 90:
            g = 'A'
        elif score >= 80:
            g = 'B'
        elif score >= 70:
            g = 'C'
        elif score >= 60:
            g = 'D'
        else:
            g = 'F'
        grades[name] = g
        distribution[g] += 1
    return grades, distribution

# Task 5: pass/fail using list comprehensions
def pass_fail_lists(marks_dict, pass_mark=40):
    passed_students = [name for name, s in marks_dict.items() if s >= pass_mark]
    failed_students = [name for name, s in marks_dict.items() if s < pass_mark]
    return passed_students, failed_students

# Task 6: printing table and loop
def print_results_table(marks_dict, grades_dict):
    print("\n{:<25} {:>6} {:>7}".format('Name','Marks','Grade'))
    print('-'*44)
    for name, score in sorted(marks_dict.items(), key=lambda x: x[0]):
        g = grades_dict.get(name, 'N/A')
        print(f"{name:<25} {score:6.1f} {g:7}")
    print('-'*44)

def export_csv(marks_dict, grades_dict, outpath):
    with open(outpath,'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Name','Marks','Grade'])
        for name, score in marks_dict.items():
            writer.writerow([name, score, grades_dict.get(name,'')])
    print(f"Exported final grade table to {outpath}")


def perform_analysis(marks):
    if not marks:
        print("No student data to analyze.")
        return
    avg = calculate_average(marks)
    med = calculate_median(marks)
    max_name, max_score = find_max_score(marks)
    min_name, min_score = find_min_score(marks)
    grades, distribution = assign_grades(marks)
    passed, failed = pass_fail_lists(marks)

    print(f"\nStatistics:\nAverage: {avg:.2f}\nMedian: {med:.2f}\nMax: {max_name} ({max_score})\nMin: {min_name} ({min_score})")
    print('\nGrade Distribution:')
    for k in ['A','B','C','D','F']:
        print(f"{k}: {distribution.get(k,0)}")
    print(f"\nPassed ({len(passed)}): {', '.join(passed) if passed else 'None'}")
    print(f"Failed ({len(failed)}): {', '.join(failed) if failed else 'None'}")

    print_results_table(marks, grades)

    choice = input("Do you want to export the final grade table to CSV? (y/n): ").strip().lower()
    if choice == 'y':
        outpath = input("Enter output CSV filename (default: final_grades.csv): ").strip() or 'final_grades.csv'
        export_csv(marks, grades, outpath)


def main():
    while True:
        print_welcome()
        choice = input("Select option (1/2/3): ").strip()
        if choice == '1':
            marks = read_manual_entries()
            perform_analysis(marks)
            input('\nPress Enter to return to menu...')
        elif choice == '2':
            path = input("Enter CSV path (default: students.csv): ").strip() or 'students.csv'
            marks = read_csv_file(path)
            if marks:
                perform_analysis(marks)
            else:
                print("No valid data loaded from CSV.")
            input('\nPress Enter to return to menu...')
        elif choice == '3':
            print("Exiting GradeBook Analyzer. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid selection. Try again.")


if __name__ == '__main__':
    main()
