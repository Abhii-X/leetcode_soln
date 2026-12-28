class Solution:
    def countAndSay(self, n: int) -> str:

        start = '1'

        def count_say(x):
            count = 1
            f = ""

            for i in range(1, len(x)):
                if x[i] == x[i - 1]:
                    count += 1
                else:
                    f += str(count) + x[i - 1]
                    count = 1

            f += str(count) + x[-1]
            return f

        for i in range(1, n):
            t = count_say(start)
            start = t

        return start
