'''

Example 1:

Input: s = "l|*e*et|c**o|*de|"
Output: 2
Explanation: The considered characters are underlined: "l|*e*et|c**o|*de|".
The characters between the first and second '|' are excluded from the answer.
Also, the characters between the third and fourth '|' are excluded from the answer.
There are 2 asterisks considered. Therefore, we return 2.'''

class Solution:
    def countAsterisks(self, s: str) -> int:
        
        c = 0
        star = 0

        for i in range(len(s)):
            if s[i] == '|':
                c += 1
            
            if s[i] == '*' and c % 2 == 0:
                star += 1

        return star
