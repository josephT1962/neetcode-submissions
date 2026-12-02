class Solution:
    def validPalindrome(self, s: str) -> bool:
        length=len(s)
        odd=0
        even=0
        if length%2==0:
            even=1
        else:
            odd=1
        if odd:
            begin_index=0
            end_index=length-1
            delete_one=1
            search=length//2
            for i in range(search):
                if s[begin_index]==s[end_index]:
                    begin_index+=1
                    end_index-=1
                else:
                    if delete_one:
                        if s[begin_index+1]==s[end_index]:
                            begin_index+=1
                            end_index-=1
                            delete_one =0
                        elif s[begin_index]==s[end_index-1]:
                            begin_index+=1
                            end_index-=1
                            delete_one=0
                        else:
                            return False
                    else:
                        return False
            return True
        if even:
            begin_index=0
            end_index=length-1
            delete_one=1
            for i in range(length//2):
                if s[begin_index]==s[end_index]:
                    begin_index+=1
                    end_index-=1
                else:
                    if delete_one:
                        if s[begin_index+1]==s[end_index]:
                            begin_index+=1
                            delete_one =0
                        elif s[begin_index]==s[end_index-1]:
                            end_index-=1
                            delete_one=0
                        else:
                            return False
                    else:
                        return False
            return True

