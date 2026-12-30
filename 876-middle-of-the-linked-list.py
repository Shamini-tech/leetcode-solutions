# LeetCode 876: Middle of the Linked List
# Approach: fast moves two steps while slow moves one.
# Time: O(n), Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow


if __name__ == "__main__":
    values = list(map(int, input("Enter numbers separated by spaces: ").split()))

    head = None
    for value in reversed(values):
        head = ListNode(value, head)

    node = Solution().middleNode(head)
    result = []

    while node:
        result.append(node.val)
        node = node.next

    print(result)
