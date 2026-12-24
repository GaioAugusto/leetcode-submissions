# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        head = ListNode()
        temp = head

        carry = 0        
        while l1 and l2:
            temp.next = ListNode((carry + l1.val + l2.val) % 10)
            temp = temp.next
            if l1.val + l2.val + carry > 9:
                carry = 1
            else:
                carry = 0
            
            l1 = l1.next
            l2 = l2.next
        
        if l1 is None:
            while l2:
                temp.next = ListNode((carry + l2.val) % 10)
                temp = temp.next
                if l2.val + carry > 9:
                    carry = 1
                else:
                    carry = 0
                
                l2 = l2.next

        elif l2 is None:
            while l1:
                temp.next = ListNode((carry + l1.val) % 10)
                temp = temp.next
                if l1.val + carry > 9:
                    carry = 1
                else:
                    carry = 0
                
                l1 = l1.next
        
        if carry == 1:
            temp.next = ListNode(1)
            
        return head.next