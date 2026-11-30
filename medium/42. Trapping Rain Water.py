'''

Example 1:


Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
Example 2:

Input: height = [4,2,0,3,2,5]
Output: 9'''

#Code;

class Solution:
    def trap(self, height: List[int]) -> int:
        w=0
        m=height.index(max(height))
        x=height[0]
        for i in range(1,m+1):
            if height[i]>x:
                x=height[i]
            else:
                w+=x-height[i]
        x=height[-1]
        for i in range(len(height)-2,m-1,-1):
            if height[i]>x:
                x=height[i]
            else:
                w+=x-height[i]
        return w
