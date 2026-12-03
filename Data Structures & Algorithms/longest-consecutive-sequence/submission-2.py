class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        set_nums = set(nums)
        seq = set()

        for n in nums:
            if n-1 in set_nums:
                continue
            
            i=1
            while n + i in set_nums:
                i += 1


            seq.add(i)

        if len(seq) == 0:
            return 0
        return max(seq)

        