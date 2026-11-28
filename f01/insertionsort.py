# Insertion sort
# 
# Worst case: theta(n^2)
# Best case: theta(n)
# Average case: theta(n^2)
# 
# General runtime: O(n^2)

def insertionSort(x):
    for i in range(len(x)-1):
        minst_index = i
        for j in range(i+1, len(x)):
            if x[minst_index] > x[j]:
                minst_index = j
        a = x[minst_index]
        x[minst_index] = x[i]
        x[i] = a 
    return x



v = [4,1,67,5,23,3,5,5,5,3,3,5]
print(insertionSort(v))