import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []
        head = ListNode(val=-1)
        node = head
        # push all heads
        for li_index, li in enumerate(lists):
            if li:
                heapq.heappush(heap, (li.val, li_index,li))
                lists[li_index] = lists[li_index].next
        while heap:
            val, li_index, node.next  = heapq.heappop(heap)
            node = node.next
            if lists[li_index]:
                heapq.heappush(heap, (lists[li_index].val, li_index, lists[li_index]))
                lists[li_index] = lists[li_index].next
        return head.next
