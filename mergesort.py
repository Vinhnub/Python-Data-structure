import csv
import time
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
my_data = []
with open('databooks.csv','r', encoding='utf-8') as file:
    all_data = csv.reader(file)
    for line in all_data:
        my_data.append(line)
timeS = time.time()
MergeSort(my_data)
print(time.time() - timeS)
