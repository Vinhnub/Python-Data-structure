import csv
import time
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
my_data = []
with open('databooks.csv','r', encoding='utf-8') as file:
    all_data = csv.reader(file)
    for line in all_data:
        my_data.append(line)
timeS = time.time()
QuickSort(my_data, 0, len(my_data)-1)
print(time.time() - timeS)
