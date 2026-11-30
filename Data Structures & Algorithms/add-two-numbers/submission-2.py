# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = res = ListNode(0)
        carry = 0
        
        while l1 and l2:
            total = l1.val + l2.val

            print(total, carry)
            res.next = ListNode((total + carry) % 10)
            carry = (total + carry) // 10

            res = res.next
            l1 = l1.next
            l2 = l2.next
        
        while l1:
            total = l1.val
            res.next = ListNode((total + carry) % 10)

            carry = (total + carry) // 10
            res = res.next
            l1 = l1.next

        while l2:
            total = l2.val
            res.next = ListNode((total + carry) % 10)

            carry = (total + carry) // 10
            res = res.next
            l2 = l2.next
        
        if carry:
            res.next = ListNode((carry) % 10)
            res = res.next


            
        return dummy.next