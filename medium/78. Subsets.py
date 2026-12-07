'''

Example 1:

Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
Example 2:

Input: nums = [0]
Output: [[],[0]]'''

#Code:

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        b=[]
        def subset(i,arr):
            if i>=len(nums):
                b.append(arr.copy())
                return
            else:
                arr.append(nums[i])
                subset(i+1,arr)
                arr.pop()
                subset(i+1,arr)
            return b


        subset(0,[])
        return b
