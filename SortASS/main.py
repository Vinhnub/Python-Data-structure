import csv
import time
def SelectionSort(oList):
    n = len(oList)
    for i in range(n - 1):
        minIndex = i
        for j in range(i + 1, n):
            if oList[j] < oList[minIndex]:
                minIndex = j
        oList[i], oList[minIndex] = oList[minIndex], oList[i]
    return oList
def Merge(list1, list2):
    i = 0
    j = 0
    lst = []
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            lst.append(list1[i])
            i += 1
        else:
            lst.append(list2[j])
            j += 1
    while i < len(list1):
        lst.append(list1[i])
        i += 1
    while j < len(list2):
        lst.append(list2[j])
        j += 1
    return lst

def MergeSort(oList):
    if len(oList) <= 1:
        return oList
    leftSubList = MergeSort(oList[:(len(oList)//2)])
    rightSubList = MergeSort(oList[(len(oList)//2):])
    return Merge(leftSubList, rightSubList)

def Partition(oList, left, right):
    pivot = oList[right]  
    i = left        
    for j in range(left, right):
        if oList[j] <= pivot:
            oList[i], oList[j] = oList[j], oList[i]  
            i += 1
    oList[i], oList[right] = oList[right], oList[i]
    return i

def QuickSort(oList, left, right):
    if left >= right:
        return oList
    pivot_index = Partition(oList, left, right)
    QuickSort(oList, left, pivot_index - 1) 
    QuickSort(oList, pivot_index + 1, right)
    return oList
data = [3, 5, 6, 7, 1, 9, 8, 2, 4]
print(QuickSort(data, 0, len(data)-1))
# data = []
# with open('databooks.csv', 'r', encoding="utf-8") as file:
#     csv_reader = csv.reader(file)
#     for row in csv_reader:
#         data.append(row)
# data = data[:50000]
# print(len(data))
# start = time.time()
# a = MergeSort(data)
# print("Time sort with Merge Sort:", time.time() - start)
# start = time.time()
# b = QuickSort(data, 0, len(data)-1)
# print("Time sort with Quick Sort:", time.time() - start)
# start = time.time()
# c = SelectionSort(data)
# print("Time sort with Seletion Sort:", time.time() - start)
# Đơn vị thời gian: giây
# Kết quả khi sort dữ liệu thực tế kích thước 10000
# Time sort with Merge Sort: 0.0338134765625 
# Time sort with Quick Sort: 0.021717309951782227 
# Time sort with Seletion Sort: 4.691131114959717
# 20000
# Time sort with Merge Sort: 0.0746147632598877
# Time sort with Quick Sort: 0.050042152404785156
# Time sort with Seletion Sort: 19.140210390090942
# 50000
# Time sort with Merge Sort: 0.20340704917907715
# Time sort with Quick Sort: 0.15013647079467773
# Time sort with Seletion Sort: 197.71138167381287
# So sánh giữa các loại sort thì khi dữ liệu tăng dần thời gian sort của selection sort càng lâu hơn so với 2 loại còn lại.
# So sánh giữa Merge Sort và Quick Sort thì Quick sort có phần nhanh hơn một ít so với Merge sort trong các dữ liệu thực tế.