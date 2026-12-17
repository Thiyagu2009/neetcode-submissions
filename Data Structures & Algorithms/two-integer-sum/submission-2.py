class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr_dict = {i:idx for idx,i in enumerate(nums)}
        print(arr_dict)

        for idx,num in enumerate(nums):
            if ((target-num) in nums) and (idx!=arr_dict[target-num]):
                return [idx,arr_dict[target-num]]
        
        