from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))     # same for all anagrams
            groups[key].append(s)        # store the ORIGINAL word
        return list(groups.values())