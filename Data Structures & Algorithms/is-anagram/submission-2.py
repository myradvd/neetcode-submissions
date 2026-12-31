class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        # Possibility is hashmap both and compare.
        stor1={}
        stor2={}
        for l1,l2 in zip(s,t):
            if l1 in stor1:
                stor1[l1]=stor1[l1]+1
            else:
                stor1[l1]=1
            if l2 in stor2:
                stor2[l2]=stor2[l2]+1
            else:
                stor2[l2]=1

        for key in stor1:
            if key in stor2:
                if stor1[key]==stor2[key]:
                    continue
            return False

        return True
            