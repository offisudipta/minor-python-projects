class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        r = 0
        i = 0
        length = len(s)
        while i < length:
            if s[i] == 'I':
                if i + 1 < length and s[i + 1] == 'V':
                    r += 4
                    i += 1
                elif i + 1 < length and s[i + 1] == 'X':
                    r += 9
                    i += 1
                else:
                    r += 1
            elif s[i] == 'V':
                r += 5
            elif s[i] == 'X':
                if i + 1 < length and s[i + 1] == 'L':
                    r += 40
                    i += 1
                elif i + 1 < length and s[i + 1] == 'C':
                    r += 90
                    i += 1
                else:
                    r += 10
            elif s[i] == 'L':
                r+= 50
            elif s[i] == 'C':
                if i + 1 < length and s[i + 1] == 'D':
                    r += 400
                    i += 1
                elif i + 1 < length and s[i + 1] == 'M':
                    r += 900
                    i += 1
                else:
                    r += 100
            elif s[i] == 'D':
                r+= 500
            elif s[i] == 'M':
                r+= 1000
            i += 1
        return r

        