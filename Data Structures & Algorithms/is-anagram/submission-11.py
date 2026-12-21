class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """Needs to have the same characters. Needs to have the same length"""
        # Length Criterion
        if len(s) != len(t):
            return False
        # Count each value 
        dict_s = {}
        for char in s:
            if dict_s.get(char,None) is None:
                dict_s[char] = 1
            dict_s[char] += 1
        
        dict_t = {}
        for char in t:
            if dict_t.get(char,None) is None:
                dict_t[char] = 1
            dict_t[char] += 1

        return dict_s == dict_t




        