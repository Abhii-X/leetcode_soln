class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        
        f = {}
        ans = [""]
        ch = 97
        x = 3

        for i in range(2 , 10):

            if i == 7 or i == 9:
                x = 4
            
            for j in range(x):

                if ch == 123:
                    break

                f[i] = f.get(i , []) + [chr(ch)]
                ch += 1

        for i in digits:

            temp = []
            for j in ans:

                for k in f[int(i)]:
                    temp.append(j + k)

            ans = temp

        return ans
