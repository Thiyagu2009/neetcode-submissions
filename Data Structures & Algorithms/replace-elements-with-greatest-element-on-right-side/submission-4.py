class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # iterate from last
        curr_max = arr[-1]
        arr[-1]=-1
        for i in range(len(arr)-2,-1,-1):
            temp=arr[i]
            arr[i]=curr_max
            curr_max=max(curr_max,temp)
        return arr

                