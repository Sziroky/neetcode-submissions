class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = {}
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            out[key] = out.get(key,[]) + [strs[i]]
        return list(out.values())


       