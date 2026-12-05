'''
Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.'''

#HINT:

#use dict for remembering the seen and the index

#Code:

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0,0
        max_len = 0
        f = {}
        while r < len(s):
            if s[r] in f:
                if f[s[r]] >= l:
                    l = f[s[r]] + 1
            f[s[r]] = r
            max_len = max(max_len,r-l+1)
            r+=1
        return max_len
