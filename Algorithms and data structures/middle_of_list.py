"""
The middle_of_list its a simple problem which involves returning the middle character/number of a given list. If the list 
is even then the right number of the two central numbers will be returned.

The problem can be solved in different ways. My first interpretation of the problem led me to solve it using two pointers,
one at the beginning of the list and the second at the end. If the list is odd, when the pointers reach the same index, returns
the middle value. If the list is even, when the left pointer is bigger than the right one, then it returns the value 
at the left pointer.

The second interpretation of the problem is using again two pointers but using the slower and faster pointers.This means, both starting
at the beginning of the list, one will advance one index at a time and the other one two at a time. Meaning by the time the second one
reaches the length of the list, the first one will be by the middle. Returning its value as the middle value.

The time complexity of this problem is technically O(n/2) because it iterates just till the middle of the n length list but as the constants 
are ignored it results in O(n) and O(1) in space complexity because only some variables are created.
While the two interpretations have the same complexity it is true the second one is more simple to understand and uses less lines of code.
"""
def middle_list_first_interpretation(nums: list[int]) -> int:
    """Given a list of integers, find the middle one

    >>> nums = [2,3,6,7,8,9]
    >>> result = middle_list_first_interpretation(num)
    >>> print(result)
    7
    """
    l, r = 0, len(nums)-1
    if len(nums)%2 != 0:
        while l != r:
            l += 1
            r -= 1
        return nums[l]
    else:
        while l < r:
            l+=1
            r-=1
        return nums[l]
    
def middle_list_second_interpretation(nums):
    """Given a list of integers, find the middle one

    >>> nums = [2,3,6,7,8,9]
    >>> result = middle_list_second_interpretation(num)
    >>> print(result)
    7
    """
    l, r = 0 ,0
    while r < len(nums)-1:
        l += 1
        r += 2
    return nums[l]

    
if __name__ == "__main__":
    nums = [2,3,6,7,9,3,4,7,6]
    result = middle_list_first_interpretation(nums)
    result = middle_list_second_interpretation(nums)
    print(f"\nGiven the following list: {nums}")
    print(f"The result with the first interpretation is : {result}")
    print(f"The result with the second interpretation is : {result}")