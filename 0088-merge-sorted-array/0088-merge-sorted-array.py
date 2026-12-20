class Solution:
    def merge(self, A: list[int], m: int, B: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        idx, j, i = m+n-1, n-1, m-1 
        while (j >= 0 and i >= 0):
            if (A[i] >= B[j]):
                A[idx] = A[i]
                idx -= 1
                i -= 1
            else:
                A[idx] = B[j]
                idx -= 1
                j -= 1
        while (j>= 0):
            A[idx] = B[j]
            idx -= 1
            j -= 1
        
        # time: O(m+n)
        #This technique is called In-Place Merging from the Back.