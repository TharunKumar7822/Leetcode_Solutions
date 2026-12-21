class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}  # creates the empty storage like keys and values like (index : value)
        for i , num in enumerate(nums):
            need = target - num   # need = 9-2 = 7  7 is in 1 index
                                  # need = 9-7 = 2  2 is in 0 index 
                                  # sum of 7 + 2 = 9
                                  

            if need in seen:         # need 2 and 7 avalible in seen with index 0,1
                return [seen[need],i] 
            seen[num] = i  # 2 = 0 
                           # 7 = 1
                           # added to the seen dictoinary
        return []