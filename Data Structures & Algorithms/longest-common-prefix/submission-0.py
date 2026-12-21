class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res=""
        
        #iterating through first string
        for i in range(len(strs[0])):
            #iterating each string
            for s in strs:
                if i==len(s) or s[i] != strs[0][i]:
                    return res
            res+=strs[0][i]
        return res
