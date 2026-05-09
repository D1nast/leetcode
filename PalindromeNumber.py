class Solution:
    def isPalindrome(self, x: int) -> bool:
        changeStr = str(x)
        reversedStr = changeStr[::-1]
        if changeStr == reversedStr:
            return True
        else:
            return False