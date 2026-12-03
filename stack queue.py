#stack
stack = []
stack.append(1)     # push
stack.append(2)
stack.append(3)
print(stack.pop())  # 3 (শেষেরটা আগে বের)
print(stack)        # [1, 2]

#কোথায় লাগে: ব্রাউজারের Back বাটন, Undo (Ctrl+Z),
# বন্ধনী মেলানো ( [ { } ] ), আর recursion-এর ভেতরে পাইথন নিজেই stack ব্যবহার করে (আগে "নামা আর ওঠা" দেখেছিলে)।
#LIFO: Last In, First Out

#Queue
from collections import deque

q = deque()
q.append("Ali")        # enqueue
q.append("Sam")
q.append("Zubayer")
print(q.popleft())     # Ali (প্রথমজন আগে বের)
print(q)               # deque(['Sam', 'Zubayer'])

#queue-র জন্য list.pop(0) নয়, deque ব্যবহার করো, কারণ deque-এ সামনে থেকে বের করা অনেক দ্রুত।
#কোথায় লাগে: প্রিন্টারের কাজের লাইন, অর্ডার প্রসেসিং, ডেটা পাঠানোর ক্রম, আর graph-এর BFS।
#FIFO: First In, First Out
