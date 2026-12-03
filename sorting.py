"""
   নাম	                               ধারণা	                                         complexity
Selection sort	           প্রতিবার সবচেয়ে ছোটটা বেছে সামনে আনা	                                O(n²)
Insertion sort	           তাস সাজানোর মতো, একটা একটা করে জায়গায় বসানো                         	O(n²)
Merge sort	             অর্ধেক অর্ধেক করে ভাঙো, সাজাও, জোড়া লাগাও (recursion)	                 O(n log n)
Quick sort	             একটা মান ধরে ছোটগুলো বামে, বড়গুলো ডানে (recursion)	                 গড়ে O(n log n)

বাস্তবে পাইথনের নিজের sort() আর sorted() ব্যবহার করো। ওগুলো অনেক দ্রুত ও নির্ভরযোগ্য।
এই sort-গুলো শেখা হয় চিন্তা করার ধরন বোঝার জন্য, আর ইন্টারভিউয়ের জন্য।
"""
#Sorting (সাজানো)
#Bubble sort (সবচেয়ে সহজ, কিন্তু ধীর, O(n²)): পাশাপাশি দুটো তুলনা করে ভুল ক্রমে থাকলে অদলবদল।
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print(bubble_sort([5, 2, 9, 1]))   # [1, 2, 5, 9]
#কোথায় লাগে: র‍্যাংকিং, প্রোডাক্ট দাম অনুযায়ী সাজানো, binary search-এর আগের ধাপ।

