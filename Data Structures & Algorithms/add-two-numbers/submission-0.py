# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #Initialize pointers
        dummy = ListNode(0)
        current = dummy
        carry = 0

        #Loop condition
        while l1 or l2 or carry:
            #get current values
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            #perform addition
            total = val1 + val2 + carry
            digit = total %10
            carry = total //10

            #construct the result
            '''I create a new node containing the calculated digit and attach it to the result list. Then I move the current pointer forward.'''
            current.next= ListNode(digit)
            current = current.next

            if l1 :
                l1 = l1.next
            
            if l2:
                l2 = l2.next
        return dummy.next
        '''I return dummy.next because the dummy node is just a placeholder. The actual result starts from the next node'''



        