# Student Grade System (GPA Calculator)

def get_grade_and_points(score):
    """Convert a score to a grade and grade point."""
    if 70 <= score <= 100:
        return "A", 5
    elif 60 <= score <= 69:
        return "B", 4
    elif 50 <= score <= 59:
        return "C", 3
    elif 45 <= score <= 49:
        return "D", 2
    elif 40 <= score <= 44:
        return "E", 1
    elif 0 <= score <= 39:
        return "F", 0
    else:
        return None, None

def calculate_gpa(courses):
    """Calculate GPA from a list of course dictionaries."""
    total_grade_points = 0
    total_credit_units = 0

    for course in courses:
        total_grade_points += course["grade_point"] * course["credit_unit"]
        total_credit_units += course["credit_unit"]

    if total_credit_units == 0:
        return 0

    gpa = total_grade_points / total_credit_units
    return round(gpa, 2)

def run_gpa_calculator():
    """Main GPA calculator program."""
    print("=" * 40)
    print("    Student Grade System (GPA Calculator)")
    print("=" * 40)

    courses = []  # List to store all course data

    while True:
        print("\nEnter course details (or type 'done' to finish):\n")

        # Get course name
        course_name = input("Course name: ").strip()
        if course_name.lower() == "done":
            break

        # Get and validate score
        try:
            score = float(input("Score: "))
            if not (0 <= score <= 100):
                print("Score must be between 0 and 100.")
                continue
        except ValueError:
            print("Invalid score! Please enter a number.")
            continue

        # Get and validate credit unit
        try:
            credit_unit = int(input("Credit Unit: "))
            if credit_unit <= 0:
                print("Credit unit must be a positive number.")
                continue
        except ValueError:
            print("Invalid credit unit! Please enter a whole number.")
            continue

        # Get grade and grade point
        grade, grade_point = get_grade_and_points(score)
        if grade is None:
            print("Invalid score entered.")
            continue

        # Store course data in a dictionary
        course = {
            "name": course_name,
            "score": score,
            "credit_unit": credit_unit,
            "grade": grade,
            "grade_point": grade_point
        }
        courses.append(course)

        print(f"Grade: {grade} (Grade Point: {grade_point})")

    # Display results if courses were entered
    if not courses:
        print("\nNo courses entered. Exiting.")
        return

    print("\n" + "=" * 40)
    print("         RESULT SUMMARY")
    print("=" * 40)
    print(f"{'Course':<12} {'Score':<8} {'Credit':<8} {'Grade':<8} {'Points'}")
    print("-" * 40)

    for course in courses:
        print(f"{course['name']:<12} {course['score']:<8} {course['credit_unit']:<8} {course['grade']:<8} {course['grade_point']}")

    # Calculate and display GPA
    gpa = calculate_gpa(courses)
    total_units = sum(c["credit_unit"] for c in courses)

    print("-" * 40)
    print(f"Total Credit Units: {total_units}")
    print(f"\nFinal GPA = {gpa}")

    # Classify GPA
    if gpa >= 4.5:
        classification = "First Class"
    elif gpa >= 3.5:
        classification = "Second Class Upper"
    elif gpa >= 2.5:
        classification = "Second Class Lower"
    elif gpa >= 1.5:
        classification = "Third Class"
    else:
        classification = "Fail"

    print(f"Classification: {classification}")
    print("=" * 40)

# Run the GPA calculator
run_gpa_calculator()
