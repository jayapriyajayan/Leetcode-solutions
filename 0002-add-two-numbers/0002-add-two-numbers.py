class Solution:
    def addTwoNumbers(self, l1, l2):
        head = ListNode(0)   
        tail = head
        carry = 0

        while l1 or l2 or carry:
            a = l1.val if l1 else 0
            b = l2.val if l2 else 0

            s = a + b + carry
            carry = s // 10

            tail.next = ListNode(s % 10)
            tail = tail.next

           
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return head.next
         
