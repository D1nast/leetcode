# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        count_up = 0
        current_sum = 0
        dummy = ListNode(0)
        current_node = dummy
        while l1 or l2 or count_up:
            # data add,sum
            current_l1 = l1.val if l1 else 0
            current_l2 = l2.val if l2 else 0
            current_sum = current_l1 + current_l2 + count_up
            digit = current_sum % 10
            count_up = current_sum // 10
            # insert next node
            current_node.next = ListNode(digit)
            current_node = current_node.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next 

        return dummy.next

# 連結リストのデータ構造
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# nextが次のノードを指す
# ListNode(0,ListNode(1,ListNode(2,None))) -> 0->1-> 2

