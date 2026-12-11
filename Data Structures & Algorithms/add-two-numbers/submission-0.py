# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0

        while l1 != None or l2 != None or carry != 0:
            firstVal = l1.val if l1 != None else 0
            secondVal = l2.val if l2 != None else 0
            
            sumVal = firstVal + secondVal + carry
            carry = sumVal // 10
            sumVal %= 10
            curr.next = ListNode(sumVal)

            curr = curr.next
            l1 = l1.next if l1 != None else None
            l2 = l2.next if l2 != None else None
    
        return dummy.next
