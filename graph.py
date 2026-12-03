"""
Node (বিন্দু) আর তাদের মধ্যে edge (সংযোগ)। তুলনা: ফেসবুকের বন্ধুত্ব, মানচিত্রের শহর ও রাস্তা।
Tree আসলে graph-এরই একটা বিশেষ রূপ।
পাইথনে সাধারণত dictionary দিয়ে রাখা হয় (কে কার সঙ্গে যুক্ত):
পরিস্থিতি	                          ব্যবহার করো
কিছু খুঁজব, ডেটা সাজানো	            Binary search
কিছু খুঁজব, ডেটা সাজানো নয়	           Linear search বা set/dict
শেষ কাজ আগে ফেরত (Undo, বন্ধনী)       	Stack
আগে আসা আগে সেবা (লাইন)	             Queue (deque)
ঘন ঘন মাঝে ঢোকানো/মোছা	             Linked list
ভেতরে ভেতরে স্তরের গঠন	               Tree (recursion)
সম্পর্ক, নেটওয়ার্ক, পথ	               Graph (BFS/DFS)
দ্রুত খোঁজা বা গোনা                 	dict / set
"""
#graph
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": []
}

"BFS (প্রস্থ-ভিত্তিক): কাছের জিনিস আগে, queue দিয়ে:"
from collections import deque

def bfs(start):
    visited = {start}
    q = deque([start])
    while q:
        node = q.popleft()
        print(node)
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb)
                q.append(nb)

bfs("A")    # A, B, C, D

"DFS (গভীরতা-ভিত্তিক): এক পথে যতটা পারা যায় গভীরে, recursion দিয়ে:"
def dfs(node, visited):
    visited.add(node)
    print(node)
    for nb in graph[node]:
        if nb not in visited:
            dfs(nb, visited)

dfs("A", set())    # A, B, D, C
#visited রাখা জরুরি, নইলে ঘুরে ঘুরে একই জায়গায় ফিরে এসে অসীম লুপ হবে।
#কোথায় লাগে: Google Maps-এর সবচেয়ে ছোট পথ, বন্ধুর সুপারিশ, নেটওয়ার্ক, ধাঁধার সমাধান।

#Hash Table (বাড়তি, কিন্তু খুব গুরুত্বপূর্ণ)
"পাইথনের dictionary আর set আসলে hash table। key দিয়ে খুঁজলে প্রায় O(1), অর্থাৎ ডেটা যত-ই হোক, প্রায় সঙ্গে সঙ্গে পাওয়া যায়।"
marks = {"Rahim": 85, "Karim": 70}
print(marks["Rahim"])     # 85, দ্রুত

seen = set()
seen.add(5)
print(5 in seen)          # True, দ্রুত (list-এর `in` ধীর, O(n))
#কোথায় লাগে: গোনা, ডুপ্লিকেট খোঁজা, ক্যাশ, প্রায় প্রতিটা প্রজেক্টে।