def process_scores(students):
    # Task 1: Calculate averages rounded to 2 decimal places
    averages = {}
    for name, scores in students.items():
        avg = sum(scores) / len(scores)
        averages[name] = round(avg, 2)
    return averages

def classify_grades(averages):
    # Task 2: Define thresholds inside the function
    grade_a = 90
    grade_b = 75
    grade_c = 60
    
    classified = {}
    for name, avg in averages.items():
        if avg >= grade_a:
            letter = 'A'
        elif avg >= grade_b:
            letter = 'B'
        elif avg >= grade_c:
            letter = 'C'
        else:
            letter = 'F'
        classified[name] = (avg, letter)
    return classified

def generate_report(classified, passing_avg=70):
    # Task 3: Print the report and return total passed
    print("\n===== Student Grade Report =====")
    total_students = len(classified)
    passed_count = 0
    
    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed_count += 1
        print(f"{name:<8} | Avg: {avg:<6.2f} | Grade: {grade} | Status: {status}")
        
    print("=" * 32)
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {total_students - passed_count}")
    return passed_count

# Main Block: Calling the functions in sequence
if __name__ == "__main__":
    # Test data based on your screenshot example
    input_data = {
        "Jananni": [86.25, 86.25], 
        "Hari": [62.5, 62.5],
        "Arun": [96.25, 96.25]
    }
    
    # Sequence: Task 1 -> Task 2 -> Task 3
    avg_results = process_scores(input_data)
    grade_results = classify_grades(avg_results)
    generate_report(grade_results)