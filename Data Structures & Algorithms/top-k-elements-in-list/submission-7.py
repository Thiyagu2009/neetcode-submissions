class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create map
        num_map = {}
        for num in nums:
            if num in num_map:
                num_map[num]+=1
            else:
                num_map[num]=1
        #print(num_map.items())
        sort_tup= sorted(num_map.items(), key=lambda x:x[1],reverse = True)
        return[x[0] for x in sort_tup][:k]
