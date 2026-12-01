class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        if m==0:
            nums1[:]=nums2
        else:
            for i in range(n-1,-1,-1):
                if i== n-1:
                    search_start=m
                    for j in range(m):
                        if nums2[i]<=nums1[j]:
                            search_start = j                
                            break
                else:

                    for j in range(search_start-1,-1,-1):
                        if nums2[i]<=nums1[j]:
                            search_start = j
                        else:
                            break
                nums1[:]= nums1[:search_start]+[nums2[i]]+nums1[search_start:-1]

            
