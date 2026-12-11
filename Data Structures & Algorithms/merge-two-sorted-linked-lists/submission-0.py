class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, head1: Optional[ListNode], head2: Optional[ListNode]) -> Optional[ListNode]:
        arr=[]
        while head1 is not None:
            arr.append(head1.val)
            head1=head1.next
        while head2 is not None:
            arr.append(head2.val)
            head2=head2.next
        arr.sort()
        
        dum=ListNode(-1)
        curr=dum
        for i in arr:
            curr.next=ListNode(i)
            curr=curr.next
        return dum.next





        
        

    
        