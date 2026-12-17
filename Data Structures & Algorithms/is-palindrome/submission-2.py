class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_word = [c.lower() for c in s if c.isalnum()]
        
        l, r = 0, len(new_word) - 1

        while l < r:
            if new_word[l] != new_word[r]:
                return False
            l += 1
            r -= 1
        return True