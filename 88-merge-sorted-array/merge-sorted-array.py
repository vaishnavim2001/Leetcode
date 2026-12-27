class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        arr1 = nums1[:m]
        arr2 = nums2[:n]
        merged = arr1 + arr2
        merged.sort()
        nums1[:] = merged
            
        