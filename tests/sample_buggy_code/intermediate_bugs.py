"""
Intermediate-level buggy Python code for testing debugging assistant.
"""

# Bug 1: Mutable default argument
def add_item(item, items=[]):  # Bug: Dangerous mutable default
    items.append(item)
    return items

# Bug 2: Shallow copy issue
def remove_duplicates(original_list):
    result = original_list  # Bug: Reference, not copy
    seen = set()
    i = 0
    while i < len(result):
        if result[i] in seen:
            result.pop(i)
        else:
            seen.add(result[i])
            i += 1
    return result

# Bug 3: Exception handling too broad
def safe_convert(value):
    try:
        return int(value)
    except:  # Bug: Catches all exceptions
        return None
        print("Conversion failed")  # Bug: Unreachable code

# Bug 4: Dictionary modification during iteration
def clean_dict(data):
    for key in data:  # Bug: Modifying dict while iterating
        if data[key] is None:
            del data[key]
    return data