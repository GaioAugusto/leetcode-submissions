# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return None

        if list1 is None:
            return list2
        
        if list2 is None:
            return list1

        p1 = list1
        p2 = list2
        new_head = ListNode()

        if p1.val > p2.val:
            new_head = list2
            p2 = p2.next
        else:
            new_head = list1
            p1 = p1.next

        temp = new_head

        while p1 and p2:
            if p1.val > p2.val:
                temp.next = p2
                p2 = p2.next
            else:
                temp.next = p1
                p1 = p1.next
            
            temp = temp.next
        
        if p1 is None:
            temp.next = p2
        else:
            temp.next = p1

        return new_head