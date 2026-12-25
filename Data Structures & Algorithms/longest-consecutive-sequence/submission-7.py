class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_length = 0

        for i in nums_set:
            curr_num = i+1
            curr_length = 1
           
            while(curr_num in nums_set and (i-1) not in nums_set):
                curr_num+=1
                curr_length+=1
            max_length = max(curr_length,max_length)
        return max_length
            