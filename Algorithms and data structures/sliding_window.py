"""
The sliding window problem diffirentiates from the fixed window problem on not having a fixed length for the window.
Meaning it can expand/shrink efficiently as it moves through the string. Maintaining a dynamic 
window of in this case unique characters, expanding when characters are unique and shrinking when duplicates appear,
in order to  find the longest substring of consecutive distinct characters.

The refined version shows my second approach to the problem using a defaultdict. Making it simpler to understand.

The time complexity of this problem is O(n) as it goes once through the string in the loop and the space complexity depends on
the characters set.
"""

from collections import defaultdict


def sliding_window(s: str) -> int:
    """Given a string, return the length of the substring with the most distinct consecutive characters  
    along the entire string.

    >>> s = "aaamdscadaa"
    >>> result = sliding_window(s)
    >>> print(result)
    5
    """
    longest = 0
    l = 0
    counter = {}
    for r in range(len(s)):
        if s[r] not in counter:
            counter[s[r]] = 1
        else:
            counter[s[r]] += 1
        while counter[s[r]] >= 2:
            counter[s[l]] -= 1
            l += 1
        longest = max(longest, r - l + 1)
    return longest

def sliding_window_refined(s: str) -> int:
    """Given a string, return the length of the substring with the most distinct consecutive characters  
    along the entire string.

    >>> s = "aaamdscadaa"
    >>> result = sliding_window(s)
    >>> print(result)
    5
    """
    longest = 0
    l = 0
    counter: dict[str, int] = defaultdict(int)
    for r in range(len(s)):
        counter[s[r]] += 1
        while counter[s[r]] > 1:
            counter[s[l]] -= 1
            l += 1
        longest = max(longest, r - l + 1)
    return longest

    

    
if __name__ == "__main__":
    s = "aaamdscadaaweratyu"
    result = sliding_window(s)
    result2 = sliding_window_refined(s)
    print(f"\nWith the following string: {s}")
    print(f"The largest consecutive substring of distinct characters is: {result} and {result2}")