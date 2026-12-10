
class Solution:
    def pathSum(self, root, targetSum):
        result = []

        def dfs(node, path, remaining):
            if not node:
                return

            path.append(node.val)
            remaining -= node.val

            # Check if leaf node and sum matches
            if not node.left and not node.right:
                if remaining == 0:
                    result.append(path[:])
            else:
                dfs(node.left, path, remaining)
                dfs(node.right, path, remaining)

            # Backtracking
            path.pop()

        dfs(root, [], targetSum)
        return result
