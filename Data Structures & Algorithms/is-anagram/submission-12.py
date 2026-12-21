class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """Needs to have the same characters. Needs to have the same length"""
        solutions = ["Sorting", "HashMap", "HashTable"]
        use = solutions[1]

        #Despite the method checking len first applies everywhere
        if len(s) != len(t):
            return False

        # Sorting
        if use == "Sorting":
            return sorted(s) == sorted(t)
        
        # HashMap
        if use == "HashMap":
            d_s = {}
            d_t = {}

            for i in range(len(s)):
                d_s[s[i]] = d_s.get(s[i],0) + 1
                d_t[t[i]] = d_t.get(t[i],0) + 1
            return d_s == d_t
        
        # HashTable
        if use == "HashTable":
            count = [0] * 26
        
        # check the position of letter -> normalize it -> if 
        for i in range(len(s)):
            count[ord(s[i]) - ord("a")] += 1
            count[ord(t[i]) - ord("a")] -= 1
        
        for val in count:
            if val != 0:
                return False
        return True