# Time Complexity : O(N X 2^N)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Iterate through the given array.
#          2. At each step, create a copy of the subset already formed and append the new numbers from the given array to it.
#          3. At the end, all the possible subsets will be in the res and return it.

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = [[]]

        for num in nums:
            for i in range(len(res)):
                res.append(res[i] + [num])
        return res