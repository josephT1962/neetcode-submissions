class Solution:
    def validPalindrome(self, s: str) -> bool:
        length=len(s)
        begin_index=0
        end_index=length-1
        search=length//2
        for i in range(search):
            if s[begin_index]==s[end_index]:
                begin_index+=1
                end_index-=1
            else:
                skip_left = s[begin_index + 1:end_index + 1]
                skip_right = s[begin_index:end_index]

                return (
                    skip_left == skip_left[::-1]
                    or skip_right == skip_right[::-1]
                )
        return True

