class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        first = strs[0]
        for i in range(len(first)):          # outer: each column
            for s in strs[1:]:               # inner: each other string
                if i == len(s) or s[i] != first[i]:
                    return first[:i]         # prefix is everything before i
        return first                         # whole first string matched