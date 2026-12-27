class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        result = []
        if len(s) < 2:
            return False
        for i in s:
            last_char = result[-1] if len(result) > 0 else ""
            if i in '({[':
                result.append(i)
            elif ((i == ')' and last_char == '(') or (i == '}' and last_char == '{') or (i == ']' and last_char == '[')):
                result.pop()
            else:
                result.append(i)
        if len(result) == 0:
            return True
        else:
            return False
