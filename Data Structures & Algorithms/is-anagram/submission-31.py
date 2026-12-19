class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        map = [0]*26
        
        for c in s:
            map[ord(c) - ord("a")] += 1

        for c in t:
            map[ord(c) - ord("a")] -= 1
        
        for i in map:
            if i != 0: return False
        return True