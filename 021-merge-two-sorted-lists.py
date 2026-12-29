# LeetCode 21: Merge Two Sorted Lists
# Approach: use a dummy node and keep attaching the smaller front node.
# Time: O(n + m), Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        dummy = ListNode()
        current = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        if list1:
            current.next = list1

        if list2:
            current.next = list2

        return dummy.next


def build_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


if __name__ == "__main__":
    a = list(map(int, input("Enter first sorted list: ").split()))
    b = list(map(int, input("Enter second sorted list: ").split()))

    node = Solution().mergeTwoLists(build_list(a), build_list(b))
    result = []

    while node:
        result.append(node.val)
        node = node.next

    print(result)
