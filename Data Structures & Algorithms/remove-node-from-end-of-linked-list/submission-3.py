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
        removeind = len(nodes) - n
        if removeind == 0:
            return temp.next
        nodes[removeind-1].next = nodes[removeind].next
        return temp

