# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []
        temp = head
        while head:
            nodes.append(head)
            head = head.next
        if len(nodes) == 1:
            return
        if len(nodes) == n:
            temp = temp.next
        elif n==1 and len(nodes) > 1:
            nodes[-n-1].next = None
        else:
            nodes[-(n+1)].next = nodes[-n+1]
        return temp
