# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        result = ListNode()
        dummy = result
        rem = 0
        while l1 or l2:
            res = l1 or l2
            op = 0

            if l1:
                op += l1.val
                l1 = l1.next
            if l2:
                op += l2.val
                l2 = l2.next                

            op += rem
                       
            print(op)
            rem, op = divmod(op,10)
            print(op)
            res.val = op
            result.next = res
            result = result.next
        
        if rem == 1:
            result.next = ListNode(1)
        return dummy.next

