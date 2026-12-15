class Solution:
    def calPoints(self, operations: List[str]) -> int:
        list_after_operation=[]
        for i in operations:
            if i == "D":
                list_after_operation.append(int(list_after_operation[-1])*2)
            elif i == "+":
                list_after_operation.append(int(list_after_operation[-1])+int(list_after_operation[-2]))
            elif i =="C":
                list_after_operation.remove(list_after_operation[-1])
            else:
                list_after_operation.append(int(i))
        return sum(list_after_operation)

