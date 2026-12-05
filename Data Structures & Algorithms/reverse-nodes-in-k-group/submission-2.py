# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        
        while head:
            # check if there are k nodes left
            end = head
            for _ in range(k - 1):
                if not end or not end.next:
                    return dummy.next
                end = end.next

            # if there is k nodes left
            start = head 
            nxt = end.next 
            self.reverseList(start, nxt, k)
            

            prev.next = end
            prev = start

            head = nxt
        
        return dummy.next

    def reverseList(self, start, prev, k):
        cur = start
        for _ in range(k):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        # start = 1
        # end = 3
        # 3 -> 2 -> 1 -> 4

