def analyze_numbers(numbers):
    result = {}

    result["sum"] = sum(numbers)
    result["average"] = sum(numbers) / len(numbers)
    result["max"] = max(numbers)
    result["min"] = min(numbers)

    return result
