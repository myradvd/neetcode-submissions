class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        # Possibility is hashmap both and compare.
        counts = {}
        for l1, l2 in zip(s, t):
            counts[l1] = counts.get(l1, 0) + 1
            counts[l2] = counts.get(l2, 0) - 1
            
        return all(val == 0 for val in counts.values())

            