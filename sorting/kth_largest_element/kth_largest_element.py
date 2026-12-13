import random


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        """
        """
        def partition(a: list, lo: int, hi: int) -> int:
            """
            """
            i = lo
            k = lo
            pivot = random.randint(lo, hi)
            a[pivot], a[hi] = a[hi], a[pivot]
            pivot = hi
            pivot_value = a[pivot]
            for j in range(i, pivot):
                if a[j] < pivot_value:
                    a[i], a[j] = a[j], a[i]
                    # corrects if "if" above moves k
                    if k < pivot and a[k] < pivot_value and i == k:
                        k += 1
                    i += 1
                if k < pivot and a[j] == pivot_value:
                    a[k], a[j] = a[j], a[k]
                    k+=1
            a[k], a[pivot] = a[pivot], a[k]
            return [i, k]
        def finder(a: list[int], k: int)-> int:
            """
            l 7, k=5, k=2
            """
            left = 0
            right = len(a) - 1
            mid = partition(a, left, right)
            cond = k < mid[0] or k> mid[1]
            while cond:
                if k < mid[0]:
                    # element is to the left, we move right 
                    right = mid[0] - 1
                if k > mid[1]:
                    # element is to the right, we move left
                    left = mid[1] +1
                mid = partition(a, left, right)
                cond = k < mid[0] or k > mid[1]
            return a[k] 
        return finder(nums, len(nums) - k)
