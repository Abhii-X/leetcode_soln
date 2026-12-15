'''

Example 1:

Input: piles = [3,6,7,11], h = 8

Output: 4

Explanation:

At a speed of 4 bananas per hour, Koko takes 1, 2, 2, and 3 hours to finish the respective piles, totaling 8 hours.

Example 2:

Input: piles = [30,11,23,4,20], h = 5

Output: 30

Explanation:

Koko must finish each pile in exactly 1 hour, so her minimum eating speed must be 30 bananas per hour.

Example 3:

Input: piles = [30,11,23,4,20], h = 6

Output: 23

Explanation:

At a speed of 23 bananas per hour, Koko takes 2 hours for the first pile and 1 hour for each remaining pile, totaling 6 hours.'''



#Code:

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l , r = 1 , max(piles)


        def calcTime(t , x , arr):
            for i in range(len(piles)):
                t += (piles[i] + x - 1) // x

            return t

        while l <= r:
            mid = (l + r) // 2
            x = mid
            time = calcTime(0 , x , piles)

            if time <= h:
                ans = mid 
                r = mid - 1

            else:
                l = mid + 1

        return ans
