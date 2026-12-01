class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        start_pos=0
        start_num=None
        for i in nums:
            if start_pos==0 or i != start_num:
                nums[start_pos]=i              
                start_num = i
                start_pos+=1

        return start_pos