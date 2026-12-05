# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        
        # if we sort adding one list in at a time the time complexity is
        # O(n) per comparison across k-1 list comparisons... which is O(k*n)

        # if we sort the lists pair-wise then that's O(n) comparisons for only
        # log(k) comparisons (think of MergeSort tree height) so O(nlogn)

        if lists == None or len(lists) == 0: return None # edge case

        if len(lists) == 1: return lists[0] # base case

        # recursion
        mid = len(lists) // 2
        left = self.mergeKLists(lists[:mid])
        right = self.mergeKLists(lists[mid:])
        return self.mergeTwoLists(left, right)

    def mergeTwoLists(self, left, right):
        dummy = ListNode()
        tail = dummy

        while left and right:
            if left.val < right.val: # make tail point to left, then progress left
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next    # then progress tail

        if left: tail.next = left # if remainder of a list
        if right: tail.next = right
        return dummy.next


