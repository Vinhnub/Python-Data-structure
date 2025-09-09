n = int(input())
list_fibonacy = [0, 1]
for i in range(n+1):
    if i == 0 or i == 1: continue
    val = list_fibonacy[i-1] + list_fibonacy[i-2]
    list_fibonacy.append(val)
print(list_fibonacy[n])