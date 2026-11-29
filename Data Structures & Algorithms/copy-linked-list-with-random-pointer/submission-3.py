"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # hashMap: key (old node) -> val (copy node)
        oldToCopy = {}
        cur = head

        while cur:
            oldToCopy[cur] = oldToCopy.get(cur, Node(cur.val))

            # set the next node. If next does not exist yet, create it
            if not cur.next:
                oldToCopy[cur.next] = None
            else:
                oldToCopy[cur.next] = oldToCopy.get(cur.next, Node(cur.next.val))
            oldToCopy[cur].next = oldToCopy[cur.next]

            # set the rand node
            if not cur.random:
                oldToCopy[cur.random] = None
            else:
                oldToCopy[cur.random] = oldToCopy.get(cur.random, Node(cur.random.val))
            oldToCopy[cur].random = oldToCopy[cur.random]

            cur = cur.next
        
        return oldToCopy.get(head, None)


        # oldToCopy:
        # 1 -> 1 (next = 2, random = )