"""
Advanced-level buggy Python code for testing debugging assistant.
Contains complex logical errors and design issues.
"""

# Bug 1: Thread safety issue
class Counter:
    def __init__(self):
        self.count = 0
    
    def increment(self):
        temp = self.count
        # Bug: Race condition in multithreaded environment
        self.count = temp + 1
    
    def get_count(self):
        return self.count

# Bug 2: Memory leak with closures
def create_handlers(data_list):
    handlers = []
    for item in data_list:
        # Bug: Closure captures entire data_list, not just item
        handlers.append(lambda: process_large_data(item, data_list))
    return handlers

# Bug 3: Incorrect algorithm complexity
def find_duplicates(arr):
    """Should find duplicate elements efficiently."""
    duplicates = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):  # Bug: O(n²) when O(n) possible
            if arr[i] == arr[j] and arr[i] not in duplicates:
                duplicates.append(arr[i])
    return duplicates

# Bug 4: Resource management issue
def process_files(file_paths):
    results = []
    for path in file_paths:
        f = open(path, 'r')  # Bug: File never closed, resource leak
        content = f.read()
        results.append(process_content(content))
    return results