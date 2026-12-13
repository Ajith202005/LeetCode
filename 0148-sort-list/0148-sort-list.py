
class Solution:
    def sortList(self, head):
        if head is None or head.next is None:
            return head

        # Step 1: Find middle
        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Split the list
        prev.next = None

        # Step 2: Sort both halves
        left = self.sortList(head)
        right = self.sortList(slow)

        # Step 3: Merge sorted halves
        return self.merge(left, right)

    def merge(self, left, right):
        dummy = ListNode(0)
        curr = dummy

        while left and right:
            if left.val <= right.val:
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next

            curr = curr.next

        if left:
            curr.next = left

        if right:
            curr.next = right

        return dummy.next
