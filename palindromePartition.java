// Time Complexity : [Exponential] O(N * 2 ^ N) - explore all possible partitions and performs palindrome checks.
// Space Complexity : O(N) - recursion stack
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No
// Approach: Use backtracking to try every possible substring,
// add it if it is a palindrome,
// and recursively partition the remaining string.

class Solution {
    List<List<String>> result;
    public List<List<String>> partition(String s) {
        this.result = new ArrayList<>();
        helper(s, 0, new ArrayList<>());
        return result;
    }
    private void helper(String s, int pivot, List<String> path){
        //base
        if(pivot >= s.length()){
            result.add(new ArrayList<>(path));
            return;
        }

        //logic
        for(int i = pivot; i < s.length(); i++){
            String curr = s.substring(pivot, i+1);
            if(isPalindrome(curr)){
                //action
                path.add(curr);
                //recursive
                helper(s, i+1, path);
                //backtrack
                path.remove(path.size()-1);
            }
        }
    }
    boolean isPalindrome(String s){
        int i = 0;
        int j = s.length()-1;
        while(i <= j){
            if(s.charAt(i++) != s.charAt(j--)) return false;
        }
        return true;
    }

}