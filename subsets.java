// Time Complexity : [Exponential] O(N * 2 ^ N)
// Space Complexity : O(N) - recursion stack
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No
// Approach: Use backtracking to generate all possible subsets by adding each element,
// exploring the remaining elements,
// and removing it before trying the next one.

class Solution {
    List<List<Integer>> result;
    public List<List<Integer>> subsets(int[] nums) {
        this.result = new ArrayList<>();
        helper(nums, 0, new ArrayList<>());
        return result;
    }
    private void helper(int[] nums, int pivot, List<Integer> path){
        result.add(new ArrayList<>(path));
        for (int i = pivot; i < nums.length; i++) {
            // action
            path.add(nums[i]);

            // recurse
            helper(nums, i + 1, path);

            // backtrack
            path.remove(path.size() - 1);
        }
    }
}