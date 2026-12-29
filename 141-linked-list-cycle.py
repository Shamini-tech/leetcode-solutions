# LeetCode 141: Linked List Cycle
# Approach: fast and slow pointers meet only if the list has a cycle.
# Time: O(n), Space: O(1)

from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True

        return False


if __name__ == "__main__":
    values = list(map(int, input("Enter numbers separated by spaces: ").split()))
    pos = int(input("Enter index where the tail connects (-1 for no cycle): "))

    nodes = [ListNode(value) for value in values]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]

    head = nodes[0] if nodes else None
    print(Solution().hasCycle(head))
