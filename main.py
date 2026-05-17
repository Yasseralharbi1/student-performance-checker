from grading import is_valid_score, classify_score
from report_writer import build_report, save_report
from student_info import get_additional_info  # Add this line at the top

try:
    student_name = input("Enter student name: ").strip()
    if student_name == "":
        print("Student name cannot be empty.")
    else:
        age, location = get_additional_info() # Add this line here
        
        score = float(input("Enter student score from 0 to 100: "))
        if not is_valid_score(score):
            print("Score must be between 0 and 100.")
        else:
            status = classify_score(score)
            report = build_report(student_name, score, status)
            filename = save_report(student_name, report)

            print(f"Age: {age}, Location: {location}") # Add this line to see the output
            print(report)
            print(f"Report saved to: {filename}")
except ValueError:
    print("Invalid input. Score must be a number.")