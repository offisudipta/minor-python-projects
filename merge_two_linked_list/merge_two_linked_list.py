# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        starting = end = ListNode()
        while list1 and list2:
            if list1.val <= list2.val:
                end.next = ListNode()
                end.next.val = list1.val
                list1 = list1.next
            else:
                end.next = ListNode()
                end.next.val = list2.val
                list2 = list2.next
            end = end.next
        end.next = list1 or list2
        return starting.next
