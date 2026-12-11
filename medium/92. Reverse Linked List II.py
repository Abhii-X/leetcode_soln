'''

Example 1:


Input: head = [1,2,3,4,5], left = 2, right = 4
Output: [1,4,3,2,5]
Example 2:

Input: head = [5], left = 1, right = 1
Output: [5]'''

#Code:

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

        if head is None or left == right:
            return head

        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        k = 1
        while k < left:
            prev = prev.next
            k += 1

        curr = prev.next


        p = None
        t = curr
        count = left

        while count <= right:
            next_node = t.next
            t.next = p
            p = t
            t = next_node
            count += 1

        prev.next = p
        curr.next = t

        return dummy.next
