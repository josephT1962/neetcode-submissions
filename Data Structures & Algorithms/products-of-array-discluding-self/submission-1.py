class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        return_list=[]
        ''' O(n^2)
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
        '''
        return_array = []
        previous_product = 1

        for i in range(len(nums)):
            # Include the current number in every earlier answer.
            return_array = [x * nums[i] for x in return_array]

            # The current answer starts with the product of earlier numbers.
            return_array.append(previous_product)

            previous_product *= nums[i]

        return return_array


