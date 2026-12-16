class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countDict1 = {}
        countDict2 = {}

        for a in s:
            if a not in countDict1:
                countDict1[a] = 1
            else:
                countDict1[a] += 1
        for b in t:
            if b not in countDict2:
                countDict2[b] = 1
            else:
                countDict2[b] += 1
    
        return countDict1 == countDict2