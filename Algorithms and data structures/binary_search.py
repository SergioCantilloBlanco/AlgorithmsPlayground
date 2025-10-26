"""
The binary search algorithm consists on cutting in half the problem for every iteration making it highly efficient compared
on iterating over the entire array. For example we could use it for guessing a number in a given range or finding a boundaring index
in an array of two values. Following this structure we can even apply this algorithm to any array that follows a false/true structure.
For example the minimum rotated sorted array.

The time complexity of the example problems would be of O(log n) making it one of the most efficient algorithms,
and the space complexity would be of O(1) as it only uses some variables.
"""

def binary_search_minimum_rotated_sorted_array(nums: list[int]) -> int:
    """Given a rotated sorted array of numbers, return the index of the minimum value. 

    >>> nums = [30, 40, 50, 10, 20]
    >>> result = binary_search_minimum_rotated_sorted_array(nums)
    >>> print(result)
    3
    """
    l, r = 0, len(nums)-1
    boundary_index = -1
    while l <= r:
        middle = (l + r) // 2
        if nums[middle] < nums[boundary_index]:
            boundary_index = middle
            r = middle - 1
        elif nums[middle] > nums[boundary_index]:
            l = middle +1
    return boundary_index

def binary_search_list_of_bools(bools: list[bool]) -> int:
    """Given an array of booleans, divided into two sections the first one False and the second one True,
    return the index of the first True value

    >>> bools = [False, False, True, True, True, True, True, True, True, True, True, True]
    >>> result = binary_search_list_of_bools(bools)
    >>> print(result)
    2
    """
    l, r = 0, len(bools)-1
    boundary_index = -1
    while l <= r:
        middle = (l + r) // 2
        if bools[middle]:
            boundary_index = middle
            r = middle -1
        else:
            l = middle + 1
    return boundary_index

def binary_search_guess_the_number(range: int, target: int) -> int:
    """Given a range and a target value, within that range the algorithm will return the expected target value by performing
    a binary search

    >>> target = 8
    >>> range = 1000
    >>> result = binary_search_guess_the_number(range, target)
    >>> print(result)
    2
    """
    l, r = 0, range
    while l <= r:
        middle = (l + r) // 2
        if middle == target:
            return middle
        elif middle < target:
            l = middle +1 
        else:
            r = middle - 1
    return 0
    
    
if __name__ == "__main__":
    bools = [False, False, False, False, False, False, False, True, True, True, True]
    nums = [40,50,60,70,80,90,10,20,30]
    target = 499
    range = 500
    result = binary_search_list_of_bools(bools)
    result2 = binary_search_guess_the_number(range, target)
    result3 = binary_search_minimum_rotated_sorted_array(nums)
    print(f"\nFor the problem of the list of booleans we have the following list: {bools}")
    print(f"The index for the first True value is: {result}")
    print(f"\nFor the problem of finding the index of the minimum in a rotated sorted array, we have the following list: {nums}")
    print(f"The index for the minimum value is: {result3}")
    print(f"\nThe target number is {target} in a range of {range}, the guessed number is: {result2}")