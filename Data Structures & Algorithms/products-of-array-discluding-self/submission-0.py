class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        return_list=[]
        for i in range(len(nums)):
            product=0
            for j in range(len(nums)):
                if j==0:
                    product=nums[j]
                elif j!=i:
                    product=product*nums[j]
                #print(product)
            return_list.append(product)
        return return_list