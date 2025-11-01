#Quick sort in python
#Function to find the partition position
def partition(A, low, high):

    #Choosing the rightmost element as pivot
    pivot = A[high]

    #Pointer for greater element
    i = low - 1

    #Compare each element with the pivot
    for j in range(low, high):
        if A[j] <= pivot:
            #If element smaller than pivot is found
            #Swap it with the greater element pointed by i
            i = i + 1

            #Swapping element at i with element at j
            A[i], A[j] = A[j], A[i]

    #Swap the pivot element with the greater element specified by i
    (A[i + 1], A[high]) = (A[high], A[i + 1])

    #Return to the position from where the partition is done
    return i + 1
    #Function to perform the quicksort
def quicksort(A, low, high):
    if low < high:

        #Find pivot elements such that
        #Elements smaller than pivot are on the left
        #Elements greater than the pivot are on the right
        pi = partition(A, low, high)

        #Recursive call on the left of the pivot
        quicksort(A, low, pi - 1)

        #Recursive call on the right of the pivot
        quicksort(A, pi + 1, high)

A = [8, 17, 22, 12, 0, 9, 16]
print("Unsorted array: ")
print(A)

n = len(A) - 1

quicksort(A, 0, n)
print("Sorted Array: ")
print(A)