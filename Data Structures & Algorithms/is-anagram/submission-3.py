class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        # Possibility is hashmap both and compare.
        stor1, stor2 = {}, {}
        for l1, l2 in zip(s, t):
            stor1[l1] = stor1.get(l1, 0) + 1
            stor2[l2] = stor2.get(l2, 0) + 1
            
        return stor1 == stor2

            