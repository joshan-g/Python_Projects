#student name: Joshan Gill
#student number: 70794755

import threading

def sortingWorker(firstHalf: bool) -> None:
    """
       If param firstHalf is True, the method
       takes the first half of the shared list testcase,
       and stores the sorted version of it in the shared 
       variable sortedFirstHalf.
       Otherwise, it takes the second half of the shared list
       testcase, and stores the sorted version of it in 
       the shared variable sortedSecondHalf.
       The sorting is ascending and you can choose any
       sorting algorithm of your choice and code it.
    """
    global sortedFirstHalf, sortedSecondHalf
    halfList = len(testcase) // 2

    # Dividing list in half
    arr = testcase[:halfList] if firstHalf else testcase[halfList:]

    # Bubble Sort -> easy to implement and is efficient for small lists
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    # Store the result in variablea
    if firstHalf:
        sortedFirstHalf[:] = arr
    else:
        sortedSecondHalf[:] = arr

def mergingWorker() -> None:
    """ This function uses the two shared variables 
        sortedFirstHalf and sortedSecondHalf, and merges/sorts
        them into a single sorted list that is stored in
        the shared variable sortedFullList.
    """
    global SortedFullList
    i, j = 0, 0

    # Merge sorted halves
    while i < len(sortedFirstHalf) and j < len(sortedSecondHalf):
        if sortedFirstHalf[i] < sortedSecondHalf[j]:
            SortedFullList.append(sortedFirstHalf[i])
            i += 1
        else:
            SortedFullList.append(sortedSecondHalf[j])
            j += 1

    # Add remaining elements
    SortedFullList.extend(sortedFirstHalf[i:])
    SortedFullList.extend(sortedSecondHalf[j:])

if __name__ == "__main__":
    #shared variables
    testcase = [80,5,7,7,-4,1,3,4]
    sortedFirstHalf: list = []
    sortedSecondHalf: list = []
    SortedFullList: list = []
    
    # Threads for sorting halves
    thread1 = threading.Thread(target=sortingWorker, args=(True,))
    thread2 = threading.Thread(target=sortingWorker, args=(False,))
    thread1.start()
    thread2.start()
    thread1.join()
    thread2.join()

    # Thead for merging and sorting havles
    thread3 = threading.Thread(target=mergingWorker)
    thread3.start()
    thread3.join() 

    #as a simple test, printing the final sorted list
    print("The final sorted list is ", SortedFullList)