'''

Example 1:

Input: left = 1, right = 22
Output: [1,2,3,4,5,6,7,8,9,11,12,15,22]
Example 2:

Input: left = 47, right = 85
Output: [48,55,66,77]'''

#Code:

class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        a = []

        for i in range(left, right + 1):
            for j in range(len(str(i))):
                b = int(str(i)[j])

                if b == 0 or i % b != 0:
                    break
            else:
                a.append(i)

        return a
