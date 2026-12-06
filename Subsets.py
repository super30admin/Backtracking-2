class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        current = []

        def backtrack(start):
            result.append(current.copy())

            for i in range(start, len(nums)):
                current.append(nums[i])

                backtrack(i + 1)

                current.pop()

        backtrack(0)
        return result

# Time Complexity: O(n * 2^n)
# Space Complexity: O(n) for recursion and current subset, excluding output