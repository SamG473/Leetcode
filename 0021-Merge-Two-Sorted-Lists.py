# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()      # fake start node
        tail = dummy            # last node of the new list

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1        # attach list1's node
                list1 = list1.next       # move list1 forward
            else:
                tail.next = list2        # attach list2's node
                list2 = list2.next       # move list2 forward
            tail = tail.next             # move tail onto the node just attached

        tail.next = list1 or list2       # attach whatever's left
        return dummy.next                # real list starts after the dummy
            
