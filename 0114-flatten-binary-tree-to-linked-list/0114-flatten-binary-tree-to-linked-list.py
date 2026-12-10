
class Solution:
    def flatten(self, root):
        if not root:
            return

        self.flatten(root.left)
        self.flatten(root.right)

        left = root.left
        right = root.right

        # Move left subtree to the right
        root.left = None
        root.right = left

        # Find the end of the new right subtree
        curr = root
        while curr.right:
            curr = curr.right

        # Attach the original right subtree
        curr.right = right
