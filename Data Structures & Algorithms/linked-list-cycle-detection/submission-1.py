# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        first = head

        if first == None or first.next == None or first.next.next == None:
            return False

        second = first.next.next
        while second and second.next:
            if first == second:
                return True
            first = first.next
            second = second.next.next

        return False