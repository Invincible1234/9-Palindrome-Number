class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False
        elif x == 0:
            return True

        orig = x
        reverse = 0

        while x != 0:
            first = x % 10
            reverse = reverse * 10 + first
            x = x // 10

        if orig == reverse:
            return True
        elif orig != reverse:
            return False

        


        
