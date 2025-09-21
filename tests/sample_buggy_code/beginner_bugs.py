"""
Collection of beginner-level buggy Python code for testing debugging assistant.
"""

# Bug 1: Division by zero
def calculate_average(numbers):
    """Should calculate average of numbers."""
    total = sum(numbers)
    return total / len(numbers)  # Bug: doesn't handle empty list

# Bug 2: Off-by-one error
def count_items(items):
    """Should count number of items in list."""
    count = 0
    for i in range(1, len(items)):  # Bug: starts at 1 instead of 0
        count += 1
    return count

# Bug 3: Infinite loop
def print_countdown(n):
    """Should print countdown from n to 1."""
    while n > 0:
        print(n)
        # Bug: forgot to decrement n

# Bug 4: Index error
def get_first_and_last(items):
    """Should return first and last items."""
    first = items[0]
    last = items[len(items)]  # Bug: should be len(items) - 1
    return first, last