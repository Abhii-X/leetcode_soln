
class Solution:
    def pivotInteger(self, n: int) -> int:
        sum = 0
        for i in range(1 , n + 1):
            sum += i

        ans = -1
        l = 1
        l_sum = l
        r_sum = sum 

        while l <= n:

            if l_sum == r_sum:
                ans = l
                return ans
            
            else:
                r_sum = r_sum - l
                l += 1
                l_sum += l

        else:
            return ans

'''

Example 1:

Input: n = 8
Output: 6
Explanation: 6 is the pivot integer since: 1 + 2 + 3 + 4 + 5 + 6 = 6 + 7 + 8 = 21.
Example 2:

Input: n = 1
Output: 1
Explanation: 1 is the pivot integer since: 1 = 1.
Example 3:

Input: n = 4
Output: -1
Explanation: It can be proved that no such integer exist.'''
