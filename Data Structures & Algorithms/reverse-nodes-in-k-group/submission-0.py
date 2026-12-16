class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or k <= 1:
            return head

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # 1. Find the kth node from group_prev
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # 2. Reverse the group [group_prev.next ... kth]
            prev, curr = group_next, group_prev.next
            while curr != group_next:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

            # 3. Connect previous group to new head, and advance group_prev
            tmp = group_prev.next  # becomes the tail of the reversed group
            group_prev.next = kth  # kth is now the head of the reversed group
            group_prev = tmp

        return dummy.next