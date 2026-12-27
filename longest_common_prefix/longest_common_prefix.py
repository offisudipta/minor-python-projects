class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        result = ''
        k = True
        if len(strs) == 1 or len(strs[0]) == 0:
            return strs[0]
        for i in range(0, len(strs[0])):
            find = strs[0][:i + 1]
            for j in range(0,len(strs)):
                if not strs[j].startswith(find):
                    k = False
            if not k:
                break
            else:
                result = find
        return result
            
            
            