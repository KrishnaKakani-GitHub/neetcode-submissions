from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        countDict = {}

        for num in nums:
            if num not in countDict:
                countDict[num] = 1
            else:
                countDict[num] += 1
        
        for count in countDict.values():
            if count > 1:
                return True
        return False
    