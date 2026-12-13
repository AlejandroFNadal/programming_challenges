class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def checkBST(root: TreeNode | None, min_con, max_con):
            if root:
                if root.val <= min_con:
                    return False
                if root.val >= max_con:
                    return False

                return checkBST(root.left, min_con, min(max_con, root.val)) and checkBST(root.right, max(min_con, root.val), max_con)
            return True
        return checkBST(root, -2*10**31 , 2*10**31)
