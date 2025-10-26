"""
The Is_Palindrome problem involves classifing a given string if it is a palindrome or not. Example of palindrome: (mamaeeamam)
The problem will be solved using two pointers, one at the start of the string and the other at the end. Each will iterate through
the string checking if the value is the same in both pointers. If they match they move if not it returns False. For this problem
we will only take into account alphanumerical characters.

The time complexity of this problem is O(n) as we traverse the string just once and the space complexity will be
O(1) because we use constant extra space.
"""
def is_palindrome(s: str) -> bool:
    """Given a string return True if the string is a palindrome word, False if not.
    >>> word = "mamaeeamam"
    >>> result = is_palindrome(word)
    >>> print(result)
    True
    """
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l+=1
        while l < r and not s[r].isalnum():
            r-=1
        if s[l].lower() != s[r].lower():
            return False
        l+=1
        r-=1
    return True

    
if __name__ == "__main__":
    s = "mamaeeamam"
    result = is_palindrome(s)
    print(f"\nGiven the following string: {s}")
    print(f"The result is : {result}")