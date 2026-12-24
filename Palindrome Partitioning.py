#Problem 2

# We want to split the string into pieces, but we only keep a split if every piece is a palindrome.
# Start at pivot index 0 and upto len(s).
#   Try to extend the end index i to form a substring s[pivot : i + 1].
#   If sub_string = s[pivot : i + 1] is a palindrome, we choose it (put it into part) and then restart from the next position (i+1) to build the next piece.
# Whether or not it was a palindrome, we can also extend further by moving i to i+1 

#T: O(n * 2^n)
#S: O(n^2)

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        part = []

        def dfs(pivot):
            if pivot == len(s):
                res.append(part.copy())
                return

            for i in range(pivot, len(s)):
                sub_string = s[pivot : i + 1]
                if self.isPali(sub_string):
                    part.append(sub_string)
                    dfs(i + 1)
                    part.pop()

        dfs(0)
        return res

    def isPali(self, sub_string):
        l, r = 0, len(sub_string)-1
        while l < r:
            if sub_string[l] != sub_string[r]:
                return False
            l, r = l + 1, r - 1
        return True