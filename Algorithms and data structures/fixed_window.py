"""
The fixed_window problem consists of a fixed length and usually an array where a certain condition should be met 
within that length in the array. This algorithm helps to avoid using nested loops which are way more complex.
For example we can implement this algorithm in the following problem:
Given an array of non-negative integers, find the largest sum along all subarrays of length k in the array. 

The time complexity of this problem is O(n) as we traverse the array just once and the space complexity will be
O(1) because we use a few variables to store.
"""
def fixed_window(nums: list[int], k: int) -> int:
    """Given an array of non-negative integers and a fixed length of k. Find the largest sum 
    along all subarrays of the length k in th array.

    >>> nums = [4,6,4,3,8,3]
    >>> k = 3
    >>> result = fixed_window(nums, k)
    >>> print(result)
    15
    """

    sum_of_subarray = 0
    for n in range(k):
        sum_of_subarray += nums[n]
    largest = sum_of_subarray
    for right in range(k, len(nums)):
        left = right-k
        sum_of_subarray -= nums[left]
        sum_of_subarray += nums[right]
        largest = max(largest, sum_of_subarray)
    return largest
    
if __name__ == "__main__":
    nums = [2,6,8,5,3,1,7,8,5]
    k = 3
    result = fixed_window(nums, k)
    print(f"\nWith the following array: {nums}")
    print(f"The largest sum along all subarrays of length {k} is: {result}")