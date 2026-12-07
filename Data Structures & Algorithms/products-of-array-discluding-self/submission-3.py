class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # create forward product array
        fwd_product = []
        prev=1
        for num in nums:
            fwd_product.append(num*prev)
            prev=num*prev
        #print(fwd_product)

        

        next_num = 1
        backward_prod = []
        for num in range(len(nums)-1,-1,-1):
            backward_prod.append(nums[num]*next_num)
            next_num = nums[num]*next_num
        backward_prod = (backward_prod[::-1])


        prev=1
        res=[]
        for i in range(len(nums)):
            if i==0:
                print(i,backward_prod[1])
                res.append(backward_prod[1])
            elif i==(len(nums)-1):
                res.append(fwd_product[i-1])
            else:
                res.append(fwd_product[i-1]*backward_prod[i+1])
        return res
        



