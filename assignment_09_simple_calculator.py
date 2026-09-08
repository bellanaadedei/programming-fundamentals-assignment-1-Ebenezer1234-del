# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 9
# =============================================================================
#
# TASK: Console-Based Simple Calculator
#
# Build a calculator program that runs in the console and performs basic
# arithmetic operations based on the user's input.
#
# -----------------------------------------------------------------------------
# OPERATIONS YOUR CALCULATOR MUST SUPPORT
# -----------------------------------------------------------------------------
#
#   1. Addition          ( + )    e.g.  10 + 3  =  13
#   2. Subtraction       ( - )    e.g.  10 - 3  =  7
#   3. Multiplication    ( * )    e.g.  10 * 3  =  30
#   4. Division          ( / )    e.g.  10 / 3  =  3.33
#   5. Modulus           ( % )    e.g.  10 % 3  =  1  (remainder)
#   6. Exponentiation    ( ** )   e.g.  2 ** 8  =  256
#   7. Quit
#
# -----------------------------------------------------------------------------
# HOW THE MENU SHOULD LOOK
# -----------------------------------------------------------------------------
#
#   ============================
#        SIMPLE CALCULATOR
#   ============================
#   1. Addition
#   2. Subtraction
#   3. Multiplication
#   4. Division
#   5. Modulus
#   6. Exponentiation
#   7. Quit
#   Select an operation (1-7):
#
# -----------------------------------------------------------------------------
# EXPECTED INTERACTION EXAMPLE
# -----------------------------------------------------------------------------
#
#   Select an operation (1-7): 4
#   Enter first number : 10
#   Enter second number: 3
#   Result: 10 / 3 = 3.33
#
#   Select an operation (1-7): 4
#   Enter first number : 5
#   Enter second number: 0
#   Error: Cannot divide by zero.
#
#   Select an operation (1-7): 7
#   Goodbye!
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - Each arithmetic operation MUST be written as its own function.
# - Use a loop so the calculator keeps running until the user selects Quit.
# - Division by zero must be caught and handled with a clear error message
#   (do NOT let the program crash).
# - Division results should be rounded to 2 decimal places.
# - Handle invalid menu choices gracefully.
#

#
# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================


def add(a: float, b: float) -> float:
	return a + b


def subtract(a: float, b: float) -> float:
	return a - b


def multiply(a: float, b: float) -> float:
	return a * b


def divide(a: float, b: float) -> float | None:
	if b == 0:
		return None
	return round(a / b, 2)


def modulus(a: float, b: float) -> float | None:
	if b == 0:
		return None
	return a % b


def exponent(a: float, b: float) -> float:
	return a ** b


def get_number(prompt: str) -> float | None:
	try:
		return float(input(prompt))
	except ValueError:
		print("Invalid number.")
		return None


def main() -> None:
	while True:
		print("\n=============================")
		print("     SIMPLE CALCULATOR")
		print("=============================")
		print("1. Addition")
		print("2. Subtraction")
		print("3. Multiplication")
		print("4. Division")
		print("5. Modulus")
		print("6. Exponentiation")
		print("7. Quit")
		choice = input("Select an operation (1-7): ").strip()
		if choice == "7":
			print("Goodbye!")
			break
		if choice not in {"1","2","3","4","5","6"}:
			print("Invalid choice.")
			continue
		a = get_number("Enter first number : ")
		if a is None:
			continue
		b = get_number("Enter second number: ")
		if b is None:
			continue
		if choice == "1":
			print(f"Result: {a} + {b} = {add(a,b)}")
		elif choice == "2":
			print(f"Result: {a} - {b} = {subtract(a,b)}")
		elif choice == "3":
			print(f"Result: {a} * {b} = {multiply(a,b)}")
		elif choice == "4":
			res = divide(a,b)
			if res is None:
				print("Error: Cannot divide by zero.")
			else:
				print(f"Result: {a} / {b} = {res}")
		elif choice == "5":
			res = modulus(a,b)
			if res is None:
				print("Error: Cannot modulo by zero.")
			else:
				print(f"Result: {a} % {b} = {res}")
		elif choice == "6":
			print(f"Result: {a} ** {b} = {exponent(a,b)}")


if __name__ == "__main__":
	main()


