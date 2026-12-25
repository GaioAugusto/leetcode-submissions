# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def remove_next(self, node):
        if node.next:
            node.next = node.next.next
            return True
        return None

    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        t1 = head

        while t1:
            t2 = t1.next
            flag = 0
            while t2 and t2.val == t1.val:
                flag = 1
                self.remove_next(t1)
                t2 = t1.next
            
            if flag == 1:
                self.remove_next(prev)
            else:
                prev = t1

            t1 = t2

        return dummy.next