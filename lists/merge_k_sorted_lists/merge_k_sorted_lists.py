import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []
        for li in lists:
            while li:
                heapq.heappush(heap, li.val)
                li = li.next
        if len(heap) == 0:
            return None
        head = ListNode()
        node = head
        if len(heap) == 1:
            node.val = heapq.heappop(heap)
            return node
        while len(heap) > 1:
            node.val = heapq.heappop(heap)
            node.next = ListNode()
            node = node.next
        if len(heap) == 1:
            node.val = heapq.heappop(heap)
        return head
