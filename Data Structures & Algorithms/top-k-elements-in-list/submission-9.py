class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create map
        num_map = {}
        for num in nums:
            if num in num_map:
                num_map[num]+=1
            else:
                num_map[num]=1
        
        #bucket sort -  create bucket
        bucket=[[] for i in range(len(nums))]
        for key,values in num_map.items():
            #print(key,values)
            bucket[values-1].append(key)

        k_result = []
        #print(bucket)
        for i in range(len(nums)-1,-1,-1):
                for j in bucket[i]:
                    k_result.append(j)
                    if len(k_result)==k:
                        return k_result

        