#Problem 1

# Backtracking helps us explore both choices:
#   Add the current number and explore further.
#   Remove it (undo) and  explore without it.
# Whenever we reach the end of the array, the current list represents one complete subset, so we store it.
# This systematically generates all 2^n subsets.


#T: O(n * 2^n)
#S: O(n)

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        substack = []

        def dfs(i):
            if i == len(nums):
                res.append(substack.copy())
                return

            substack.append(nums[i])
            dfs(i+1)

            substack.pop()
            dfs(i+1)

        dfs(0)
        return res
