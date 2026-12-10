class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
       for i in range(len(numbers)-1,-1,-1):
           if numbers[i]<target:
                look_for=target-numbers[i]
                for j in range(i,-1,-1):
                    if numbers[j]==look_for:
                        return[numbers[j],numbers[i]]