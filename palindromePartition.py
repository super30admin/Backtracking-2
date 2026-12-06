class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        current = []

        def is_palindrome(word):
            return word == word[::-1]

        def backtrack(start):
            if start == len(s):
                result.append(current.copy())
                return

            for end in range(start + 1, len(s) + 1):
                word = s[start:end]

                if is_palindrome(word):
                    current.append(word)

                    backtrack(end)

                    current.pop()

        backtrack(0)
        return result

# Time Complexity: O(n * 2^n) for generating and checking partitions
# Space Complexity: O(n) for recursion and current partition, excluding output