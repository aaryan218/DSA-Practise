class Solution(object):
    def isValidBST(self, root):
        res = []
        def inorder(root):
            if not root:
                return
            inorder(root.left)
            res.append(root.val)
            inorder(root.right)
        inorder(root)
        for i in range(len(res)-1):
            if res[i] >= res[i+1]:
                return False
        return True
