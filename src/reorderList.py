from collections import deque


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # Guard against None
        if not head:
            return

        deq: deque[ListNode] = deque()  # Store list in reverse order
        right = True  # Side of deque to pop from
        cur = head.next  # First node after head

        while cur:
            deq.append(cur)
            cur = cur.next

        for _ in range(len(deq)):
            if right:
                head.next = deq.pop()
                right = False
            else:
                head.next = deq.popleft()
                right = True
            head = head.next

        # Prevent LL from being circular
        head.next = None


if __name__ == "__main__":
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    Solution().reorderList(head)
