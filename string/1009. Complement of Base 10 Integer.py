'''

Example 1:

Input: n = 5
Output: 2
Explanation: 5 is "101" in binary, with complement "010" in binary, which is 2 in base-10.
Example 2:

Input: n = 7
Output: 0
Explanation: 7 is "111" in binary, with complement "000" in binary, which is 0 in base-10.'''

#Code:

class Solution:
    def bitwiseComplement(self, n: int) -> int:
        a=bin(n)[2:]
        x=""
        for i in a:
            x+=str(abs(int(i)-1))
        j=len(x)-1
        t,m=0,0
        while j>=0:
            t+=int(x[j])*(2**m)
            m+=1
            j-=1
        return t
