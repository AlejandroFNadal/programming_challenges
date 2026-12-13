def partition(a: list[int], lo: int, hi: int) -> int:
    """Use a[hi] as the pivot. Rearrange a[lo..hi] so everything smaller
    than the pivot comes before it and everything else after it.
    Return the pivot's final index."""
    pivot = hi
    pivot_val = a[pivot]
    i = lo 
    j = lo 
    while j < pivot:
        if a[j] < pivot_val: 
            a[i], a[j] = a[j], a[i]
            i += 1
        j+=1
    a[i], a[pivot] = a[pivot], a[i]
    return i 
        
"""
a has n elements, but we are only interested in the first k-th
Using partition I get all the elements to the left to be smaller than my pivot k
so I can run partition(a, 0, k)
the list cannot be smaller than k
1 2 3 4 5 6
partition of (0, 1) should indeed return 0 
the pivot splits the list in two items: i know everything to the left is smaller
 if the pivot position is bigger than k, i know i need to go to the left
 if i do left and then right, 
 |    |   |
         mid
      newmid
"""
def quickselect(a: list[int], k: int) -> int:
    """Return the k-th smallest value of a (k starts at 0).
    Use partition. a may be reordered."""
    left = 0
    right = len(a) - 1
    mid_ind = partition(a, left, right)
    while mid_ind != k:
        if mid_ind > k:
            # k is in the left side
            right = mid_ind - 1
        if mid_ind < k:
            # k is on the right side
            left = mid_ind + 1
        mid_ind = partition(a, left, right)
    return a[mid_ind]

if __name__ == "__main__":
    a = [3, 2, 1, 5, 6, 4]
    p = partition(a, 0, len(a) - 1)
    #print(a, p)  # expect p == 3, a[:3] has 3, 2, 1 in some order, a[3] == 4
    assert(partition([ 5, 1, 6, 2, 4], 0, 4) == 2)
    assert(partition([3, 2, 8, 16], 0, 3) == 3)
    a = [0, 5, 2, 2, 5, 1, 0, 5]
    assert(partition([0, 5, 2, 2, 5, 1, 0, 5], 0, 7) == 5)
    a = [9, 9, 1, 2, 0, 9]
    print(quickselect([3, 2, 1, 5, 6, 4], 0))
    print(quickselect([2,2,2], 2))
    print(quickselect([5,5,1], 2))
    for k, want in enumerate([1, 2, 3, 4, 5, 6]):
        print(k, quickselect([3, 2, 1, 5, 6, 4], k), want)
