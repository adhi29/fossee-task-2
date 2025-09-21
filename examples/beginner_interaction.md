# Beginner-Level Interaction Example

## Student's Original Code
```python
def calculate_average(numbers):
    total = 0
    for i in numbers:
        total = total + i
    average = total / len(numbers)
    return average

# Test cases
print(calculate_average([1, 2, 3, 4, 5]))  # Works fine
print(calculate_average([]))  # Crashes with ZeroDivisionError!