'''
Example 1:

Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
Example 2:

Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
 '''

#Hint:we need to move left one by one so we used while loop

#Code:

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l,r=0,0
        max_len=0
        count = 0
        while r <len(nums):
            if nums[r]== 0:
                count+=1
            if count > k:
                while count>k:
                    if nums[l]==0:
                        count-=1
                    l+=1
            if count<=k:
                max_len=max(max_len,r-l+1)
            r+=1
        return max_len
