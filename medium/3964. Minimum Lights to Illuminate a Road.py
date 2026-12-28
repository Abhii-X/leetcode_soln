class Solution:
    def minLights(self, lights: list[int]) -> int:
        
        start = [0] * (len(lights) + 1)

        for i in range(len(lights)):

            if lights[i] > 0:
                l = max(0 , i - lights[i])
                r = min(len(lights) - 1 , i + lights[i])

                start[l] += 1
                start[r + 1] -= 1

        
        for i in range(1 , len(lights)):
            start[i] += start[i - 1]

        count = 0
        i = 0

        while i < len(lights):

            if start[i] == 0:
                count += 1
                i += 3

            else:
                i += 1

        
        return count
