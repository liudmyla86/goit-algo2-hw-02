from typing import Tuple, List
from dataclasses import dataclass

@dataclass
class MinMax:
    """Class for storing minimum and maximum values"""
    minimum: int | float
    maximum: int | float
    comparisons: int = 0 # to track the number of comparisons 

def find_min_max_divide_conquer(arr: List[int | float], left: int, right: int) -> MinMax:
    """
    Finds the minimum and maximum elements using divide and conquer

    Args:
        arr: Input array
        left: Left subarray index
        right: Right subarray index

    Returns:
        MinMax object with minimum and maximum values
    """

    # Base case 1: one element
    if left == right:
        return MinMax(minimum=arr[left], maximum=arr[left], comparisons=0)
    
    # Base case 2: two elements
    if right == left + 1:
        if arr[left] < arr[right]:
            return MinMax(minimum=arr[left], maximum=arr[right], comparisons=1)
        else:
            return MinMax(minimum=arr[right], maximum=arr[left], comparisons=1)
        
    # Split an array into two parts
    mid = (left + right) // 2

    # Recursively find min/max in left and right parts
    left_result = find_min_max_divide_conquer(arr, left, mid)
    right_result = find_min_max_divide_conquer(arr, mid + 1, right)

    # Combining the results
    overall_min = min(left_result.minimum, right_result.minimum)
    overall_max = max(left_result.maximum, right_result.maximum)

    # We count comparisons: 2 for merging + comparisons from subtasks
    total_comparisons = left_result.comparisons + right_result.comparisons + 2

    return MinMax(minimum=overall_min, maximum=overall_max, comparisons=total_comparisons)

def find_min_max(arr: List[int | float]) -> Tuple[int | float, int |float]:
    """
    Wrapper for convenient calling of min/max search function

    Args:
        arr: Input array

    Returns:
        Tuple (minimum, maximum)

    Raises:
        ValueError: If array is empty
    """
    if not arr:
        raise ValueError("Array cannot be empty")
    result = find_min_max_divide_conquer(arr, 0, len(arr) - 1)
    return result.minimum, result.maximum

# Testing
def test_min_max():
    print("=" * 60)
    print("MIN/MAX SEARCH TESTING (Divide and Conquer)")
    print("=" * 60)

    # Test 1: Regular array
    test1 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    result1 = find_min_max_divide_conquer(test1, 0, len(test1) - 1)
    print(f"\nTest 1: {test1}")
    print(f"Minimum: {result1.minimum}")
    print(f"Maximum: {result1.maximum}")
    print(f"Number of comparisons: {result1.comparisons}")

    # Test 2: Sorted array
    test2 = [1, 2, 3, 4, 5, 6, 7, 8]
    result2 = find_min_max_divide_conquer(test2, 0, len(test2) - 1)
    print(f"\nTest 2 (sorted): {test2}")
    print(f"Minimum: {result2.minimum}")
    print(f"Maximum: {result2.maximum}")
    print(f"Number of comparisons: {result2.comparisons}")

    # Test 3: Reverse sorted
    test3 = [10, 8, 6, 4, 2, 1]
    result3 = find_min_max_divide_conquer(test3, 0, len(test3) - 1)
    print(f"\nTest 3 (reverse sorted): {test3}")
    print(f"Minimum: {result3.minimum}")
    print(f"Maximum: {result3.maximum}")
    print(f"Number of comparisons: {result3.comparisons}")

    # Test 4: One element
    test4 = [42]
    result4 = find_min_max_divide_conquer(test4, 0, len(test4) - 1)
    print(f"\nTest 4 (one element): {test4}")
    print(f"Minimum: {result4.minimum}")
    print(f"Maximum: {result4.maximum}")
    print(f"Number of comparisons: {result4.comparisons}")

    # Test 5: Two elements
    test5 = [7, 3]
    result5 = find_min_max_divide_conquer(test5, 0, len(test5) - 1)
    print(f"\nTest 5 (two elements): {test5}")
    print(f"Minimum: {result5.minimum}")
    print(f"Maximum: {result5.maximum}")
    print(f"Number of comparisons: {result5.comparisons}")

    # Test 6: Negative numbers
    test6 = [-5, -1, -10, -3, -7]
    result6 = find_min_max_divide_conquer(test6, 0, len(test6) - 1)
    print(f"\nTest 6 (negative numbers): {test6}")
    print(f"Minimum: {result6.minimum}")
    print(f"Maximum: {result6.maximum}")
    print(f"Number of comparisons: {result6.comparisons}")

    # Test 7: Fractional numbers
    test7 = [3.14, 2.71, 1.41, 9.81, 6.28]
    result7 = find_min_max_divide_conquer(test7, 0, len(test7) - 1)
    print(f"\nTest7 (fractional numbers): {test7}")
    print(f"Minimum: {result7.minimum}")
    print(f"Maximum: {result7.maximum}")
    print(f"Number of comparisons: {result7.comparisons}")

    # Comparison with the simple method
    print("\n" + "=" * 60)
    print("COMPLEXITY ANALYSIS")
    print("=" * 60)
    sizes = [10, 100, 1000]
    for size in sizes:
        import random
        test_arr = [random.randint(1, 1000) for _ in range(size)]
        result = find_min_max_divide_conquer(test_arr, 0, len(test_arr) - 1)
        theoretical = int(1.5 * size - 2) # Theoretical number of comparisons
        print(f"\nArray size: {size}")
        print(f"Actual number of comparisons: {result.comparisons}")
        print(f"Theoretical (~1.5n-2): {theoretical}")
        print(f"Simple search (2n-2): {2 * size - 2}")

if __name__ == "__main__":
    test_min_max()
