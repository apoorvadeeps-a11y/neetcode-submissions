
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'node' = None, random: 'node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[node]') -> 'Optional[node]':
        if not head:
            return None
        old_to_new={}

        curr=head
        while curr:
            old_to_new[curr]=Node(curr.val)
            curr=curr.next
        curr=head
        while curr:
            copy_node=old_to_new[curr]
            copy_node.next=old_to_new.get(curr.next)
            copy_node.random=old_to_new.get(curr.random) 
            curr=curr.next
        return old_to_new[head] 
            
            

        