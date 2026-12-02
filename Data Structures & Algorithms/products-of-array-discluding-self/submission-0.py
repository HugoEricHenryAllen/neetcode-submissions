class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = [0 for i in range(0, len(nums) + 2)]
        res[0] = 1
        res[len(nums)+1] = 1
        for i in range(1, len(nums)+1):
            
            res[i] = res[i-1] * nums[i-1]


        post = [0 for i in range(0, len(nums) + 2)]
        post[0] = 1
        post[len(nums)+1] = 1
        for i in range(len(nums), 0, -1):
            
            post[i] = post[i+1] * nums[i-1]

        ans = [res[i-1] * post[i+1] for i in range(1,len(nums)+1)]
        return ans