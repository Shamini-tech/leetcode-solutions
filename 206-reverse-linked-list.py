# LeetCode 206: Reverse Linked List
# Approach: walk the list and point each node back to the previous one.
# Time: O(n), Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        prev = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        return prev


if __name__ == "__main__":
    values = list(map(int, input("Enter numbers separated by spaces: ").split()))

    head = None
    for value in reversed(values):
        head = ListNode(value, head)

    node = Solution().reverseList(head)
    result = []

    while node:
        result.append(node.val)
        node = node.next

    print(result)
