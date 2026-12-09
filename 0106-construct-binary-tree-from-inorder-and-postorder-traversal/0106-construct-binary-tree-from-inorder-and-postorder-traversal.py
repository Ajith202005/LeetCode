
class Solution:
    def buildTree(self, inorder, postorder):
        index_map = {val: i for i, val in enumerate(inorder)}
        self.post_index = len(postorder) - 1

        def build(left, right):
            if left > right:
                return None

            root_val = postorder[self.post_index]
            self.post_index -= 1

            root = TreeNode(root_val)

            mid = index_map[root_val]

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)
