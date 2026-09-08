# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 8
# Topic: Lists of Dictionaries, Loops, and Functions
# =============================================================================
#
# TASK: Student Record Management System
#
# Build a console-based program that stores and manages student information.
# Each student record must contain:
#
#   - Name   : the student's full name (text)
#   - ID     : a unique student ID number (e.g. 20240001)
#   - Scores : a list of scores from multiple assessments (e.g. [75, 88, 90])
#
# -----------------------------------------------------------------------------
# FEATURES YOUR PROGRAM MUST SUPPORT
# -----------------------------------------------------------------------------
#
#   1. Add a Student
#      - Ask the user to enter the student's name and ID.
#      - Ask how many scores to enter, then collect each score one by one.
#      - Save the student record and confirm it was added.
#
#   2. Display All Students
#      - Print a formatted table showing every student's:
#          Name, ID, individual scores, and their average score.
#      - If no students have been added yet, print a message saying so.
#
#   3. Calculate Average Score for a Specific Student
#      - Ask the user to enter a student ID.
#      - Find the student and calculate the average of their scores.
#      - Display the result. If the ID is not found, print an error message.
#
#   4. Quit
#      - End the program.
#
# -----------------------------------------------------------------------------
# HOW THE MENU SHOULD LOOK
# -----------------------------------------------------------------------------
#
#   ================================
#      STUDENT RECORD SYSTEM MENU
#   ================================
#   1. Add student
#   2. Display all students
#   3. Calculate average score
#   4. Quit
#   Enter your choice (1-4):
#
# -----------------------------------------------------------------------------
# EXPECTED INTERACTION EXAMPLE
# -----------------------------------------------------------------------------
#
#   Enter your choice (1-4): 1
#   Student name: Alice Mensah
#   Student ID: 20240001
#   How many scores? 3
#   Enter score 1: 78
#   Enter score 2: 85
#   Enter score 3: 90
#   Student "Alice Mensah" added successfully.
#
#   Enter your choice (1-4): 2
#   --------------------------------------------------
#   Name           ID          Scores         Average
#   --------------------------------------------------
#   Alice Mensah   20240001    78, 85, 90     84.33
#   --------------------------------------------------
#
#   Enter your choice (1-4): 3
#   Enter student ID: 20240001
#   Alice Mensah's average score: 84.33
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - Store all student records in a list of dictionaries.
#   Example structure:
#       student = {
#           "name": "Alice Mensah",
#           "id": 20240001,
#           "scores": [78, 85, 90]
#       }
# - Average scores should be rounded to 2 decimal places.
# - Each feature MUST be implemented in its own function (see scaffold below).
# - Handle invalid menu choices and missing student IDs gracefully.
#

# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================


def add_student(records: list[dict]) -> None:
	name = input("Student name: ").strip()
	try:
		sid = int(input("Student ID: "))
	except ValueError:
		print("Invalid ID. Use numeric ID.")
		return
	try:
		k = int(input("How many scores? "))
	except ValueError:
		print("Invalid number of scores.")
		return
	scores: list[float] = []
	for i in range(1, k + 1):
		try:
			s = float(input(f"Enter score {i}: "))
		except ValueError:
			print("Invalid score.")
			return
		scores.append(s)
	records.append({"name": name, "id": sid, "scores": scores})
	print(f'Student "{name}" added successfully.')


def display_all(records: list[dict]) -> None:
	if not records:
		print("No students added yet.")
		return
	print("--------------------------------------------------")
	print("Name           ID          Scores         Average")
	print("--------------------------------------------------")
	for rec in records:
		scores_str = ", ".join(str(int(s)) if float(s).is_integer() else str(s) for s in rec["scores"])
		avg = sum(rec["scores"]) / len(rec["scores"]) if rec["scores"] else 0
		print(f"{rec['name']:<15} {rec['id']:<10} {scores_str:<15} {avg:.2f}")
	print("--------------------------------------------------")


def calculate_average(records: list[dict]) -> None:
	try:
		sid = int(input("Enter student ID: "))
	except ValueError:
		print("Invalid ID.")
		return
	for rec in records:
		if rec["id"] == sid:
			if not rec["scores"]:
				print(f"{rec['name']} has no scores.")
				return
			avg = sum(rec["scores"]) / len(rec["scores"]) 
			print(f"{rec['name']}'s average score: {avg:.2f}")
			return
	print("Error: Student ID not found.")


def main() -> None:
	records: list[dict] = []
	while True:
		print("\n===============================")
		print("   STUDENT RECORD SYSTEM MENU")
		print("===============================")
		print("1. Add student")
		print("2. Display all students")
		print("3. Calculate average score")
		print("4. Quit")
		choice = input("Enter your choice (1-4): ").strip()
		if choice == "1":
			add_student(records)
		elif choice == "2":
			display_all(records)
		elif choice == "3":
			calculate_average(records)
		elif choice == "4":
			print("Goodbye!")
			break
		else:
			print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
	main()


