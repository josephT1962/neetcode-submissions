class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''
        O(n^2)
        for i in range(len(numbers)-1,-1,-1):
                look_for=target-numbers[i]
                for j in range(i-1,-1,-1):
                    if numbers[j]==look_for:
                        return[j+1,i+1] 
        '''
        pointer_start=0
        nums=numbers
        pointer_end=len(numbers)
        for i in range(len(numbers)//2):
          if nums[pointer_start]+nums[pointer_end-1]>target:
            pointer_end-=1
          elif nums[pointer_start]+nums[pointer_end-1]<target:
            pointer_start+=1
        return [pointer_start+1,pointer_end]
