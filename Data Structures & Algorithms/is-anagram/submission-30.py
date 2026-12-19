class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        map = defaultdict(int)

        for c in s:
            map[c] += 1
        for c in t:
            map[c] -= 1
        for key, value in map.items():
            if value != 0: return False
        return True
