class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
       hashmap = [[nums[0],0]]

       for j in range(1, len(nums)):
        for i in hashmap: 
            if i[0] + nums[j] == target:
                return [i[1],j]
                
        hashmap.append([nums[j],j])
