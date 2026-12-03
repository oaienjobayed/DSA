#Searching (খোঁজা)
#ক) Linear search: একটা একটা করে সব দেখা। O(n)।

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

print(linear_search([5, 3, 8, 1], 8))   # 2

#খ) Binary search: তালিকা আগে থেকে সাজানো থাকলে প্রতিবার মাঝখানে দেখে অর্ধেক বাদ দেওয়া। O(log n)।
"""
তুলনা: অভিধানে শব্দ খোঁজার সময় তুমি প্রথম পাতা থেকে পড়ো না, মাঝখান খুলে দেখো শব্দটা আগে না পরে, তারপর সেই অর্ধেকে যাও। এটাই binary search।
"""
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1        # ডান অর্ধেকে খোঁজো
        else:
            high = mid - 1       # বাম অর্ধেকে খোঁজো
    return -1

print(binary_search([1, 3, 5, 8, 10], 8))   # 3
#কোথায় লাগে: ডেটাবেসে খোঁজা, সাজানো তালিকায় দ্রুত কিছু বের করা।