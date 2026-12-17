class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        x = [int(x) for x in str(x)]
        
        left = 0
        right = len(x) - 1

        while left < right:
            if x[left] == x[right]:
                left +=1
                right -=1
            else:
                return False
        return True



Pattern: Two Pointers

Why this approach?

A palindrome reads the same forward and backward. Instead of reversing the entire number, we compare digits from opposite ends using two pointers.
- Left pointer starts at index 0.
- Right pointer starts at the last index.
- If digits match, move both pointers inward.
- If digits don't match, return False immediately.
- If pointers meet or cross, all pairs matched, so return True.
Key takeaway: Whenever a problem asks you to compare something from opposite ends (like checking a palindrome), think about the two-pointer technique.
