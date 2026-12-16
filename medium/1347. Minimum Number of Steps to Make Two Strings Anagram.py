'''

Example 1:

Input: s = "bab", t = "aba"
Output: 1
Explanation: Replace the first 'a' in t with b, t = "bba" which is anagram of s.
Example 2:

Input: s = "leetcode", t = "practice"
Output: 5
Explanation: Replace 'p', 'r', 'a', 'i' and 'c' from t with proper characters to make t anagram of s.
Example 3:

Input: s = "anagram", t = "mangaar"
Output: 0
Explanation: "anagram" and "mangaar" are anagrams. '''

class Solution:
    def minSteps(self, s: str, t: str) -> int:
        f = {}
        g = {}

        for i in s:
            f[i] = f.get(i, 0) + 1

        for i in t:
            g[i] = g.get(i, 0) + 1

        print(f)
        print(g)

        count = 0

        for i, j in f.items():
            if i not in g:
                count += j

            elif j > g[i]:
                count += j - g[i]

        return count
