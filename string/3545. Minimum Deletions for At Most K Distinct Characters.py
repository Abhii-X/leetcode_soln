class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = {}
        for  i in s:
            f[i] = f.get(i , 0) + 1

        print(f)

        if len(f) <= k:
            return 0

        req = 0
        x = len(f)
        t = set()

        while x != k:
            small = float('inf')
            m = None
            for i , j in f.items():
                if j < small and i not in t:
                    small = j
                    m = i
                
                
            t.add(m)
            req += small
            x -= 1

        return req
