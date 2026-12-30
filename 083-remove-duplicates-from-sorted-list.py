# LeetCode 83: Remove Duplicates from Sorted List
# Approach: skip the next node whenever it repeats the current value.
# Time: O(n), Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        curr = head

        while curr and curr.next:
            if curr.val == curr.next.val:
                curr.next = curr.next.next
            else:
                curr = curr.next

        return head


if __name__ == "__main__":
    values = list(map(int, input("Enter a sorted list: ").split()))

    head = None
    for value in reversed(values):
        head = ListNode(value, head)

    node = Solution().deleteDuplicates(head)
    result = []

    while node:
        result.append(node.val)
        node = node.next

    print(result)
