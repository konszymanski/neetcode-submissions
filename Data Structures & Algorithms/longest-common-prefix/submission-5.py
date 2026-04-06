class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
        for i in range(len(strs[0])):
            char = strs[0][i]
            for k in range(1, len(strs)):
                if i == len(strs[k]) or strs[k][i] != char:
                    return prefix
            prefix += char
            
        return prefix