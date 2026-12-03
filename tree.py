#Tree
"""
গাছের মতো কাঠামো: একটা root থেকে শাখা বেরোয়, প্রতিটা node-এর নিচে এক বা একাধিক child।
সবচেয়ে সাধারণ binary tree-তে প্রতিটার সর্বোচ্চ ২টা child (বাম ও ডান)।

      2
     / \
    1   3
"""
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

root = TreeNode(2)
root.left = TreeNode(1)
root.right = TreeNode(3)

def inorder(node):               # recursion!
    if node is None:             # base case
        return
    inorder(node.left)
    print(node.val)
    inorder(node.right)

inorder(root)    # 1, 2, 3

#Recursion শেখার সময় যে "ভেতরে একই গঠন" নিয়ম দেখেছিলে, tree ঠিক সেটাই। আর Binary Search Tree (BST)-তে বামে ছোট, ডানে বড় মান রাখা হয়, ফলে খোঁজা দ্রুত হয়।
#কোথায় লাগে: ফোল্ডার কাঠামো, কোম্পানির পদবিন্যাস, HTML-এর গঠন, ডেটাবেস ইনডেক্স।