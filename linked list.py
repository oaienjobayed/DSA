#Linked List
#তালিকার মতো, কিন্তু প্রতিটা জিনিস (node) নিজের তথ্য আর পরের node-এর ঠিকানা রাখে। তুলনা: গুপ্তধন খোঁজা, প্রতিটা সূত্র তোমাকে পরের সূত্রের কাছে পাঠায়।
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None      # পরের node, শুরুতে নেই

a = Node(1)
b = Node(2)
c = Node(3)
a.next = b                    # 1 → 2 → 3
b.next = c

cur = a
while cur:
    print(cur.data)           # 1, 2, 3
    cur = cur.next

#এখানে OOP-র class আর object সরাসরি কাজে লাগছে।
#কোথায় লাগে: Music player-এর পরের গান, Undo/Redo, অন্য ডেটা কাঠামো (queue, graph) বানানোর ভিত্তি। ইন্টারভিউতে খুব জনপ্রিয়।