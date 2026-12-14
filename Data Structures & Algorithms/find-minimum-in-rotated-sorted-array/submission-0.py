class Solution:
    def findMin(self, nums: List[int]) -> int:

        l = 0
        r = len(nums) - 1
        res = nums[0]

        while l<=r:

            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break


            res = min(res, nums[l])
            m = (l+r)//2
            if nums[m] >= nums[l]:
                l += + 1
            else:
                r -= 1
        return res

        