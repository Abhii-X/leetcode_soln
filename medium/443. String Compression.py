class Solution:
    def compress(self, chars: list[str]) -> int:
        
        s = ""
        i = 0
        count = 1
        while i < len(chars):

            a = chars[i]

            if i < len(chars) - 1 and chars[i] == chars[i + 1]:

                count += 1
                i += 1

            else:
                if count > 1:
                    a += str(count)

                s += a
                i += 1
                count = 1

        chars[:] = list(s)
        return len(s)
