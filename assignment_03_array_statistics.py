# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 3
# Topic: Lists (Arrays), Loops, and Functions
# =============================================================================
#
# TASK: Array Statistics Calculator
#
# Write a Python program that reads a collection of numbers from the user
# and computes key statistical values using separate functions.
#
# -----------------------------------------------------------------------------
# EXPECTED INPUT / OUTPUT EXAMPLE
# -----------------------------------------------------------------------------
#
#   How many numbers? 5
#   Enter number 1: 4
#   Enter number 2: 7
#   Enter number 3: 2
#   Enter number 4: 9
#   Enter number 5: 1
#
#   Results:
#   Sum:     23
#   Average: 4.6
#   Maximum: 9
#   Minimum: 1
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - You MUST implement each calculation in its own function (see scaffold).
# - You may NOT use Python's built-in sum(), max(), or min() functions.
#   Implement the logic yourself using loops inside each function.
# - N must be a positive integer. If the user enters 0 or a negative
#   number, print an error message and stop.
#

# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================


def calc_sum(numbers: list[float]) -> float:
	total = 0
	for x in numbers:
		total += x
	return total


def calc_average(numbers: list[float]) -> float:
	if not numbers:
		return 0.0
	return calc_sum(numbers) / len(numbers)


def calc_max(numbers: list[float]) -> float:
	if not numbers:
		raise ValueError("Empty list")
	maximum = numbers[0]
	for x in numbers[1:]:
		if x > maximum:
			maximum = x
	return maximum


def calc_min(numbers: list[float]) -> float:
	if not numbers:
		raise ValueError("Empty list")
	minimum = numbers[0]
	for x in numbers[1:]:
		if x < minimum:
			minimum = x
	return minimum


def main() -> None:
	try:
		n = int(input("How many numbers? "))
	except ValueError:
		print("Error: Please enter a positive integer for the count.")
		return
	if n <= 0:
		print("Error: Number of elements must be positive.")
		return
	numbers: list[float] = []
	for i in range(1, n + 1):
		try:
			value = float(input(f"Enter number {i}: "))
		except ValueError:
			print("Error: Please enter a numeric value.")
			return
		numbers.append(value)

	print("\nResults:")
	print(f"Sum:     {calc_sum(numbers)}")
	print(f"Average: {calc_average(numbers)}")
	print(f"Maximum: {calc_max(numbers)}")
	print(f"Minimum: {calc_min(numbers)}")


if __name__ == "__main__":
	main()


