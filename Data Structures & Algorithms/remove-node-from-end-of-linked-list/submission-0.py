class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count =0
        curr=head
        while curr is not None:
            curr=curr.next
            count+=1
            
        if n==count:
            return head.next
        prev=count-n-1
        current=head
        for i in range(prev):
            current=current.next
        current.next= current.next.next
        return head
        

    

        
        