# student_grade_calculator.py

# Input collection
student_name = input("Enter student name: ")
maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

# Validate marks (0-100 range for all subjects)
if maths < 0 or maths > 100 or science < 0 or science > 100 or english < 0 or english > 100:
    print("Invalid marks entered")
else:
    # Calculate total and average
    total_marks = maths + science + english
    average = total_marks / 3
    
    # Check pass/fail (any subject < 40 = fail)
    if maths < 40 or science < 40 or english < 40:
        status = "FAIL"
        print(f"Student Name: {student_name}")
        print(f"Total Marks: {int(total_marks)}")
        print(f"Percentage: {average:.2f}")
        print(f"Status: {status}")
    else:
        status = "PASS"
        
        # Assign grade based on average
        if average >= 75:
            grade = "A"
        elif average >= 60:
            grade = "B"
        else:  # 40 <= average < 60
            grade = "C"
        
        # Display all results
        print(f"Student Name: {student_name}")
        print(f"Total Marks: {int(total_marks)}")
        print(f"Percentage: {average:.2f}")
        print(f"Status: {status}")
        print(f"Grade: {grade}")
