"""
The Two_Sum problem involves finding in a given list two numbers which when they add up must be equal to the given target number.
Prioritazing efficiency this problem will be solved using a hashmap to store the numbers as the keys and their indices as their 
values. Calculating the complement and checking if it exists during each iteration. If it exists then the solution has been found.
If not the number and its index is stored.

The time complexity of this problem is O(n) as we traverse the list of n numbers just once and the space complexity is also 
O(n) because we store n elements in the hashmap just once.
"""

def two_sum(nums: list[int], target: int) -> list[int]:
    """Given a list of integers and a target integer, find the indices of the pair of integers in the list which
    add up to the target value. Assuming there is only one solution and no duplicate numbers.

    >>> nums = [3,6,2,8,9,7]    
    >>> target = 11
    >>> result = two_sum(nums, target)
    >>> print(result)
    [2,4]
    """
    hashmap = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in hashmap:
            return [hashmap[complement], i]
        hashmap[n] = i
    return []
    
if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    result = two_sum(nums, target)
    print(f"\nGiven the following list: {nums}")
    print(f"Indices of numbers that add up to {target}: {result}")