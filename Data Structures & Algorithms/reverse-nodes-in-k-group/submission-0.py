# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)
        tail = dummy.next # revisit 3 lines
        prev = dummy

        # move k forward, make that the "head", tail at beg
        # if k valid ones ahead of it, reverse

        while True:
            
            head = self.moveKForward(tail, k-1)

            if head:
                tmp = head.next
                prev.next = self.reverseList(tail, k)
                prev = tail
                tail = tmp
            else:
                prev.next = tail
                break

        return dummy.next

    def moveKForward(self, head, k):
        for i in range(k):
            if head:
                head = head.next
            else:
                return None
        return head
    
    def reverseList(self, head, k):

        curr = head
        prev = None

        for i in range(k):
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev

        