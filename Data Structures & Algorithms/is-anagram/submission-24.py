class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map = defaultdict(int)
        if len(s) != len(t): return False

        for char in s:
            map[char] += 1
        for char in t:
            map[char] -= 1
        
        for key, value in map.items():
            if value != 0:
                return False

        return True