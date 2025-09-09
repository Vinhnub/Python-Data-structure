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
my_data = []
with open('databooks.csv','r', encoding='utf-8') as file:
    all_data = csv.reader(file)
    for line in all_data:
        my_data.append(line)
timeS = time.time()
SelectionSort(my_data)
print(time.time() - timeS)
