# Student Grade Management System
# Module End Assignment 1 - Python Programming

def calculate_average(marks):
    """Calculate and return the average of five subject marks."""
    return sum(marks) / len(marks)


def get_grade(average):
    """Return the grade based on the given average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def main():
    marks = []  # Store the five subject marks in a list.

    print("Student Grade Management System")
    print("Enter marks for 5 subjects (0 to 100).")

    # Collect and validate one mark at a time.
    for subject_number in range(1, 6):
        while True:
            user_input = input(f"Enter mark for subject {subject_number}: ")

            try:
                mark = float(user_input)  # Convert the input to a number.

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Invalid mark. Please enter a value between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

    # Use the functions to calculate the average and grade.
    average = calculate_average(marks)
    grade = get_grade(average)

    # Display the result with the average rounded to two decimal places.
    print("\n----- Student Result -----")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


# Start the program.
if __name__ == "__main__":
    main()

