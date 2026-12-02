'''
Example 1:

Input: moves = "UD"
Output: true
Explanation: The robot moves up once, and then down once. All moves have the same magnitude, so it ended up at the origin where it started. Therefore, we return true.
Example 2:

Input: moves = "LL"
Output: false
Explanation: The robot moves left twice. It ends up two "moves" to the left of the origin. We return false because it is not at the origin at the end of its moves.
'''


#Code:

class Solution:
    def judgeCircle(self, moves: str) -> bool:
        if len(set(moves))==1:
            return False
        a,b,c,d=0,0,0,0
        for i in moves:
            if i=='U':
                a+=1
            elif i=='D':
                b+=1
            elif i=='L':
                c+=1
            else:
                d+=1
        if a==b and c==d:
            return True
        return False
